from utils import setup_logger
import pandas as pd
import config.paths as paths
from staging import (
    build_staged_inventory,
    build_staged_prices,
    build_staged_purchases
)

logger = setup_logger("Staging")

def run_staging():
    print("\n---- Staging data ----")

    run_stage_inventory()
    run_stage_prices()
    run_stage_purchases()

def run_stage_inventory():
    df_inventory = pd.read_parquet(paths.BRONZE_INVENTORY)

    df_staged_inventory = build_staged_inventory(df_inventory)
    df_staged_inventory.to_parquet(paths.STAGED_INVENTORY, index=False)

    logger.info("Staged inventory data.")

def run_stage_prices():
    df_prices = pd.read_parquet(paths.BRONZE_PRICES)

    df_staged_prices = build_staged_prices(df_prices)
    df_staged_prices.to_parquet(paths.STAGED_PRICES, index=False)

    logger.info("Staged pricing data.")

def run_stage_purchases():
    df_purchases = pd.read_parquet(paths.BRONZE_PURCHASES)

    df_staged_purchases = build_staged_purchases(df_purchases)
    df_staged_purchases.to_parquet(paths.STAGED_PURCHASES, index=False)

    logger.info("Staged purchase data.")

if __name__== "__main__":
    run_staging()