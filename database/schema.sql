-- =====================================================
-- NEXUS AI ERP CRM DATABASE SCHEMA
-- =====================================================

CREATE TABLE IF NOT EXISTS customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    customer_id TEXT UNIQUE NOT NULL,
    customer_unique_id TEXT NOT NULL,

    customer_city TEXT,
    customer_state TEXT,

    customer_segment TEXT DEFAULT 'regular',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS sellers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    seller_id TEXT UNIQUE NOT NULL,

    seller_city TEXT,
    seller_state TEXT,

    seller_performance TEXT DEFAULT 'medium',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    product_id TEXT UNIQUE NOT NULL,

    product_category_name TEXT,

    product_name_length INTEGER DEFAULT 0,
    product_description_length INTEGER DEFAULT 0,
    product_photos_qty INTEGER DEFAULT 0,

    product_weight_g REAL DEFAULT 0,
    product_length_cm REAL DEFAULT 0,
    product_height_cm REAL DEFAULT 0,
    product_width_cm REAL DEFAULT 0,

    stock_risk TEXT DEFAULT 'low',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    order_id TEXT UNIQUE NOT NULL,

    customer_id TEXT NOT NULL,

    order_status TEXT,

    order_purchase_timestamp TEXT,
    order_approved_at TEXT,

    order_delivered_carrier_date TEXT,
    order_delivered_customer_date TEXT,

    order_estimated_delivery_date TEXT,

    total_price REAL DEFAULT 0,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS payments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    order_id TEXT NOT NULL,

    payment_sequential INTEGER DEFAULT 1,

    payment_type TEXT,

    payment_installments INTEGER DEFAULT 1,

    payment_value REAL DEFAULT 0,

    transaction_risk TEXT DEFAULT 'low',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS workflows (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    workflow_id TEXT UNIQUE NOT NULL,

    title TEXT NOT NULL,

    description TEXT,

    department TEXT,

    requested_by TEXT NOT NULL,

    risk_level TEXT DEFAULT 'medium',

    approval_required BOOLEAN DEFAULT 1,

    status TEXT DEFAULT 'pending_approval',

    created_at TEXT,

    executed_at TEXT
);

-- =====================================================

CREATE TABLE IF NOT EXISTS approvals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    approval_id TEXT UNIQUE NOT NULL,

    title TEXT NOT NULL,

    description TEXT,

    requested_by TEXT NOT NULL,

    approval_required_from TEXT NOT NULL,

    risk_level TEXT DEFAULT 'medium',

    status TEXT DEFAULT 'pending',

    comment TEXT,

    created_at TEXT,

    updated_at TEXT
);

-- =====================================================

CREATE TABLE IF NOT EXISTS automation_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    workflow_name TEXT,

    action TEXT,

    status TEXT,

    triggered_by TEXT,

    details TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS support_tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    ticket_id TEXT UNIQUE NOT NULL,

    customer_id TEXT,

    issue TEXT,

    priority TEXT DEFAULT 'low',

    status TEXT DEFAULT 'open',

    assigned_to TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE TABLE IF NOT EXISTS audit_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,

    actor TEXT,

    action TEXT,

    details TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- =====================================================

CREATE INDEX IF NOT EXISTS idx_orders_customer
ON orders(customer_id);

CREATE INDEX IF NOT EXISTS idx_payments_order
ON payments(order_id);

CREATE INDEX IF NOT EXISTS idx_products_category
ON products(product_category_name);

CREATE INDEX IF NOT EXISTS idx_workflows_status
ON workflows(status);

CREATE INDEX IF NOT EXISTS idx_approvals_status
ON approvals(status);