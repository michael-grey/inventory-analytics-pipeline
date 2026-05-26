from utils import setup_logger
import config.paths as paths
from ingestion import (
    ingest_inventory,
    ingest_prices,
    ingest_items,
    ingest_purchases
)

logger = setup_logger("Ingestion")

def run_ingestion():
    print("\n---- Ingesting inventory data ----")

    run_ingest_items()
    run_ingest_inventory()
    run_ingest_prices()
    run_ingest_purchases()

def run_ingest_items():
    try:
        df_items = ingest_items(paths.ITEM_MAP)
        df_items.to_parquet(paths.BRONZE_ITEMS, index=False)
        logger.info("Ingested items data.")
    except Exception as e:
        print(f"[INGEST ITEMS FAILED] {e}")
        raise

def run_ingest_inventory():
    try:
        df_inventory = ingest_inventory(paths.INVENTORY_SHEETS)
        df_inventory.to_parquet(paths.BRONZE_INVENTORY, index=False)
        logger.info("Ingested inventory data.")
    except Exception as e:
        logger.error(f"Failed to ingest inventory data. {e}")
        raise

def run_ingest_prices():
    try:
        df_prices = ingest_prices(paths.PRICE_LISTS)
        df_prices.to_parquet(paths.BRONZE_PRICES, index=False)
        logger.info("Ingested pricing data.")
    except Exception as e:
        logger.error(f"Failed to ingest pricing data. {e}")
        raise

def run_ingest_purchases():
    try:
        df_purchases = ingest_purchases(paths.PURCHASE_HISTORY)
        df_purchases.to_parquet(paths.BRONZE_PURCHASES, index=False)
        logger.info("Ingested purchase data.")
    except Exception as e:
        logger.error(f"Failed to ingest purchase data. {e}")
        raise

if __name__ == "__main__":
    run_ingestion()