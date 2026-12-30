-- 1. Customer RFM & Segment Analytics
CREATE OR REPLACE VIEW vw_customer_rfm AS
WITH customer_metrics AS (
    SELECT
        c.customer_id,
        c.first_name || ' ' || c.last_name AS customer_name,
        c.city,
        c.province,
        MAX(o.order_date) AS last_order_date,
        COUNT(DISTINCT o.order_id) AS frequency,
        SUM(oi.quantity * p.unit_price - oi.discount_amount) AS monetary_value
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    JOIN products p ON oi.product_id = p.product_id
    GROUP BY c.customer_id, c.first_name, c.last_name, c.city, c.province
),
rfm_ranked AS (
    SELECT
        *,
        (CURRENT_DATE - last_order_date) AS recency_days,
        NTILE(4) OVER (ORDER BY (CURRENT_DATE - last_order_date) ASC) AS r_score,
        NTILE(4) OVER (ORDER BY frequency ASC) AS f_score,
        NTILE(4) OVER (ORDER BY monetary_value ASC) AS m_score
    FROM customer_metrics
)
SELECT
    customer_id,
    customer_name,
    city,
    province,
    last_order_date,
    recency_days,
    frequency,
    ROUND(monetary_value, 2) AS monetary_value,
    (r_score + f_score + m_score) AS overall_rfm_score,
    CASE
        WHEN (r_score + f_score + m_score) >= 10 THEN 'Champion'
        WHEN (r_score + f_score + m_score) >= 7 THEN 'Loyal Customer'
        WHEN (r_score + f_score + m_score) >= 4 THEN 'Potential Loyalist'
        ELSE 'At Risk'
    END AS customer_segment
FROM rfm_ranked;

-- 2. Create a View for Store & Channel Performance Analytics
CREATE OR REPLACE VIEW vw_store_sales_performance AS
SELECT 
    s.store_id,
    s.store_name,
    s.city,
    s.province,
    s.manager_name,
    o.store_channel,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.quantity) AS total_units_sold,
    ROUND(SUM(oi.quantity * p.unit_price - oi.discount_amount), 2) AS gross_revenue,
    ROUND(AVG(oi.quantity * p.unit_price - oi.discount_amount), 2) AS average_order_value
FROM stores s
JOIN orders o ON s.store_id = o.store_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
GROUP BY s.store_id, s.store_name, s.city, s.province, s.manager_name, o.store_channel;