import pandas as pd
import numpy as np

def build_reorder_base(
        inventory_monthly: pd.DataFrame,
        purchases_monthly: pd.DataFrame
) -> pd.DataFrame:
    
    reorder_base = (
        inventory_monthly.merge(
            purchases_monthly,
            on=[
                "year_month",
                "sku",
                "region",
                "department"
            ],
            how="outer",
            suffixes=("_inventory","_purchase")
        )
    )

    return reorder_base

def build_inventory_depletion_signals(
    reorder_base: pd.DataFrame
) -> pd.DataFrame:
    """
    Derives inventory depletion metrics from
    monthly inventory and purchasing behavior.
    """

    df = reorder_base.copy()

    # Sort chronologically
    group_cols = ["sku", "region", "department"]
    df = df.sort_values(group_cols + ["year_month"])

    # Previous month's inventory
    df["prev_quantity_on_hand"] = (
        df
        .groupby(group_cols)["quantity_on_hand"]
        .shift(1)
    )

    # Absolute inventory change
    df["inventory_change"] = (
        df["quantity_on_hand"]
        - df["prev_quantity_on_hand"]
    )

    # Estimated depletion / usage proxy
    df["estimated_usage_raw"] = (
        df["prev_quantity_on_hand"]
        + df["ordered_quantity"].fillna(0)
        - df["quantity_on_hand"]
    )

    # Clean estimated usage
    # Usually means transfers, adjustments, or timing issues
    df["estimated_usage_clean"] = (
        df["estimated_usage_raw"]
        .clip(lower=0)
    )

    return df

def build_reorder_behavior_signals(
    depletion_signals: pd.DataFrame,
    rolling_window: int,
    rolling_min_periods: int,
) -> pd.DataFrame:
    """
    Derives monthly usage and purchase intensity metrics
    from inventory depletion signals
    """

    df = depletion_signals.copy()

    # Sort chronologically
    group_cols = ["sku", "region", "department"]
    df = df.sort_values(group_cols + ["year_month"])

    # Observation count
    df["usage_obs_rolling_5"] = (
        df
        .groupby(group_cols)["estimated_usage_clean"]
        .rolling(window=rolling_window, min_periods=rolling_min_periods)
        .count()
        .reset_index(level=group_cols, drop=True)
    )

    # Rolling average usage
    df["avg_usage_rolling_5"] = (
        df
        .groupby(group_cols)["estimated_usage_clean"]
        .rolling(window=rolling_window, min_periods=rolling_min_periods)
        .mean()
        .reset_index(level=group_cols, drop=True)
    )

    mean = df["avg_usage_rolling_5"]
    std = (
        df
        .groupby(group_cols)["estimated_usage_clean"]
        .rolling(window=rolling_window, min_periods=rolling_min_periods)
        .std()
        .reset_index(level=group_cols, drop=True)
    )
    
    # Usage coefficient of variation
    # cv_raw = std / (df["avg_usage_rolling_5"] + 1e-6)
    cv_raw = np.where(
        mean > 0,
        std / mean,
        np.nan
    )

    df["usage_cv"] = np.where(
        df["usage_obs_rolling_5"] >= 5,
        np.minimum(cv_raw, 3),
        np.nan
    )

    # Inventory coverage
    df["coverage_months"] = np.where(
        df["avg_usage_rolling_5"] > 0,
        df["quantity_on_hand"] / df["avg_usage_rolling_5"],
        np.nan
    )

    df["coverage_months"] = df["coverage_months"].clip(upper=12)

    return df

def build_reorder_signal_quality(
        reorder_signals: pd.DataFrame,
        volatility_threshold: float,
) -> pd.DataFrame:
    """
    Classifies SKU-location demand behavior into interpretable signal types:
    stable, volatile, intermittent, and unreliable.

    Separates demand behavior from confidence in measurement.
    """

    df = reorder_signals.copy()

    group_cols = ["region", "department"]

    # ----------------------------
    # 1. Core signal flags
    # ----------------------------

    df["is_no_demand"] = (
        df["avg_usage_rolling_5"].notna()
        & (df["avg_usage_rolling_5"] <= 0)
    )

    df["is_low_history"] = df["usage_obs_rolling_5"].fillna(0) < 5

    # ----------------------------
    # 2. Volatility
    # ----------------------------

    df["is_volatile"] = df["usage_cv"] > volatility_threshold

    # Contextual low volume (relative)
    low_volume = (
        df["avg_usage_rolling_5"]
        < df.groupby(group_cols)["avg_usage_rolling_5"]
          .transform(lambda x: x.quantile(0.2))
    )

    # Intermittent demand = sparse + some history + not stable
    df["is_intermittent"] = (
        low_volume &
        (~df["is_low_history"]) &
        (~df["is_no_demand"])
    )

    # ----------------------------
    # 3. Reliability
    # ----------------------------

    df["signal_reliability"] = np.select(
        [
            df["is_no_demand"] | df["is_low_history"],
            df["is_intermittent"],
            df["is_volatile"],
            ~(df["is_no_demand"] | df["is_low_history"] | df["is_volatile"] | df["is_intermittent"])
        ],
        [
            "unreliable",
            "intermittent",
            "volatile",
            "stable"
        ],
        default="unreliable"
    )

    return df

def build_reorder_score(
    signal_quality: pd.DataFrame,
    coverage_weight: float = -0.4,
    usage_weight: float = 0.6,
    volatility_weight: float = -1.0
) -> pd.DataFrame:
    """
    Combines demand pressure, trend, and reliability to calculate
    which SKU-location combinations need replenishment
    """

    df = signal_quality.copy()

    stable_mask = df["signal_reliability"] == "stable"

    df["reorder_percentile"] = np.nan

    stable_subset = df.loc[stable_mask].copy()

    stable_subset["reorder_score"] = (
        coverage_weight
        * np.log1p(stable_subset["coverage_months"].fillna(0))

        + usage_weight
        * np.log1p(stable_subset["avg_usage_rolling_5"].fillna(0))

        - volatility_weight 
        * np.log1p(stable_subset["usage_cv"].fillna(0))
    )

    stable_subset["reorder_percentile"] = (
        stable_subset["reorder_score"]
        .groupby([stable_subset["region"], stable_subset["department"]])
        .rank(pct=True)
    )

    df.loc[stable_mask, "reorder_score"] = stable_subset["reorder_score"]
    df.loc[stable_mask, "reorder_percentile"] = stable_subset["reorder_percentile"]

    df["reorder_priority"] = np.select(
        [
            df["reorder_percentile"] >= 0.90,
            df["reorder_percentile"] >= 0.75,
            df["reorder_percentile"] >= 0.50,
            df["reorder_percentile"] >= 0.25,
        ],
        ["CRITICAL", "HIGH", "MEDIUM", "LOW"],
        default="UNRANKED"
    )

    return df

def build_reorder_latest(
        reorder_scores: pd.DataFrame
) -> pd.DataFrame:
    """
    Filters reorder scores to latest snapshot.
    """

    latest_month = reorder_scores["year_month"].max()

    reorder_latest = (
        reorder_scores[
            reorder_scores["year_month"] == latest_month
        ]
        .copy()
    )

    return reorder_latest

def build_reorder_candidates(
        reorder_scores: pd. DataFrame
) -> pd.DataFrame:
    """
    Isolates high priority reorder candidates
    """

    df = (
        reorder_scores[
            reorder_scores["reorder_priority"].isin([
                "LOW",
                "MEDIUM",
                "HIGH",
                "CRITICAL"
            ])
        ]
        .sort_values(
            [
                "reorder_priority",
                "reorder_score"
            ],
            ascending=[True, False]
        )
    )

    df = df[[
        "sku",
        "region",
        "department",
        "reorder_priority",
        "reorder_score",
        "coverage_months",
        "avg_usage_rolling_5",
        "usage_cv"
    ]]

    return df