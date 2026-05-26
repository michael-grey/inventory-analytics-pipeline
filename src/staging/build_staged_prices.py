import pandas as pd

def build_staged_prices(df_prices: pd.DataFrame) -> pd.DataFrame:
    df = df_prices.copy()

    # Normalize sku
    df["sku"] = df["sku"].astype(str).str.strip().str.upper()

    # Normalize unit_cost
    df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="coerce")

    # Flag invalid rows
    df["is_placeholder_cost"] = (df["unit_cost"] == 0).astype(bool)
    df["is_missing_cost"] = (df["unit_cost"].isna()).astype(bool)

    return df