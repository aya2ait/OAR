"""Final export and summary module."""
import pandas as pd
import logging
import json
import os
from datetime import datetime

COMPANIES_FILE = 'data/cleaned_companies.csv'
FACILITIES_FILE = 'data/cleaned_facilities.csv'
LINKS_FILE = 'data/company_facilities.csv'
OUTPUT_DIR = 'output/final'

def export_results():
    """Export final cleaned dataset and generate summary."""
    logging.info("Exporting final results")
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    # Load data
    companies = pd.read_csv(COMPANIES_FILE)
    facilities = pd.read_csv(FACILITIES_FILE)
    links = pd.read_csv(LINKS_FILE)
    
    # Export final datasets
    companies.to_csv(f'{OUTPUT_DIR}/final_companies.csv', index=False)
    facilities.to_csv(f'{OUTPUT_DIR}/final_facilities.csv', index=False)
    links.to_csv(f'{OUTPUT_DIR}/final_company_facilities.csv', index=False)
    
    # Calculate statistics
    facilities_per_company = links.groupby('company_id').size()
    companies_by_country = companies['country'].value_counts().to_dict()
    
    summary = {
        'pipeline_execution_date': datetime.now().isoformat(),
        'total_companies': len(companies),
        'total_facilities': len(facilities),
        'total_links': len(links),
        'avg_facilities_per_company': round(facilities_per_company.mean(), 2),
        'min_facilities_per_company': int(facilities_per_company.min()),
        'max_facilities_per_company': int(facilities_per_company.max()),
        'companies_by_country': companies_by_country,
        'countries_covered': list(companies['country'].unique())
    }
    
    # Save summary
    with open(f'{OUTPUT_DIR}/pipeline_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    # Generate text report
    report = f"""
OAR DATA PIPELINE - EXECUTION SUMMARY
{'='*50}

Execution Date: {summary['pipeline_execution_date']}

DATASET STATISTICS
------------------
Total Companies: {summary['total_companies']}
Total Facilities: {summary['total_facilities']}
Total Company-Facility Links: {summary['total_links']}

FACILITY DISTRIBUTION
--------------------
Average Facilities per Company: {summary['avg_facilities_per_company']}
Min Facilities per Company: {summary['min_facilities_per_company']}
Max Facilities per Company: {summary['max_facilities_per_company']}

GEOGRAPHIC COVERAGE
------------------
Countries: {', '.join(summary['countries_covered'])}

Companies by Country:
"""
    
    for country, count in companies_by_country.items():
        report += f"  - {country}: {count}\n"
    
    report += f"\n{'='*50}\n"
    
    with open(f'{OUTPUT_DIR}/pipeline_report.txt', 'w') as f:
        f.write(report)
    
    logging.info(f"Final datasets exported to {OUTPUT_DIR}")
    logging.info(f"Summary: {summary['total_companies']} companies, {summary['total_facilities']} facilities")
    
    print("\n" + report)