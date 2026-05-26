import pandas as pd
import config.schema as schema

def build_purchases_enriched(
        purchases: pd.DataFrame,
        items: pd.DataFrame,
        locations: pd.DataFrame,
        dates: pd.DataFrame
) -> pd.DataFrame:
    
    purchases_enriched = (
        purchases
        .merge(items, on="item_key", how="left")
        .merge(locations, on="location_key", how="left")
        .merge(
            dates, 
            left_on="purchase_month_key",
            right_on="date_key",
            how="left")
    )

    existing = [col for col in schema.FACT_PURCHASES_COLUMN_ORDER if col in purchases_enriched.columns]

    remaining = [col for col in purchases.columns if col not in existing]

    return purchases_enriched[existing + remaining]

def build_purchases_clean(purchases_enriched: pd.DataFrame) -> pd.DataFrame:
    return purchases_enriched.dropna(subset=["purchase_month_key", "location_key"])

def build_purchases_monthly(purchases_fact: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregates purchase events to monthly SKU-location grain.
    
    Grain:
        year_month * sku * region * department
        
    Measures:
        - ordered_quantity
        - extended_cost
        - purchase_count
        - avg_unit_cost    
    """
    
    df = purchases_fact.copy()

    monthly = (
        df.
        groupby(
            [
                "year_month",
                "sku",
                "region",
                "department"
            ],
            as_index=False
        )
        .agg({
        "ordered_quantity": "sum",
        "extended_cost": "sum",
        "po_number": "nunique"
        })
        .rename(columns={
            "po_number": "purchase_count"
        })
    )

    # Derived metrics
    monthly["avg_unit_cost"] = (
        monthly["extended_cost"]
        .div(monthly["ordered_quantity"])
    )
    
    return monthly