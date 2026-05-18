class SchemaBuilder:
    def create_schema_sql(self) -> str:
        return """
CREATE TABLE IF NOT EXISTS sales_master (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT,
    product_id TEXT,
    seller_id TEXT,
    price REAL,
    freight_value REAL,
    total_price REAL,
    order_status TEXT,
    order_purchase_timestamp TEXT,
    product_category_name TEXT
);

CREATE TABLE IF NOT EXISTS customer_master (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_unique_id TEXT,
    total_orders INTEGER,
    last_purchase_date TEXT,
    avg_review_score REAL,
    inactive_days INTEGER,
    customer_segment TEXT
);

CREATE TABLE IF NOT EXISTS inventory_master (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id TEXT,
    demand_count INTEGER,
    stock_risk TEXT
);

CREATE TABLE IF NOT EXISTS finance_master (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT,
    payment_sequential INTEGER,
    payment_type TEXT,
    payment_installments INTEGER,
    payment_value REAL,
    order_status TEXT
);

CREATE TABLE IF NOT EXISTS support_master (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    review_id TEXT,
    order_id TEXT,
    review_score INTEGER,
    review_comment_title TEXT,
    review_comment_message TEXT,
    customer_id TEXT,
    customer_unique_id TEXT
);
"""