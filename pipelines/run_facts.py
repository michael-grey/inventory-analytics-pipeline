from utils import load_required_parquet, setup_logger
import config.paths as paths
from facts import (
    build_fact_inventory_snapshot,
    build_fact_purchases
)

logger = setup_logger("Facts")

def run_facts():
    print("\n---- Building fact tables ----")
    
    run_build_fact_inventory_snapshot()
    run_build_fact_purchases()

def run_build_fact_inventory_snapshot():
    required_files = {
        "inventory": paths.STAGED_INVENTORY,
        "prices": paths.STAGED_PRICES,
        "items": paths.DIM_ITEM,
        "dates": paths.DIM_DATE,
        "locations": paths.DIM_LOCATION
    }

    dfs = {}

    for name, path in required_files.items():
        dfs[name] = load_required_parquet(path, name)

    df = build_fact_inventory_snapshot(
        inventory=dfs["inventory"],
        prices=dfs["prices"],
        item_dim=dfs["items"],
        date_dim=dfs["dates"],
        location_dim=dfs["locations"]
    )

    paths.FACT_INVENTORY_SNAPSHOT.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(paths.FACT_INVENTORY_SNAPSHOT)

    logger.info("Built inventory snapshot fact table.")

def run_build_fact_purchases():
    required_files = {
        "purchases": paths.STAGED_PURCHASES,
        "items": paths.DIM_ITEM,
        "dates": paths.DIM_DATE,
        "locations": paths.DIM_LOCATION
    }

    dfs = {}

    for name, path in required_files.items():
        dfs[name] = load_required_parquet(path, name)

    df = build_fact_purchases(
        purchases=dfs["purchases"],
        item_dim=dfs["items"],
        date_dim=dfs["dates"],
        location_dim=dfs["locations"]
    )

    paths.FACT_PURCHASES.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(paths.FACT_PURCHASES)

    logger.info("Built purchases fact table.")

if __name__ == "__main__":
    run_facts()