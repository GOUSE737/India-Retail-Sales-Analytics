-- ============================================================
--  India Retail Analytics — MySQL Database Schema & Queries
--  Project  : India Retail Sales Analysis (2023-2024)
--  Author   : [Your Name]
--  Database : india_retail_db
-- ============================================================

-- ── CREATE DATABASE ──────────────────────────────────────
CREATE DATABASE IF NOT EXISTS india_retail_db;
USE india_retail_db;

-- ── TABLE: DIM_PRODUCT ───────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_product (
    product_id      INT AUTO_INCREMENT PRIMARY KEY,
    product_name    VARCHAR(100) NOT NULL,
    category        VARCHAR(50)  NOT NULL,
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ── TABLE: DIM_CUSTOMER ──────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_customer (
    customer_id     VARCHAR(10) PRIMARY KEY,
    gender          ENUM('Male','Female','Other') NOT NULL,
    age_group       VARCHAR(10) NOT NULL
);

-- ── TABLE: DIM_LOCATION ──────────────────────────────────
CREATE TABLE IF NOT EXISTS dim_location (
    location_id     INT AUTO_INCREMENT PRIMARY KEY,
    city            VARCHAR(50) NOT NULL,
    state           VARCHAR(50) NOT NULL,
    zone            VARCHAR(20) NOT NULL  -- North/South/East/West
);

-- ── TABLE: FACT_SALES ────────────────────────────────────
CREATE TABLE IF NOT EXISTS fact_sales (
    order_id        VARCHAR(15)  PRIMARY KEY,
    order_date      DATE         NOT NULL,
    month           VARCHAR(5)   NOT NULL,
    year            YEAR         NOT NULL,
    quarter         CHAR(2)      NOT NULL,
    customer_id     VARCHAR(10),
    location_id     INT,
    product_id      INT,
    channel         ENUM('Online','In-Store','Mobile App') NOT NULL,
    unit_price      DECIMAL(10,2) NOT NULL,
    units_sold      INT           NOT NULL,
    discount_pct    TINYINT       NOT NULL DEFAULT 0,
    selling_price   DECIMAL(10,2) NOT NULL,
    revenue         DECIMAL(12,2) NOT NULL,
    payment_mode    VARCHAR(20)   NOT NULL,
    rating          TINYINT       NOT NULL,
    return_status   ENUM('Yes','No') NOT NULL DEFAULT 'No',
    FOREIGN KEY (customer_id) REFERENCES dim_customer(customer_id),
    FOREIGN KEY (location_id) REFERENCES dim_location(location_id),
    FOREIGN KEY (product_id)  REFERENCES dim_product(product_id)
);

-- ── INDEXES ──────────────────────────────────────────────
CREATE INDEX idx_order_date  ON fact_sales(order_date);
CREATE INDEX idx_category    ON dim_product(category);
CREATE INDEX idx_city        ON dim_location(city);
CREATE INDEX idx_state       ON dim_location(state);

-- ===========================================================
--  ANALYTICAL QUERIES
-- ===========================================================

-- ── Q1: Total Revenue & Orders Overview ─────────────────────
SELECT
    COUNT(order_id)                     AS total_orders,
    SUM(units_sold)                     AS total_units_sold,
    ROUND(SUM(revenue), 0)              AS total_revenue_inr,
    ROUND(AVG(revenue), 2)              AS avg_order_value,
    ROUND(AVG(rating), 2)               AS avg_customer_rating,
    ROUND(SUM(CASE WHEN return_status = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS return_rate_pct
FROM fact_sales;

-- ── Q2: Monthly Revenue Trend ────────────────────────────────
SELECT
    year,
    month,
    COUNT(order_id)          AS orders,
    SUM(units_sold)          AS units_sold,
    ROUND(SUM(revenue), 0)   AS revenue_inr,
    ROUND(AVG(revenue), 0)   AS avg_order_value
FROM fact_sales
GROUP BY year, month
ORDER BY year, FIELD(month,'Jan','Feb','Mar','Apr','May','Jun',
                           'Jul','Aug','Sep','Oct','Nov','Dec');

-- ── Q3: Revenue by Category ─────────────────────────────────
SELECT
    p.category,
    COUNT(s.order_id)             AS total_orders,
    SUM(s.units_sold)             AS total_units,
    ROUND(SUM(s.revenue), 0)      AS total_revenue,
    ROUND(AVG(s.revenue), 0)      AS avg_order_value,
    ROUND(AVG(s.discount_pct), 1) AS avg_discount_pct,
    ROUND(SUM(s.revenue) * 100.0 / (SELECT SUM(revenue) FROM fact_sales), 2) AS revenue_share_pct
FROM fact_sales s
JOIN dim_product p ON s.product_id = p.product_id
GROUP BY p.category
ORDER BY total_revenue DESC;

-- ── Q4: Top 10 Products by Revenue ──────────────────────────
SELECT
    p.product_name,
    p.category,
    COUNT(s.order_id)       AS orders,
    SUM(s.units_sold)       AS units,
    ROUND(SUM(s.revenue),0) AS revenue_inr
FROM fact_sales s
JOIN dim_product p ON s.product_id = p.product_id
GROUP BY p.product_name, p.category
ORDER BY revenue_inr DESC
LIMIT 10;

-- ── Q5: City-wise Sales Performance ─────────────────────────
SELECT
    l.city,
    l.state,
    COUNT(s.order_id)            AS orders,
    ROUND(SUM(s.revenue), 0)     AS revenue_inr,
    ROUND(AVG(s.revenue), 0)     AS avg_order_value,
    ROUND(AVG(s.rating), 2)      AS avg_rating,
    ROUND(SUM(CASE WHEN s.return_status='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS return_rate
FROM fact_sales s
JOIN dim_location l ON s.location_id = l.location_id
GROUP BY l.city, l.state
ORDER BY revenue_inr DESC;

-- ── Q6: Payment Mode Analysis ────────────────────────────────
SELECT
    payment_mode,
    COUNT(order_id)              AS transactions,
    ROUND(SUM(revenue), 0)       AS revenue_inr,
    ROUND(AVG(revenue), 0)       AS avg_order_value,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM fact_sales), 2) AS txn_share_pct
FROM fact_sales
GROUP BY payment_mode
ORDER BY transactions DESC;

-- ── Q7: Channel Performance ──────────────────────────────────
SELECT
    channel,
    COUNT(order_id)          AS orders,
    ROUND(SUM(revenue),0)    AS revenue_inr,
    ROUND(AVG(revenue),0)    AS avg_order_value,
    ROUND(AVG(rating),2)     AS avg_rating
FROM fact_sales
GROUP BY channel
ORDER BY revenue_inr DESC;

-- ── Q8: Customer Demographics Segmentation ──────────────────
SELECT
    c.age_group,
    c.gender,
    COUNT(DISTINCT s.customer_id)  AS unique_customers,
    COUNT(s.order_id)              AS total_orders,
    ROUND(SUM(s.revenue),0)        AS total_revenue,
    ROUND(AVG(s.revenue),0)        AS avg_spend
FROM fact_sales s
JOIN dim_customer c ON s.customer_id = c.customer_id
GROUP BY c.age_group, c.gender
ORDER BY c.age_group, c.gender;

-- ── Q9: Quarterly YoY Comparison ────────────────────────────
SELECT
    quarter,
    SUM(CASE WHEN year=2023 THEN revenue ELSE 0 END)  AS revenue_2023,
    SUM(CASE WHEN year=2024 THEN revenue ELSE 0 END)  AS revenue_2024,
    ROUND((SUM(CASE WHEN year=2024 THEN revenue ELSE 0 END) -
           SUM(CASE WHEN year=2023 THEN revenue ELSE 0 END)) * 100.0 /
           NULLIF(SUM(CASE WHEN year=2023 THEN revenue ELSE 0 END), 0), 2) AS yoy_growth_pct
FROM fact_sales
GROUP BY quarter
ORDER BY quarter;

-- ── Q10: Discount Impact on Revenue ─────────────────────────
SELECT
    CASE
        WHEN discount_pct = 0  THEN 'No Discount'
        WHEN discount_pct <= 10 THEN 'Low (1-10%)'
        WHEN discount_pct <= 20 THEN 'Medium (11-20%)'
        ELSE 'High (21%+)'
    END AS discount_bucket,
    COUNT(order_id)         AS orders,
    ROUND(SUM(revenue),0)   AS revenue_inr,
    ROUND(AVG(rating),2)    AS avg_rating,
    ROUND(SUM(CASE WHEN return_status='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS return_rate
FROM fact_sales
GROUP BY discount_bucket
ORDER BY FIELD(discount_bucket,'No Discount','Low (1-10%)','Medium (11-20%)','High (21%+)');

-- ── Q11: RFM Customer Segmentation (Recency-Frequency-Monetary) ──
WITH rfm_base AS (
    SELECT
        customer_id,
        DATEDIFF((SELECT MAX(order_date) FROM fact_sales), MAX(order_date)) AS recency_days,
        COUNT(order_id)          AS frequency,
        ROUND(SUM(revenue), 0)   AS monetary
    FROM fact_sales
    GROUP BY customer_id
),
rfm_scored AS (
    SELECT *,
        NTILE(5) OVER (ORDER BY recency_days DESC) AS R_score,
        NTILE(5) OVER (ORDER BY frequency ASC)     AS F_score,
        NTILE(5) OVER (ORDER BY monetary ASC)      AS M_score
    FROM rfm_base
)
SELECT
    customer_id, recency_days, frequency, monetary,
    R_score, F_score, M_score,
    (R_score + F_score + M_score) AS rfm_total,
    CASE
        WHEN (R_score + F_score + M_score) >= 13 THEN 'Champions'
        WHEN (R_score + F_score + M_score) >= 10 THEN 'Loyal Customers'
        WHEN (R_score + F_score + M_score) >= 7  THEN 'Potential Loyalists'
        WHEN (R_score + F_score + M_score) >= 5  THEN 'At Risk'
        ELSE 'Lost Customers'
    END AS customer_segment
FROM rfm_scored
ORDER BY rfm_total DESC;

-- ── Q12: State-wise Revenue with Running Total ───────────────
SELECT
    l.state,
    ROUND(SUM(s.revenue),0) AS revenue_inr,
    ROUND(SUM(SUM(s.revenue)) OVER (ORDER BY SUM(s.revenue) DESC), 0) AS running_total,
    ROUND(SUM(s.revenue)*100.0 / SUM(SUM(s.revenue)) OVER (), 2) AS pct_of_total
FROM fact_sales s
JOIN dim_location l ON s.location_id = l.location_id
GROUP BY l.state
ORDER BY revenue_inr DESC;

-- ── VIEW: Executive Summary ───────────────────────────────────
CREATE OR REPLACE VIEW v_executive_summary AS
SELECT
    s.year,
    s.quarter,
    l.state,
    p.category,
    s.channel,
    COUNT(s.order_id)         AS orders,
    SUM(s.units_sold)         AS units_sold,
    ROUND(SUM(s.revenue),0)   AS revenue_inr,
    ROUND(AVG(s.revenue),0)   AS avg_order_value,
    ROUND(AVG(s.rating),2)    AS avg_rating,
    ROUND(SUM(CASE WHEN s.return_status='Yes' THEN 1 ELSE 0 END)*100.0/COUNT(*),2) AS return_rate
FROM fact_sales s
JOIN dim_location l ON s.location_id = l.location_id
JOIN dim_product  p ON s.product_id  = p.product_id
GROUP BY s.year, s.quarter, l.state, p.category, s.channel;

-- ── STORED PROCEDURE: Monthly Report ─────────────────────────
DELIMITER $$
CREATE PROCEDURE sp_monthly_report(IN p_year INT, IN p_month VARCHAR(5))
BEGIN
    SELECT
        p.category,
        COUNT(s.order_id)        AS orders,
        SUM(s.units_sold)        AS units_sold,
        ROUND(SUM(s.revenue),0)  AS revenue_inr,
        ROUND(AVG(s.discount_pct),1) AS avg_discount
    FROM fact_sales s
    JOIN dim_product p ON s.product_id = p.product_id
    WHERE s.year = p_year AND s.month = p_month
    GROUP BY p.category
    ORDER BY revenue_inr DESC;
END$$
DELIMITER ;
-- CALL sp_monthly_report(2024, 'Mar');
