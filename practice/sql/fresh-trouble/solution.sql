WITH daily AS(
  SELECT
      DATE(first_at) AS error_date,
      COUNT(*) AS error_count
  FROM err_tracks
  WHERE first_at IS NOT NULL
  GROUP BY DATE(first_at)
)
SELECT
  error_date,
  error_count,
  LAG(error_count) OVER (ORDER BY error_date) AS prev_count,
  error_count - LAG(error_count) OVER (ORDER BY error_date) AS day_over_day_change
FROM daily
ORDER BY error_date;
