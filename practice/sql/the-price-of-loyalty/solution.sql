


SELECT
  user_id,
  total_spend
FROM(
SELECT
    user_id,
    SUM(total_amount) AS total_spend,
    NTILE(100) OVER (ORDER BY SUM(total_amount) DESC) AS percentile_bucket
FROM transactions
WHERE transaction_date >= DATE('now', '-7 days')
GROUP BY user_id
) bucketed
WHERE percentile_bucket = 1
ORDER BY total_spend DESC;


    
