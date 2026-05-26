import pandas as pd
from pathlib import Path
from utils import (
    get_all_files_in_folder,
    normalize_column,
    normalize_identifier
)
import config.schema as schema

def ingest_purchases(purchases_folder: Path) -> pd.DataFrame:
    files = get_all_files_in_folder(purchases_folder)
    dfs = [_ingest_single_file(f) for f in files]
    return pd.concat(dfs, ignore_index=True)

def _ingest_single_file(f: Path) -> pd.DataFrame:
    df = pd.read_excel(f)

    # Normalize headers
    df.columns = [normalize_column(c) for c in df.columns]

    # Validate required schema
    missing = schema.PURCHASES_REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"[INGESTION ERROR] File={f.name} MissingColumns={missing}")
    
    # Keep only schema-relevant columns
    df = df[list(schema.PURCHASES_REQUIRED_COLUMNS)]

    # Normalize identifiers
    for col in schema.PURCHASES_IDENTIFIER_COLUMNS:
        df[col] = normalize_identifier(df[col])

    # Rename to canonical schema
    df = df.rename(columns=schema.PURCHASES_COLUMN_RENAME_MAP)

    # Stabilize dtype for storage
    df["po_number"] = df["po_number"].astype(str)

    # Metadata enrichment
    df = df.assign(
        source_file=f.name
    )

    return df