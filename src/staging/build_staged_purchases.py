import pandas as pd
import config.paths as paths
from utils import normalize_identifier

def build_staged_purchases(df_purchases: pd.DataFrame) -> pd.DataFrame:
    df = df_purchases.copy()

    # Type normalization
    df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="coerce")
    df["ordered_quantity"] = pd.to_numeric(df["ordered_quantity"], errors="coerce")
    df["price_unit"] = pd.to_numeric(df["price_unit"], errors="coerce")
    df["created_datetime"] = pd.to_datetime(df["created_datetime"], errors="coerce")

    # Drop invalid rows
    df = df.dropna(subset=[
        "sku",
        "ordered_quantity",
        "created_datetime",
        "location_code",
        "unit_cost",
        "price_unit"
    ])

    # Derived measures
    df["normalized_unit_cost"] = df["unit_cost"].div(df["price_unit"])
    df.loc[df["price_unit"] <= 0, "normalized_unit_cost"] = pd.NA
    df["normalized_unit_cost"] = df["normalized_unit_cost"].replace(
        [float("inf"), -float("inf")],
        pd.NA
    )

    # Location enrichment
    df_location_map = pd.read_csv(paths.LOCATION_MAP)

    df_location_map["location_code"] = normalize_identifier(
        df_location_map["location_code"]
    )

    df = df.merge(df_location_map, on="location_code", how="left")

    df["is_invalid_location"] = df["region"].isna()

    # Time features
    df["year"] = df["created_datetime"].dt.year
    df["month"] = df["created_datetime"].dt.month
    df["quarter"] = df["created_datetime"].dt.quarter
    df["year_month"] = df["created_datetime"].dt.to_period("M").astype(str)

    return df