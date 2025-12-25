"""Facility data processing module."""
import pandas as pd
import hashlib
import logging
from clean_companies import normalize_text, generate_company_id

INPUT_FILE = 'data/raw_oar_data.csv'
FACILITIES_FILE = 'data/cleaned_facilities.csv'
LINKS_FILE = 'data/company_facilities.csv'

def generate_facility_id(name, address):
    """Generate deterministic facility ID."""
    key = f"{name}_{address}".lower()
    return hashlib.md5(key.encode()).hexdigest()[:12]

def process_facilities():
    """Extract and clean facility data."""
    logging.info("Starting facility processing")
    
    df = pd.read_csv(INPUT_FILE)
    
    facilities = []
    links = []
    seen_facilities = set()
    
    for _, row in df.iterrows():
        name = row.get('name', '')
        country = row.get('country_name', row.get('country', ''))
        address = row.get('address', '')
        
        if not name or not country:
            continue
        
        # Clean data
        clean_name = normalize_text(name)
        clean_country = str(country).strip()
        clean_address = str(address).strip()
        
        # Generate IDs
        facility_id = generate_facility_id(clean_name, clean_address)
        company_id = generate_company_id(clean_name, clean_country)
        
        # Add facility
        if facility_id not in seen_facilities:
            facilities.append({
                'facility_id': facility_id,
                'facility_name': clean_name,
                'address': clean_address,
                'country': clean_country,
                'lat': row.get('lat', ''),
                'lng': row.get('lng', '')
            })
            seen_facilities.add(facility_id)
        
        # Add link
        links.append({
            'company_id': company_id,
            'facility_id': facility_id
        })
    
    # Save facilities
    facilities_df = pd.DataFrame(facilities)
    facilities_df.to_csv(FACILITIES_FILE, index=False)
    
    # Save links
    links_df = pd.DataFrame(links).drop_duplicates()
    links_df.to_csv(LINKS_FILE, index=False)
    
    logging.info(f"Processed {len(facilities_df)} facilities")
    logging.info(f"Created {len(links_df)} company-facility links")
    
    return facilities_df, links_df