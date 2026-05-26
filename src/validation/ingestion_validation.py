from validation import (
    check_df_not_empty,
    check_required_cols,
    validate_string_column,
    validate_numeric_column,
    validate_datetime_column
)

def assert_raw_items_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "sku",
            "description",
            "uom"
        ]
    )

    validate_string_column(df, "sku")

def assert_raw_prices_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "snapshot_date",
            "sku",
            "unit_cost",
            "source_file"
        ]
    )

    validate_string_column(df, "sku", required=False)
    validate_numeric_column(df, "unit_cost", required=False)

def assert_raw_inventory_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "snapshot_date",
            "region",
            "department",
            "sku",
            "quantity_on_hand"
        ]
    )

    validate_string_column(df, "sku", required=False)
    validate_numeric_column(df, "quantity_on_hand", required=False)

def assert_raw_purchases_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "po_number",
            "sku",
            "unit_cost",
            "price_unit",
            "location_code",
            "ordered_quantity",
            "created_datetime"
        ]
    )
    
    validate_string_column(df, "sku", required=False)
    validate_numeric_column(df, "unit_cost", required=False)
    validate_numeric_column(df, "price_unit", required=False)
    validate_numeric_column(df, "ordered_quantity", required=False)
    validate_datetime_column(df, "created_datetime")