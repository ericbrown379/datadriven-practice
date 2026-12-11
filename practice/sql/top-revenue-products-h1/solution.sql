



SELECT
  product_id,
  total_revenue
FROM
  (
SELECT
    product_id,
    SUM(total_amount) AS total_revenue,
    DENSE_RANK() OVER (ORDER BY SUM(total_amount) DESC) AS rnk
FROM transactions
WHERE CAST(STRFTIME('%m', transaction_date) AS INTEGER) BETWEEN 1 AND 6
GROUP BY product_id
) AS ranked
WHERE rnk <= 5
ORDER BY total_revenue DESC
