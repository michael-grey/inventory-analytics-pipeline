from validation import (
    check_df_not_empty,
    check_required_cols,
    check_unique_grain,
    validate_string_column,
    validate_numeric_column,
    validate_boolean_column,
    validate_datetime_column
)

def assert_staged_inventory_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "sku",
            "snapshot_date",
            "quantity_on_hand",
            "region",
            "department"
        ]
    )

    validate_string_column(df, "sku")

    validate_numeric_column(df, "quantity_on_hand", required=False)

    check_unique_grain(df, {"snapshot_date", "sku", "region", "department"})

def assert_staged_prices_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "sku",
            "unit_cost",
            "snapshot_date",
            "is_placeholder_cost",
            "is_missing_cost"
        ]
    )

    validate_string_column(df, "sku")

    validate_numeric_column(df, "unit_cost", required=False)

    validate_boolean_column(df, "is_placeholder_cost")
    validate_boolean_column(df, "is_missing_cost")

    check_unique_grain(df, {"snapshot_date", "sku"})

def assert_staged_purchases_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "po_number",
            "sku",
            "created_datetime",
            "location_code",
            "ordered_quantity",
            "unit_cost",
            "price_unit",
            "normalized_unit_cost",
            "region",
            "department",
            "is_invalid_location"
        ]
    )

    # Identifier columns
    validate_string_column(df, "po_number")
    validate_string_column(df, "sku")
    validate_string_column(df, "location_code")

    # Numeric columns
    validate_numeric_column(df, "ordered_quantity", required=False)
    validate_numeric_column(df, "unit_cost", required=False)
    validate_numeric_column(df, "price_unit", required=False)
    validate_numeric_column(df, "normalized_unit_cost", required=False)

    # Datetime column
    validate_datetime_column(df, "created_datetime")

    # Boolean flags
    validate_boolean_column(df, "is_invalid_location")