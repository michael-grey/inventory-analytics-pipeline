import pandas as pd

def build_fact_inventory_snapshot(
        inventory: pd.DataFrame,
        prices: pd.DataFrame,
        item_dim: pd.DataFrame,
        date_dim: pd.DataFrame,
        location_dim: pd.DataFrame) -> pd.DataFrame:

    df = inventory.copy()

    # Attach pricing
    df = df.merge(
        prices[[
            "snapshot_date",
            "sku",
            "unit_cost",
            "is_placeholder_cost",
            "is_missing_cost"
        ]],
        on=["snapshot_date","sku"],
        how="left"
    )

    # Normalize pricing
    df["is_placeholder_cost"] = (
        df["is_placeholder_cost"]
        .fillna(False)
        .infer_objects(copy=False)
        .astype(bool)
    )

    df["is_missing_cost"] = (
        df["is_missing_cost"]
        .fillna(False)
        .infer_objects(copy=False)
        .astype(bool)
    )

    # Calculate inventory value
    df["inventory_value"] = df["quantity_on_hand"] * df["unit_cost"]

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
            "snapshot_date"
        ]],
        on="snapshot_date",
        how="left"
    )

    # Rename date_key
    df = df.rename(columns={
        "date_key": "snapshot_date_key"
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

    # Select final columns
    df = df[[
        "snapshot_date_key",
        "item_key",
        "location_key",
        "quantity_on_hand",
        "unit_cost",
        "inventory_value",
        "is_placeholder_cost",
        "is_missing_cost",
        "source_file"
    ]]

    return df