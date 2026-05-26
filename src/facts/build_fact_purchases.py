import pandas as pd

def build_fact_purchases(
        purchases: pd.DataFrame,
        item_dim: pd.DataFrame,
        date_dim: pd.DataFrame,
        location_dim: pd.DataFrame) -> pd.DataFrame:
    
    df = purchases.copy()

    # Derived measures
    df["extended_cost"] = (
        df["normalized_unit_cost"] *
        df["ordered_quantity"]
    )

    # Attach item keys
    df = df.merge(
        item_dim[[
            "item_key",
            "sku"
        ]],
        on="sku",
        how="left"
    )

    # Attach date keys
    df = df.merge(
        date_dim[[
            "date_key",
            "year_month"
        ]],
        on="year_month",
        how="left"
    )

    # Rename date key
    df = df.rename(columns={
        "date_key": "purchase_month_key"
    })

    # Attach location keys
    df = df.merge(
        location_dim[[
            "location_key",
            "region",
            "department"
        ]],
        on=["region", "department"],
        how="left"
    )

    # Missing dimension flags
    df["is_missing_month_key"] = df["purchase_month_key"].isna()
    df["is_missing_location_key"] = df["location_key"].isna()
    df["is_missing_item_key"] = df["item_key"].isna()

    # Select final columns
    df = df[[
        "purchase_month_key",
        "item_key",
        "location_key",

        "po_number",
        "created_datetime",

        "ordered_quantity",
        "normalized_unit_cost",
        "extended_cost",

        "is_invalid_location",
        "is_missing_item_key",
        "is_missing_month_key",
        "is_missing_location_key",

        "source_file"
    ]]

    return df