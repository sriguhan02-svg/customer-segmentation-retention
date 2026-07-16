-- sql_analysis.sql
-- Run with: sqlite3 processed/retail.db < sql_analysis.sql

-- 1. Revenue and customer count by segment (business-readable summary)
SELECT segment,
       COUNT(*) AS customers,
       ROUND(AVG(monetary), 2) AS avg_lifetime_value,
       ROUND(SUM(monetary), 2) AS total_revenue
FROM customer_rfm
GROUP BY segment
ORDER BY total_revenue DESC;

-- 2. Monthly revenue trend with MoM growth (CTE + LAG window function)
WITH monthly AS (
    SELECT strftime('%Y-%m', InvoiceDate) AS month, SUM(Revenue) AS revenue
    FROM transactions
    WHERE is_cancelled = 0
    GROUP BY month
)
SELECT month, revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- 3. Top 10 customers by revenue, ranked, with their segment (window function + join)
SELECT t.Customer_ID,
       r.segment,
       ROUND(SUM(t.Revenue), 2) AS total_revenue,
       RANK() OVER (ORDER BY SUM(t.Revenue) DESC) AS revenue_rank
FROM transactions t
JOIN customer_rfm r ON t.Customer_ID = r.Customer_ID
WHERE t.is_cancelled = 0
GROUP BY t.Customer_ID
ORDER BY total_revenue DESC
LIMIT 10;

-- 4. Cohort retention: % of each signup month's customers still buying in later months
WITH first_purchase AS (
    SELECT Customer_ID, MIN(strftime('%Y-%m', InvoiceDate)) AS cohort_month
    FROM transactions
    WHERE is_cancelled = 0
    GROUP BY Customer_ID
),
activity AS (
    SELECT DISTINCT t.Customer_ID, strftime('%Y-%m', t.InvoiceDate) AS active_month
    FROM transactions t
    WHERE t.is_cancelled = 0
)
SELECT f.cohort_month,
       a.active_month,
       COUNT(DISTINCT a.Customer_ID) AS active_customers
FROM first_purchase f
JOIN activity a ON f.Customer_ID = a.Customer_ID
WHERE a.active_month >= f.cohort_month
GROUP BY f.cohort_month, a.active_month
ORDER BY f.cohort_month, a.active_month;

-- 5. Country revenue contribution % of total (window function, no self-join needed)
SELECT Country,
       ROUND(SUM(Revenue), 2) AS country_revenue,
       ROUND(100.0 * SUM(Revenue) / SUM(SUM(Revenue)) OVER (), 2) AS pct_of_total
FROM transactions
WHERE is_cancelled = 0
GROUP BY Country
ORDER BY country_revenue DESC
LIMIT 10;

-- 6. Top 10 products by revenue
SELECT StockCode, Description,
       ROUND(SUM(Revenue), 2) AS product_revenue,
       SUM(Quantity) AS units_sold
FROM transactions
WHERE is_cancelled = 0
GROUP BY StockCode, Description
ORDER BY product_revenue DESC
LIMIT 10;

-- 7. Products with highest cancellation rate (min 20 orders, business-relevant filter via HAVING)
SELECT StockCode, Description,
       COUNT(*) AS total_orders,
       SUM(is_cancelled) AS cancelled_orders,
       ROUND(100.0 * SUM(is_cancelled) / COUNT(*), 1) AS cancellation_rate_pct
FROM transactions
GROUP BY StockCode, Description
HAVING COUNT(*) >= 20
ORDER BY cancellation_rate_pct DESC
LIMIT 10;

-- 8. Pure-SQL RFM tier logic (CASE), independent of the Python version — proves the technique
-- isn't a pandas black box; useful if asked "can you do this without Python?"
WITH cust_agg AS (
    SELECT Customer_ID,
           MAX(InvoiceDate) AS last_purchase,
           COUNT(DISTINCT Invoice) AS frequency,
           SUM(Revenue) AS monetary
    FROM transactions
    WHERE is_cancelled = 0
    GROUP BY Customer_ID
)
SELECT Customer_ID, frequency, ROUND(monetary, 2) AS monetary,
       CASE
           WHEN frequency >= 10 AND monetary >= 2000 THEN 'Champions'
           WHEN frequency <= 2 AND monetary < 200 THEN 'Lost'
           ELSE 'Needs Attention'
       END AS quick_segment
FROM cust_agg
ORDER BY monetary DESC
LIMIT 20;