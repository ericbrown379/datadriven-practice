SELECT
  endpoint,
  max_latency,
  rnk
FROM(
SELECT
  endpoint,
  MAX(latency) AS max_latency,
  DENSE_RANK() OVER (ORDER BY MAX(latency) DESC) AS rnk
FROM api_calls
WHERE STRFTIME('%Y', call_time) = '2026'
GROUP BY endpoint
)
WHERE rnk <= 10
ORDER BY rnk, endpoint
