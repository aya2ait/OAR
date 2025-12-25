"""AI analysis module - Sustainability keyword detection."""
import pandas as pd
import logging
import re

COMPANIES_FILE = 'data/cleaned_companies.csv'
OUTPUT_FILE = 'output/ai_sustainability_analysis.csv'

SUSTAINABILITY_KEYWORDS = [
    'sustainable', 'sustainability', 'eco', 'green', 'organic',
    'fair trade', 'ethical', 'renewable', 'recycled', 'carbon neutral',
    'environmental', 'responsible', 'circular', 'biodegradable'
]

def detect_sustainability(text):
    """Detect sustainability-related keywords in text."""
    if pd.isna(text):
        return False, []
    
    text_lower = str(text).lower()
    found_keywords = []
    
    for keyword in SUSTAINABILITY_KEYWORDS:
        if re.search(r'\b' + re.escape(keyword) + r'\b', text_lower):
            found_keywords.append(keyword)
    
    return len(found_keywords) > 0, found_keywords

def run_ai_analysis():
    """Run AI sustainability analysis on companies."""
    logging.info("Running AI sustainability analysis")
    
    import os
    os.makedirs('output', exist_ok=True)
    
    companies = pd.read_csv(COMPANIES_FILE)
    
    results = []
    
    for _, row in companies.iterrows():
        # Combine name and address for analysis
        text = f"{row.get('clean_name', '')} {row.get('address', '')}"
        
        has_sustainability, keywords = detect_sustainability(text)
        
        results.append({
            'company_id': row['company_id'],
            'company_name': row['clean_name'],
            'has_sustainability_keywords': has_sustainability,
            'keywords_found': ', '.join(keywords) if keywords else '',
            'keyword_count': len(keywords)
        })
    
    results_df = pd.DataFrame(results)
    results_df.to_csv(OUTPUT_FILE, index=False)
    
    sustainability_count = results_df['has_sustainability_keywords'].sum()
    
    logging.info(f"Analyzed {len(results_df)} companies")
    logging.info(f"Found {sustainability_count} companies with sustainability keywords")
    logging.info(f"Results saved to {OUTPUT_FILE}")
    
    return results_df