import pandas as pd

def check_col_in_df(df, col):
    assert col in df.columns, f"Missing column: {col}"

def check_df_not_empty(df):
    assert not df.empty, "DataFrame is empty"

def check_required_cols(df, cols):
    missing = set(cols) - set(df.columns)

    assert not missing, f"Missing columns: {missing}"

def check_notna(df, cols):
    for col in cols:
        check_col_in_df(df, col)

        assert df[col].notna().all(), (
            f"Column {col} contains nulls"
        )

def check_positive(df, col):
    check_col_in_df(df, col)

    assert (df[col] > 0).all(), (
        f"Non-positive value found in {col}"
    )

def check_not_negative(df, col):
    check_col_in_df(df, col)

    assert (df[col] >= 0).all(), (
        f"Negative value found in {col}"
    )

def check_not_blank(df, col):
    check_col_in_df(df, col)

    check_notna(df, [col])

    assert (df[col].str.strip() !="").all(), (
        f"{col} contains blank strings"
    )

def check_unique(df, col):
    check_col_in_df(df, col)

    assert df[col].is_unique, (
        f"{col} contains duplicate values"
    )

def check_unique_grain(df, cols):
    duplicates = df[df.duplicated(subset=cols, keep=False)]

    assert duplicates.empty, (
        f"Duplicate grain detected for {cols}\n"
        f"{duplicates.head().to_string()}"
    )

def check_dtype(df, col, type_check, type_name=None):
    check_col_in_df(df, col)
    
    assert type_check(df[col].dtype), (
        f"{col} is not {type_name or 'expected dtype'} "
        f"(got {df[col].dtype})"
    )

def check_flag_alignment(df, col, flag):
    check_col_in_df(df, col)

    assert (
        df[col].isna() ==
        df[flag]
    ).all()

def validate_string_column(df, col, required=True):
    check_col_in_df(df, col)
    if required:
        check_notna(df, [col])
        check_not_blank(df, col)

    check_dtype(
        df,
        col,
        pd.api.types.is_string_dtype,
        "string"
    )

def validate_numeric_column(df, col, required=True):
    check_col_in_df(df, col)

    if required:
        check_notna(df, [col])

    check_dtype(
        df,
        col,
        pd.api.types.is_numeric_dtype,
        "numeric"
    )

def validate_boolean_column(df, col, required=True):
    check_col_in_df(df, col)

    if required:
        check_notna(df, [col])

    check_dtype(
        df,
        col,
        pd.api.types.is_bool_dtype,
        "boolean"
    )

def validate_datetime_column(df, col, required=True):
    check_col_in_df(df, col)

    if required:
        check_notna(df, [col])

    check_dtype(
        df,
        col,
        pd.api.types.is_datetime64_dtype,
        "datetime"
    )

def validate_integer_column(df, col, required=True):
    check_col_in_df(df, col)

    if required:
        check_notna(df, [col])

    check_dtype(
        df,
        col,
        pd.api.types.is_numeric_dtype,
        "numeric"
    )

    non_null = df[col].dropna()

    assert (non_null % 1 == 0).all(), f"{col} must be integer-like"

    assert (df[col].dropna() >= 0).all()