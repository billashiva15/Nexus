-- =====================================================
-- NEXUS AI ERP CRM DEMO SEED DATA
-- =====================================================

INSERT INTO customers (
    customer_id,
    customer_unique_id,
    customer_city,
    customer_state,
    customer_segment
)
VALUES
(
    'CUST001',
    'UNIQUE001',
    'Hyderabad',
    'Telangana',
    'loyal'
),
(
    'CUST002',
    'UNIQUE002',
    'Bangalore',
    'Karnataka',
    'regular'
);

-- =====================================================

INSERT INTO sellers (
    seller_id,
    seller_city,
    seller_state,
    seller_performance
)
VALUES
(
    'SELLER001',
    'Mumbai',
    'Maharashtra',
    'high'
),
(
    'SELLER002',
    'Delhi',
    'Delhi',
    'medium'
);

-- =====================================================

INSERT INTO products (
    product_id,
    product_category_name,
    product_name_length,
    product_description_length,
    product_photos_qty,
    stock_risk
)
VALUES
(
    'PROD001',
    'electronics',
    45,
    350,
    4,
    'medium'
),
(
    'PROD002',
    'fashion',
    32,
    200,
    3,
    'low'
);

-- =====================================================

INSERT INTO orders (
    order_id,
    customer_id,
    order_status,
    total_price
)
VALUES
(
    'ORDER001',
    'CUST001',
    'delivered',
    25000
),
(
    'ORDER002',
    'CUST002',
    'processing',
    5400
);

-- =====================================================

INSERT INTO payments (
    order_id,
    payment_type,
    payment_installments,
    payment_value,
    transaction_risk
)
VALUES
(
    'ORDER001',
    'credit_card',
    2,
    25000,
    'low'
),
(
    'ORDER002',
    'upi',
    1,
    5400,
    'low'
);

-- =====================================================

INSERT INTO workflows (
    workflow_id,
    title,
    description,
    department,
    requested_by,
    risk_level,
    approval_required,
    status
)
VALUES
(
    'WF001',
    'Festival Campaign Workflow',
    'Launch Diwali discount campaign',
    'Sales',
    'Sales Manager',
    'medium',
    1,
    'pending_approval'
);

-- =====================================================

INSERT INTO approvals (
    approval_id,
    title,
    description,
    requested_by,
    approval_required_from,
    risk_level,
    status
)
VALUES
(
    'APP001',
    'Approve Inventory Restock',
    'Restock high-demand electronics inventory',
    'Inventory Manager',
    'CEO',
    'high',
    'pending'
);

-- =====================================================

INSERT INTO support_tickets (
    ticket_id,
    customer_id,
    issue,
    priority,
    status
)
VALUES
(
    'TICKET001',
    'CUST001',
    'Refund request for damaged product',
    'high',
    'open'
);

-- =====================================================

INSERT INTO audit_logs (
    actor,
    action,
    details
)
VALUES
(
    'Workflow Agent',
    'Workflow Created',
    'Created festival campaign workflow'
);