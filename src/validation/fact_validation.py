import pandas as pd
from validation import (
    check_df_not_empty,
    check_required_cols,
    check_notna,
    check_not_negative,
    check_unique_grain,
    check_flag_alignment,
    validate_string_column,
    validate_boolean_column,
    validate_numeric_column,
    validate_datetime_column,
    validate_integer_column,
)

def assert_fact_integrity(df: pd.DataFrame) -> None:
    """
    Validates core integrity rules for fact_inventory_snapshot.
    Raises AssertionError if any rule fails.
    """

    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "snapshot_date_key",
            "item_key",
            "location_key",
            "quantity_on_hand",
            "unit_cost",
            "inventory_value",
            "is_placeholder_cost",
            "source_file"
        ]
    )

    # Null key checks
    check_notna(df, {
        "snapshot_date_key",
        "item_key",
        "location_key",
        "quantity_on_hand"
    })

    # Basic data sanity
    check_not_negative(df, "quantity_on_hand")

    # Column type validation
    validate_numeric_column(df, "quantity_on_hand")
    validate_boolean_column(df, "is_placeholder_cost")
    validate_boolean_column(df, "is_missing_cost")

    # Fact grain uniqueness
    check_unique_grain(df, {"snapshot_date_key", "item_key", "location_key"})

    # Calculation validation
    expected = df["quantity_on_hand"] * df["unit_cost"]

    pd.testing.assert_series_equal(
        df["inventory_value"],
        expected,
        check_names=False,
        rtol=1e-5
    )

def assert_fact_purchases_integrity(df: pd.DataFrame) -> None:
    """
    Validates core integrity rules for fact_purchases.
    Raises AssertionError if any rule fails.
    """
    
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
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
        ]
    )

    # --- Type validation ---

    # Identifier columns
    validate_string_column(df, "po_number")

    validate_integer_column(df, "item_key", required=False)
    validate_integer_column(df, "location_key", required=False)
    validate_integer_column(df, "purchase_month_key", required=False)

    # Numeric columns
    validate_numeric_column(df, "ordered_quantity", required=False)
    validate_numeric_column(df, "normalized_unit_cost", required=False)
    validate_numeric_column(df, "extended_cost", required=False)

    # Datetime column
    validate_datetime_column(df, "created_datetime")

    # Boolean flags
    validate_boolean_column(df, "is_invalid_location")
    validate_boolean_column(df, "is_missing_item_key")
    validate_boolean_column(df, "is_missing_month_key")
    validate_boolean_column(df, "is_missing_location_key")

    # Check flag alignment
    check_flag_alignment(df, "item_key", "is_missing_item_key")
    check_flag_alignment(df, "location_key", "is_missing_location_key")
    check_flag_alignment(df, "purchase_month_key", "is_missing_month_key")

    # Business sanity
    check_not_negative(df, "normalized_unit_cost")

    # Calculation validation
    expected = (
        df["ordered_quantity"] *
        df["normalized_unit_cost"]
    ).fillna(0)

    actual = df["extended_cost"].fillna(0)

    pd.testing.assert_series_equal(
        actual,
        expected,
        check_names=False,
        rtol=1e-5
    )

    # Metrics
    dup_rate = df.duplicated(
        [
            "po_number",
            "item_key",
            "created_datetime",
            "location_key"
        ]
    ).mean()
    
    if dup_rate > 0.05:
        print(f"High duplicate rate detected. {dup_rate:.4%}")