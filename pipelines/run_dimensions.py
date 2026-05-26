from utils import setup_logger
import pandas as pd
import config.paths as paths
from dimensions import (
    build_dim_location,
    build_dim_date,
    build_dim_item
)

logger = setup_logger("Dimensions")

def run_dimensions():
    print("\n---- Building dimensions ----")

    run_dim_locations()
    run_dim_dates()
    run_dim_items()

def run_dim_locations():
    df_locations = build_dim_location(paths.INVENTORY_SHEETS)
    df_locations.to_parquet(paths.DIM_LOCATION, index=False)

    logger.info("Built locations dimension.")

def run_dim_dates():
    df_dates = build_dim_date(paths.INVENTORY_SHEETS)
    df_dates.to_parquet(paths.DIM_DATE, index=False)

    logger.info("Built dates dimension.")

def run_dim_items():
    raw_items = pd.read_parquet(paths.BRONZE_ITEMS)

    df_items = build_dim_item(raw_items)
    df_items.to_parquet(paths.DIM_ITEM, index=False)

    logger.info("Built items dimension.")


if __name__ == "__main__":
    run_dimensions()