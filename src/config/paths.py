from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

# data subfolders
RAW_DIR = DATA_DIR / "raw"
STAGED_DIR = DATA_DIR / "staged"
MART_DIR = DATA_DIR / "marts"
SOURCE_DIR = DATA_DIR / "source_files"
REFERENCE_DIR = DATA_DIR / "reference"

# data/marts subfolders
DIMENSION_DIR = MART_DIR / "dimensions"
FACT_DIR = MART_DIR / "facts"

# Reference file paths
LOCATION_MAP = REFERENCE_DIR / "location_code_map.csv"

# Source file paths
INVENTORY_SHEETS = SOURCE_DIR / "inventory_sheets"
ITEM_MAP = SOURCE_DIR / "item_map" / "sample_item_map.xlsx"
PRICE_LISTS = SOURCE_DIR / "price_lists"
PURCHASE_HISTORY = SOURCE_DIR / "purchase_history"

# Ingested paths
BRONZE_ITEMS = RAW_DIR / "raw_items.parquet"
BRONZE_INVENTORY = RAW_DIR / "raw_inventory.parquet"
BRONZE_PRICES = RAW_DIR / "raw_prices.parquet"
BRONZE_PURCHASES = RAW_DIR / "raw_purchases.parquet"

# Staged paths
STAGED_INVENTORY = STAGED_DIR / "staged_inventory.parquet"
STAGED_PRICES = STAGED_DIR / "staged_prices.parquet"
STAGED_PURCHASES = STAGED_DIR / "staged_purchases.parquet"

# Dimension paths
DIM_ITEM = DIMENSION_DIR / "dim_item.parquet"
DIM_LOCATION = DIMENSION_DIR / "dim_location.parquet"
DIM_DATE = DIMENSION_DIR / "dim_date.parquet"

# Fact paths
FACT_INVENTORY_SNAPSHOT = FACT_DIR / "fact_inventory_snapshot.parquet"
FACT_PURCHASES = FACT_DIR / "fact_purchases.parquet"

# Log files
LOG_FILE = PROJECT_ROOT / "logs" / "pipeline.log"