from pathlib import Path
import pandas as pd
import config.paths as paths
from utils import parse_inventory_filename
from dimensions import (
    build_dim_item,
    build_dim_date,
    build_dim_location
)
from validation import (
    assert_dim_item_integrity,
    assert_dim_date_integrity,
    assert_dim_location_integrity
)

def test_parse_inventory_filename():
    result = parse_inventory_filename(
        Path("data/raw/source_files/inventory_sheets/2025-10_inventory/reg_01/2025-10_reg_01_hvac_count_sheet.xlsx")
    )

    assert result["snapshot_date"] == "2025-10"
    assert result["region"] == "REG_01"
    assert result["department"] == "HVAC"
    assert "source_file" in result

def test_build_dim_item():
    raw_items = pd.read_parquet(paths.BRONZE_ITEMS)
    
    df = build_dim_item(raw_items)

    assert_dim_item_integrity(df)

def test_build_dim_date():
    df = build_dim_date(paths.INVENTORY_SHEETS)

    assert_dim_date_integrity(df)

def test_build_dim_location():
    df = build_dim_location(paths.INVENTORY_SHEETS)

    assert_dim_location_integrity(df)