from pathlib import Path
import pandas as pd

def get_all_files_in_folder(folder: Path, pattern: str = "*.xlsx") -> list[Path]:
    return list(folder.rglob(pattern))

def get_inventory_snapshot_folders(base_path: Path):
    return [
        folder
        for folder in base_path.iterdir()
        if folder.is_dir()
    ]

def load_required_parquet(path: Path, name: str) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Missing required {name} file: {path}")
    
    return pd.read_parquet(path)