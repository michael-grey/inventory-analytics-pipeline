from pathlib import Path
from datetime import datetime
import re

def parse_inventory_location(file_path: Path) -> dict:
    """Extract region and department from filename + folder."""

    # Folder structure
    region = extract_region_name(file_path)

    filename_parts = file_path.stem.lower().split("_")

    if len(filename_parts) > 3:
        department = filename_parts[3].upper()
        if "service" in filename_parts:
            department = f"{department} SERVICE"
    else:
        department = None

    return {
        "region": region,
        "department": department,
    }

def parse_inventory_filename(file_path: Path) -> dict:
    """Extract region and department from filename + folder."""

    # Folder structure
    snapshot_date = extract_snapshot_date(file_path)
    region = extract_region_name(file_path)

    filename_parts = file_path.stem.lower().split("_")

    if len(filename_parts) > 3:
        department = filename_parts[3].upper()
        if "service" in filename_parts:
            department = f"{department} SERVICE"
    else:
        department = None

    return {
        "snapshot_date": snapshot_date,
        "region": region,
        "department": department,
        "source_file": str(file_path)
    }

def extract_snapshot_date(path: Path) -> str:
    match = re.search(r"\d{4}-\d{2}", str(path))

    if not match:
        raise ValueError(f"No snapshot date found in path: {path}")
    
    return match.group()


def extract_region_name(path: Path) -> str:
    match = re.search(r"reg_\d{2}", str(path.name))

    if not match:
        raise ValueError(f"No region name found in path: {path}")
    
    return match.group().upper()

def parse_price_filename(file_path: Path) -> dict:
    """Extract snapshot date from price list file."""

    snapshot_date = extract_snapshot_date(file_path)

    return {
        "snapshot_date": snapshot_date,
        "source_file": str(file_path)
        }

def parse_inventory_date(folder_path: Path) -> dict:
    """Extract snapshot date from folder."""

    snapshot_date = extract_snapshot_date(folder_path)

    dt = datetime.strptime(snapshot_date, "%Y-%m")

    return {
        "snapshot_date": snapshot_date,
        "year": dt.year,
        "month": dt.month,
        "month_name": dt.strftime("%B"),
        "quarter": ((dt.month - 1) // 3) + 1,
        "year_month": dt.strftime("%Y-%m")
    }

def normalize_column(col: str) -> str:
    col = col.strip().lower()
    col = re.sub(r"[^a-z0-9]+", "_", col)
    col = re.sub(r"_+", "_", col)
    return col.strip("_")

def normalize_identifier(series):
    return (
        series.astype(str)
        .str.replace(r"\.0$", "", regex=True)
        .str.strip()
    )

def normalize_integer_column(df, col):
    df[col] = df[col].astype("Int64")
    return df