import pandas as pd
from pathlib import Path
from utils import get_inventory_snapshot_folders, parse_inventory_date

def build_dim_date(base_path: Path):
    folders = get_inventory_snapshot_folders(base_path)

    records = []

    for f in folders:
        meta = parse_inventory_date(f)

        records.append({
            "snapshot_date": meta["snapshot_date"],
            "year": meta["year"],
            "month": meta["month"],
            "month_name": meta["month_name"],
            "quarter": meta["quarter"],
            "year_month": meta["year_month"]
        })

    df = pd.DataFrame(records)

    df = df.drop_duplicates()

    df = df.sort_values("snapshot_date").reset_index(drop=True)

    df.insert(0, "date_key", range(1, len(df) + 1))

    return df