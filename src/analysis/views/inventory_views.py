import pandas as pd
import config.schema as schema

def build_inventory_enriched(
        inventory: pd.DataFrame, 
        items: pd.DataFrame, 
        locations: pd.DataFrame, 
        dates: pd.DataFrame
) -> pd.DataFrame:
    
    inventory_enriched = (
        inventory
        .merge(items, on="item_key", how="left")
        .merge(locations, on="location_key", how="left")
        .merge(
            dates, 
            left_on="snapshot_date_key", 
            right_on="date_key", 
            how="left"
        )
        .drop(columns=["date_key"])
    )

    existing = [col for col in schema.FACT_INVENTORY_COLUMN_ORDER if col in inventory_enriched.columns]

    remaining = [
        col for col in inventory_enriched.columns if col not in existing
    ]

    return inventory_enriched[existing + remaining]

def build_inventory_clean(inventory_enriched: pd.DataFrame) -> pd.DataFrame:
    return inventory_enriched.dropna(subset=["unit_cost"])

def build_inventory_latest(fact: pd.DataFrame) -> pd.DataFrame:
    latest_date = fact["snapshot_date_key"].max()

    return (
        fact[fact["snapshot_date_key"] == latest_date]
    )

def build_inventory_monthly(inventory_enriched: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates inventory snapshots to monthly SKU-location grain.
    
    Grain:
        year_month * sku * region * department
        
    Measures:
        - quantity_on_hand
        - inventory_value
        - avg_unit_cost
    """

    df = inventory_enriched.copy()

    monthly = (
        df
        .groupby(
            [
                "year_month",
                "sku",
                "region",
                "department"
            ],
            as_index=False
        )
        .agg({
            "quantity_on_hand": "sum",
            "inventory_value": "sum"
        })
    )

    # Derived metrics
    monthly["avg_unit_cost"] = (
        monthly["inventory_value"]
        .div(monthly["quantity_on_hand"])
    )

    # Prevent diviede-by-zero artifacts
    monthly.loc[
        monthly["quantity_on_hand"] == 0,
        "avg_unit_cost"
    ] = pd.NA
    
    return monthly

def build_inventory_value_trend(fact: pd.DataFrame) -> pd.DataFrame:
    df = fact.copy()

    trend = (
        df.groupby("year_month", as_index=False)
        .agg({
            "inventory_value": "sum",
            "quantity_on_hand": "sum"
        })
        .sort_values("year_month")
    )

    trend["avg_unit_cost"] = (
        trend["inventory_value"] / trend["quantity_on_hand"]
    )

    return trend

def build_top_skus_latest(fact: pd.DataFrame, top_n: int=10) -> pd.DataFrame:
    return (
        fact
        .groupby("sku")["inventory_value"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )

def build_top_sku_concentration(
        fact: pd.DataFrame,
        top_n: int = 1
) -> pd.DataFrame:
    """
    Calculates inventory value concentration by SKU within each location.
    Returns the top N SKUs per location ranked by inventory value share.
    """

    # Total inventory value per location
    location_totals = (
        fact
        .groupby(["region", "department"], as_index=False)
        .agg({
            "inventory_value": "sum"
        })
        .rename(columns={
            "inventory_value": "location_total_value"
        })
    )

    # Inventory value per SKU within each location
    sku_location = (
        fact
        .groupby(
            ["region", "department", "sku"],
            as_index=False
        )
        .agg({
            "inventory_value": "sum"
        })
    )

    # Attach location totals
    sku_location = sku_location.merge(
        location_totals,
        on=["region", "department"],
        how="left"
    )

    # Calculate concentration %
    sku_location["value_share_pct"] = (
        sku_location["inventory_value"] /
        sku_location["location_total_value"]
    ) * 100

    # Rank SKUs within each location
    sku_location["rank"] = (
        sku_location
        .groupby(["region", "department"])["inventory_value"]
        .rank(method="dense", ascending=False)
    )

    # Keep only top N SKUs
    result = sku_location[
        sku_location["rank"] <= top_n
    ].copy()

    # Clean sorting
    result = result.sort_values([
        "region",
        "department",
        "rank"
    ])
    
    return result

def build_sku_value_concentration(fact: pd.DataFrame) -> pd.DataFrame:
    """
    Returns SKU-level inventory value with cumulative Pareto metrics.
    """

    sku_value = (
        fact
        .groupby("sku", as_index=False)
        .agg({"inventory_value": "sum"})
        .sort_values("inventory_value", ascending=False)
        .reset_index(drop=True)
    )

    sku_value["cumulative_value"] = sku_value["inventory_value"].cumsum()
    total = sku_value["inventory_value"].sum()
    sku_value["cumulative_pct"] = sku_value["cumulative_value"] / total

    sku_value["rank_pct"] = (sku_value.index + 1) / len(sku_value)

    return sku_value

def build_sku_80pct_cutoff(fact: pd.DataFrame) -> pd.DataFrame:
    """
    Returns SKUs contributing up to 80% of total inventory value.
    """

    df = (
        fact
        .groupby("sku", as_index=False)
        .agg({"inventory_value": "sum"})
        .sort_values("inventory_value", ascending=False)
        .reset_index(drop=True)
    )

    df["cum_value"] = df["inventory_value"].cumsum()
    total = df["inventory_value"].sum()
    df["cum_pct"] = df["cum_value"] / total

    cutoff_idx = df[df["cum_pct"] <= 0.80].index.max()
    cutoff_skus = df.loc[:cutoff_idx]

    return cutoff_skus, cutoff_idx + 1, len(df)