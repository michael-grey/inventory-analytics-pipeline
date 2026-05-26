import pandas as pd
from pathlib import Path
from utils import get_all_files_in_folder, parse_inventory_location

def build_dim_location(base_path: Path):
    files = get_all_files_in_folder(base_path)

    records = []

    for f in files:
        meta = parse_inventory_location(f)

        records.append({
            "region": meta["region"],
            "department": meta["department"]
        })

    df = pd.DataFrame(records)

    df = df.drop_duplicates()

    df = df.sort_values(
        ["region", "department"]
    ).reset_index(drop=True)

    df.insert(0, "location_key", range(1, len(df) + 1))
    
    return df