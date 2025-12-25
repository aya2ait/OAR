"""Main pipeline orchestrator for OAR data processing."""
import logging
import sys
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'pipeline_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

def main():
    """Execute the complete data pipeline."""
    try:
        logging.info("=== Starting OAR Data Pipeline ===")
        
        # Phase 1: Data Extraction
        logging.info("Phase 1: Data Extraction")
        import scrape_oar
        scrape_oar.extract_oar_data()
        
        # Phase 2: Company Cleaning
        logging.info("Phase 2: Company Cleaning")
        import clean_companies
        clean_companies.clean_company_data()
        
        # Phase 3: Facility Processing
        logging.info("Phase 3: Facility Processing")
        import clean_facilities
        clean_facilities.process_facilities()
        
        # Phase 4: Relational Structuring
        logging.info("Phase 4: Relational Structuring")
        import relational_builder
        relational_builder.build_relations()
        
        # Phase 5: Analytics
        logging.info("Phase 5: Analytics & Dashboards")
        import analytics_dashboards
        analytics_dashboards.generate_analytics()
        
        # Phase 6: AI Module
        logging.info("Phase 6: AI Module")
        import ai_module
        ai_module.run_ai_analysis()
        
        # Phase 7: Final Export
        logging.info("Phase 7: Final Export")
        import export_final
        export_final.export_results()
        
        logging.info("=== Pipeline Completed Successfully ===")
        
    except Exception as e:
        logging.error(f"Pipeline failed: {str(e)}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()