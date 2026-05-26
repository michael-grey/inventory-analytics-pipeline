import config.paths as paths
from utils import load_required_parquet
from facts import (
    build_fact_inventory_snapshot,
    build_fact_purchases
)
from validation import (
    assert_fact_integrity,
    assert_fact_purchases_integrity
)

def test_build_fact_inventory_snapshot():
    required_files = {
        "inventory": paths.STAGED_INVENTORY,
        "prices": paths.STAGED_PRICES,
        "items": paths.DIM_ITEM,
        "locations": paths.DIM_LOCATION,
        "dates": paths.DIM_DATE
    }

    dfs = {}

    for name, path in required_files.items():
        assert path.exists(), f"Missing required file: {path}"
        dfs[name] = load_required_parquet(path, name)

    df = build_fact_inventory_snapshot(
        inventory=dfs["inventory"],
        prices=dfs["prices"],
        item_dim=dfs["items"],
        date_dim=dfs["dates"],
        location_dim=dfs["locations"]
    )

    assert_fact_integrity(df)

def test_build_fact_purchases():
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

    assert_fact_purchases_integrity(df)