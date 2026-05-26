import pandas as pd
import config.paths as paths

def load_core_tables():
    return {
        "inventory": pd.read_parquet(paths.FACT_INVENTORY_SNAPSHOT),
        "purchases": pd.read_parquet(paths.FACT_PURCHASES),
        "items": pd.read_parquet(paths.DIM_ITEM),
        "locations": pd.read_parquet(paths.DIM_LOCATION),
        "dates": pd.read_parquet(paths.DIM_DATE)
    }