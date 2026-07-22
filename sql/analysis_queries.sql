-- ============================================================
-- analysis_queries.sql
-- Analytical SQL queries used in the E-Commerce Sales Analytics project
-- Database: SQLite (data/ecommerce.db)
-- ============================================================

-- 1. Monthly revenue trend
SELECT
    strftime('%Y-%m', o.order_date) AS month,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY month
ORDER BY month;

-- 2. Top 10 best-selling products by revenue
SELECT
    p.name,
    p.category,
    SUM(oi.quantity) AS units_sold,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.product_id
ORDER BY revenue DESC
LIMIT 10;

-- 3. Revenue share by category
SELECT
    p.category,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue,
    ROUND(
        100.0 * SUM(oi.quantity * oi.unit_price) /
        (SELECT SUM(quantity * unit_price) FROM order_items), 2
    ) AS pct_of_total_revenue
FROM order_items oi
JOIN products p ON p.product_id = oi.product_id
GROUP BY p.category
ORDER BY revenue DESC;

-- 4. Top 10 customers by lifetime spend
SELECT
    c.name,
    c.city,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.quantity * oi.unit_price), 2) AS lifetime_spend
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.customer_id
ORDER BY lifetime_spend DESC
LIMIT 10;

-- 5. RFM-style segmentation inputs (Recency, Frequency, Monetary)
-- Recency = days since last order (relative to most recent date in dataset)
WITH last_date AS (
    SELECT MAX(order_date) AS max_date FROM orders
),
customer_orders AS (
    SELECT
        o.customer_id,
        COUNT(DISTINCT o.order_id) AS frequency,
        ROUND(SUM(oi.quantity * oi.unit_price), 2) AS monetary,
        MAX(o.order_date) AS last_order_date
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY o.customer_id
)
SELECT
    co.customer_id,
    c.name,
    CAST(julianday((SELECT max_date FROM last_date)) - julianday(co.last_order_date) AS INTEGER) AS recency_days,
    co.frequency,
    co.monetary
FROM customer_orders co
JOIN customers c ON c.customer_id = co.customer_id
ORDER BY co.monetary DESC;

-- 6. Repeat purchase rate (% of customers with more than 1 order)
SELECT
    ROUND(
        100.0 * COUNT(CASE WHEN order_count > 1 THEN 1 END) / COUNT(*), 2
    ) AS repeat_customer_pct
FROM (
    SELECT customer_id, COUNT(*) AS order_count
    FROM orders
    GROUP BY customer_id
);

-- 7. Average order value (AOV) trend by month
SELECT
    strftime('%Y-%m', o.order_date) AS month,
    ROUND(SUM(oi.quantity * oi.unit_price) * 1.0 / COUNT(DISTINCT o.order_id), 2) AS avg_order_value
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY month
ORDER BY month;
