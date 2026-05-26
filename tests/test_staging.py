import pandas as pd
import config.paths as paths
from staging import (
    build_staged_inventory,
    build_staged_prices,
    build_staged_purchases
)
from validation import (
    assert_staged_prices_integrity,
    assert_staged_inventory_integrity,
    assert_staged_purchases_integrity
)

def test_build_staged_inventory():
    df_inventory = pd.read_parquet(paths.BRONZE_INVENTORY)

    df = build_staged_inventory(df_inventory)

    assert_staged_inventory_integrity(df)

def test_build_staged_prices():
    df_prices = pd.read_parquet(paths.BRONZE_PRICES)

    df = build_staged_prices(df_prices)

    assert_staged_prices_integrity(df)

def test_build_staged_purchases():
    df_purchases = pd.read_parquet(paths.BRONZE_PURCHASES)

    df = build_staged_purchases(df_purchases)

    assert_staged_purchases_integrity(df)