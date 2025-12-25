"""Company data cleaning and normalization module."""
import pandas as pd
import re
import hashlib
import logging

INPUT_FILE = 'data/raw_oar_data.csv'
OUTPUT_FILE = 'data/cleaned_companies.csv'

LEGAL_SUFFIXES = [
    r'\bLTD\.?\b', r'\bLLC\.?\b', r'\bINC\.?\b', r'\bCORP\.?\b',
    r'\bS\.A\.?\b', r'\bS\.L\.?\b', r'\bS\.R\.L\.?\b', r'\bGMBH\.?\b'
]

def normalize_text(text):
    """Clean and normalize text fields."""
    if pd.isna(text):
        return ''
    
    text = str(text).strip()
    
    # Remove legal suffixes
    for suffix in LEGAL_SUFFIXES:
        text = re.sub(suffix, '', text, flags=re.IGNORECASE)
    
    # Remove extra punctuation and spaces
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def generate_company_id(name, country):
    """Generate deterministic company ID."""
    key = f"{name}_{country}".lower()
    return hashlib.md5(key.encode()).hexdigest()[:12]

def clean_company_data():
    """Clean and normalize company data."""
    logging.info("Starting company data cleaning")
    
    df = pd.read_csv(INPUT_FILE)
    
    # Extract company information
    companies = []
    seen = set()
    
    for _, row in df.iterrows():
        name = row.get('name', '')
        country = row.get('country_name', row.get('country', ''))
        address = row.get('address', '')
        
        if not name or not country:
            continue
        
        # Normalize
        clean_name = normalize_text(name)
        clean_country = str(country).strip()
        
        # Generate ID
        company_id = generate_company_id(clean_name, clean_country)
        
        if company_id not in seen:
            companies.append({
                'company_id': company_id,
                'original_name': name,
                'clean_name': clean_name,
                'country': clean_country,
                'address': address
            })
            seen.add(company_id)
    
    # Create DataFrame
    companies_df = pd.DataFrame(companies)
    companies_df.to_csv(OUTPUT_FILE, index=False)
    
    logging.info(f"Cleaned {len(companies_df)} companies")
    logging.info(f"Saved to {OUTPUT_FILE}")
    
    return companies_df