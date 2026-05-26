import config.paths as paths
import pandas as pd
from ingestion import (
    ingest_inventory,
    ingest_prices,
    ingest_items,
    ingest_purchases
)
from validation import (
    assert_raw_inventory_integrity,
    assert_raw_items_integrity,
    assert_raw_prices_integrity,
    assert_raw_purchases_integrity
)

def test_ingest_inventory():
    df = ingest_inventory(paths.INVENTORY_SHEETS)

    assert_raw_inventory_integrity(df)

def test_ingest_prices():
    df = ingest_prices(paths.PRICE_LISTS)

    assert_raw_prices_integrity(df)

def test_ingest_items():
    df = ingest_items(paths.ITEM_MAP)

    assert_raw_items_integrity(df)

def test_ingest_purchases():
    df = ingest_purchases(paths.PURCHASE_HISTORY)

    assert_raw_purchases_integrity(df)
