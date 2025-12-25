"""Analytics and visualization module."""
import pandas as pd
import matplotlib.pyplot as plt
import logging
import os

COMPANIES_FILE = 'data/cleaned_companies.csv'
LINKS_FILE = 'data/company_facilities.csv'
OUTPUT_DIR = 'output/charts'

def generate_analytics():
    """Generate analytics visualizations."""
    logging.info("Generating analytics")
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    companies = pd.read_csv(COMPANIES_FILE)
    links = pd.read_csv(LINKS_FILE)
    
    # Chart 1: Companies by country
    plt.figure(figsize=(10, 6))
    country_counts = companies['country'].value_counts()
    country_counts.plot(kind='bar', color='steelblue')
    plt.title('Companies by Country', fontsize=14, fontweight='bold')
    plt.xlabel('Country')
    plt.ylabel('Number of Companies')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/companies_by_country.png', dpi=300)
    plt.close()
    logging.info("Saved: companies_by_country.png")
    
    # Chart 2: Facilities per company
    facilities_per_company = links.groupby('company_id').size()
    
    plt.figure(figsize=(10, 6))
    facilities_per_company.value_counts().sort_index().plot(kind='bar', color='coral')
    plt.title('Distribution of Facilities per Company', fontsize=14, fontweight='bold')
    plt.xlabel('Number of Facilities')
    plt.ylabel('Number of Companies')
    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/facilities_per_company.png', dpi=300)
    plt.close()
    logging.info("Saved: facilities_per_company.png")
    
    logging.info(f"Analytics saved to {OUTPUT_DIR}")