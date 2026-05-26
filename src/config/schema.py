# Inventory ingestion

INVENTORY_REQUIRED_COLUMNS = {
    "count_1",
    "item_num"
}

INVENTORY_COLUMN_RENAME_MAP = {
    "count_1": "quantity_on_hand",
    "item_num": "sku"
}

# Price ingestion

PRICES_REQUIRED_COLUMNS = {
    "item_num", "unit_price"
}

PRICES_COLUMN_RENAME_MAP = {
    "item_num": "sku",
    "unit_price": "unit_cost"
}

# Item ingestion

ITEMS_REQUIRED_COLUMNS = {"item_num", "description", "uom"}

ITEMS_COLUMN_RENAME_MAP = {
    "item_num": "sku",
    "description": "description",
    "uom": "uom"
}

# Purchase history ingestion

PURCHASES_REQUIRED_COLUMNS = {
    "purchase_order",
    "item_number",
    "unit_price",
    "price_unit",
    "site",
    "quantity",
    "created_date_and_time"
}

PURCHASES_IDENTIFIER_COLUMNS = {
    "purchase_order",
    "item_number",
    "site"
}

PURCHASES_COLUMN_RENAME_MAP = {
    "purchase_order": "po_number",
    "item_number": "sku",
    "unit_price": "unit_cost",
    "price_unit": "price_unit",
    "site": "location_code",
    "quantity": "ordered_quantity",
    "created_date_and_time": "created_datetime"
}

# Analysis views

FACT_INVENTORY_COLUMN_ORDER = [
    # Item info
    "sku",
    "description",
    "uom",

    # Business grain
    "region",
    "department",

    # Measures
    "quantity_on_hand",
    "unit_cost",
    "inventory_value",

    # Time
    "snapshot_date",
    "year",
    "month",
    "month_name",
    "quarter",
    "year_month",

    # Flags
    "is_placeholder_cost",
    "is_missing_cost",

    # Keys
    "snapshot_date_key",
    "location_key",
    "item_key",

    # Lineage
    "source_file"
]

FACT_PURCHASES_COLUMN_ORDER = [
    # Item info
    "sku",

    # Business grain
    "po_number",
    "region",
    "department",

    # Measures
    "ordered_quantity",
    "normalized_unit_cost",
    "extended_cost",

    # Time
    "year",
    "month",
    "month_name",
    "quarter",
    "year_month",
    "created_datetime",

    # Flags
    "is_missing_item_key",
    "is_missing_location_key",
    "is_missing_month_key",
    "is_invalid_location",

    # Keys
    "item_key",
    "location_key",
    "purchase_month_key",

    # Lineage
    "source_file"
]