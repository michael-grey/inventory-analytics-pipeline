from utils import setup_logger
from run_dimensions import run_dimensions
from run_ingestion import run_ingestion
from run_staging import run_staging
from run_facts import run_facts

logger = setup_logger()

def run_full_pipeline():
    logger.info("Starting full pipeline run...")

    run_ingestion()
    run_dimensions()
    run_staging()
    run_facts()

if __name__ == "__main__":
    run_full_pipeline()