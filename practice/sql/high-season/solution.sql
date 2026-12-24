SELECT
  year_month,
  total_sales
FROM (
SELECT
    strftime('%Y-%m', transaction_date) AS year_month,
    SUM(total_amount) AS total_sales,
    DENSE_RANK() OVER (ORDER BY SUM(total_amount) DESC) AS rnk
FROM transactions
GROUP BY year_month
) ranked
WHERE rnk <= 3
