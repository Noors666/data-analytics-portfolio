-- name: monthly_sales
SELECT substr(order_date, 1, 7) AS month, COUNT(*) AS orders,
       COUNT(DISTINCT customer_id) AS customers,
       ROUND(SUM(amount), 2) AS revenue,
       ROUND(AVG(amount), 2) AS avg_order_value
FROM orders GROUP BY month ORDER BY month;

-- name: customer_segments
WITH c AS (
  SELECT customer_id, COUNT(*) AS orders, SUM(amount) AS revenue,
         julianday('2026-01-01') - julianday(MAX(order_date)) AS days_since
  FROM orders GROUP BY customer_id
), s AS (
  SELECT *, CASE
    WHEN days_since <= 60 AND orders >= 6 THEN 'Loyal'
    WHEN days_since > 90 AND orders >= 6 THEN 'At risk'
    WHEN days_since > 90 THEN 'Inactive'
    ELSE 'Regular' END AS segment
  FROM c
)
SELECT segment, COUNT(*) AS customers, ROUND(SUM(revenue), 2) AS revenue,
       ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM s), 1) AS revenue_pct
FROM s GROUP BY segment ORDER BY SUM(revenue) DESC;
