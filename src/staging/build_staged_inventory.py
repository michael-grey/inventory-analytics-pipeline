import pandas as pd

def build_staged_inventory(df_inventory: pd.DataFrame) -> pd.DataFrame:
    df = df_inventory.copy()

    # Normalize sku
    df["sku"] = df["sku"].astype(str).str.strip().str.upper()

    # Normalize quantity_on_hand
    df["quantity_on_hand"] = pd.to_numeric(df["quantity_on_hand"], errors="coerce")

    # Drop invalid rows
    df = df.dropna(subset=["sku", "quantity_on_hand"])

    # Group rows
    df = df.groupby(
        ["snapshot_date", "sku", "region", "department"],
        as_index=False
    ).agg(
        quantity_on_hand=("quantity_on_hand", "sum"),
        source_file=("source_file", "first")
    )

    return df