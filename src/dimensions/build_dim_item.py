import pandas as pd

def build_dim_item(raw_items: pd.DataFrame):
    df = raw_items

    df = df.drop_duplicates(subset=["sku"])

    df = df.sort_values("sku").reset_index(drop=True)

    df.insert(0, "item_key", range(1, len(df) + 1))

    return df