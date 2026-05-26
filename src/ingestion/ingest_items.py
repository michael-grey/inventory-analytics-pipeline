import pandas as pd
from pathlib import Path
import config.schema as schema
import warnings
from utils import normalize_column

def ingest_items(item_map_path: Path) -> pd.DataFrame:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        df = pd.read_excel(item_map_path)

    # Normalize headers
    df.columns = [normalize_column(c) for c in df.columns]

    # Validate required schema
    missing = schema.ITEMS_REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"[INGESTION ERROR] File={item_map_path.name} MissingColummns={missing}")
    
    # Keep only schema-relevant columns
    df = df[[c for c in df.columns if c in schema.ITEMS_REQUIRED_COLUMNS]]

    # Rename to canonical schema
    df = df.rename(columns=schema.ITEMS_COLUMN_RENAME_MAP)

    # Normalize type
    df["sku"] = df["sku"].astype(str)

    return df