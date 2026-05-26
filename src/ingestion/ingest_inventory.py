import pandas as pd
from pathlib import Path
from utils import get_all_files_in_folder, parse_inventory_filename, normalize_column
import config.schema as schema
import warnings

def ingest_inventory(inv_sheets_folder: Path) -> pd.DataFrame:
    files = get_all_files_in_folder(inv_sheets_folder)
    dfs = [_ingest_single_file(f) for f in files]
    return pd.concat(dfs, ignore_index=True)

def _ingest_single_file(f: Path) -> pd.DataFrame:
    meta = parse_inventory_filename(f)

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        df = pd.read_excel(f, skiprows=3)

    # Normalize headers
    df.columns = [normalize_column(c) for c in df.columns]

    # Validate required schema
    missing = schema.INVENTORY_REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"[INGESTION ERROR] File={f.name} MissingColummns={missing}")

    # Keep only schema-relevant columns
    df = df[[c for c in df.columns if c in schema.INVENTORY_REQUIRED_COLUMNS]]

    # Rename to canonical schema
    df = df.rename(columns=schema.INVENTORY_COLUMN_RENAME_MAP)

    # Normalize type
    df["quantity_on_hand"] = pd.to_numeric(
        df["quantity_on_hand"].astype(str).str.replace(r"[^\d.]", "", regex=True),
        errors="coerce"
    )

    df["sku"] = df["sku"].astype(str)

    # Metadata enrichment
    df = df.assign(
        snapshot_date=meta["snapshot_date"],
        region=meta["region"],
        department=meta["department"],
        source_file=meta["source_file"]
    )

    return df