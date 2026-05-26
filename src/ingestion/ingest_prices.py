import pandas as pd
from pathlib import Path
from utils import get_all_files_in_folder, parse_price_filename, normalize_column
import config.schema as schema

def ingest_prices(price_list_folder: Path) -> pd.DataFrame:
    files = get_all_files_in_folder(price_list_folder)
    dfs = [_ingest_single_file(f) for f in files]
    return pd.concat(dfs, ignore_index=True)

def _ingest_single_file(f: Path) -> pd.DataFrame:
    meta = parse_price_filename(f)

    df = pd.read_excel(f)

    # Normalize headers
    df.columns = [normalize_column(c) for c in df.columns]

    # Validate required schema
    missing = schema.PRICES_REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"[INGESTION ERROR] File={f.name} MissingColummns={missing}")
    
    # Keep only schema-relevant columns
    df = df[[c for c in df.columns if c in schema.PRICES_REQUIRED_COLUMNS]]

    # Rename to canonical schema
    df = df.rename(columns=schema.PRICES_COLUMN_RENAME_MAP)

    # Normalize type
    df["unit_cost"] = pd.to_numeric(
        df["unit_cost"].astype(str).str.replace(r"[^\d.]", "", regex=True),
        errors="coerce"
    )

    df["sku"] = df["sku"].astype(str)

    # Metadata enrichment
    df = df.assign(
        snapshot_date=meta["snapshot_date"],
        source_file=meta["source_file"]
    )

    return df