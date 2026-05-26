from validation import (
    check_df_not_empty,
    check_required_cols,
    validate_string_column,
    validate_numeric_column,
    check_unique
)

def assert_dim_item_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "item_key",
            "sku",
            "description",
            "uom"
        ]
    )
    
    check_unique(df, "item_key")
    check_unique(df, "sku")

    validate_string_column(df, "sku")

def assert_dim_date_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "date_key",
            "snapshot_date",
            "year", "month",
            "month_name",
            "quarter"
        ]
    )

    check_unique(df, "date_key")

    validate_string_column(df, "snapshot_date")
    validate_string_column(df, "month_name")
    validate_string_column(df, "year_month")

    validate_numeric_column(df, "date_key")
    validate_numeric_column(df, "quarter")
    validate_numeric_column(df, "month")
    validate_numeric_column(df, "year")

def assert_dim_location_integrity(df):
    check_df_not_empty(df)

    check_required_cols(
        df,
        [
            "location_key",
            "region",
            "department"
        ]
    )

    check_unique(df, "location_key")

    validate_string_column(df, "region")
    validate_string_column(df, "department")