"""Relational data structure builder and validator."""
import pandas as pd
import logging

COMPANIES_FILE = 'data/cleaned_companies.csv'
FACILITIES_FILE = 'data/cleaned_facilities.csv'
LINKS_FILE = 'data/company_facilities.csv'

def build_relations():
    """Build and validate relational structure."""
    logging.info("Building relational structure")
    
    # Load tables
    companies = pd.read_csv(COMPANIES_FILE)
    facilities = pd.read_csv(FACILITIES_FILE)
    links = pd.read_csv(LINKS_FILE)
    
    # Validate relationships
    company_ids = set(companies['company_id'])
    facility_ids = set(facilities['facility_id'])
    
    # Check for orphaned records
    orphaned_companies = set(links['company_id']) - company_ids
    orphaned_facilities = set(links['facility_id']) - facility_ids
    
    if orphaned_companies:
        logging.warning(f"Found {len(orphaned_companies)} orphaned company references")
        links = links[links['company_id'].isin(company_ids)]
    
    if orphaned_facilities:
        logging.warning(f"Found {len(orphaned_facilities)} orphaned facility references")
        links = links[links['facility_id'].isin(facility_ids)]
    
    # Save cleaned links
    links.to_csv(LINKS_FILE, index=False)
    
    # Calculate statistics
    facilities_per_company = links.groupby('company_id').size()
    
    logging.info(f"Total companies: {len(companies)}")
    logging.info(f"Total facilities: {len(facilities)}")
    logging.info(f"Total links: {len(links)}")
    logging.info(f"Avg facilities per company: {facilities_per_company.mean():.2f}")
    
    return {
        'companies': companies,
        'facilities': facilities,
        'links': links
    }