WITH events AS (
  -- start events (+1)
  SELECT 
    CAST(started AS DATETIME) AS ts,
    1 AS delta
  FROM batch_jobs
  WHERE started IS NOT NULL
    AND ended IS NOT NULL

  UNION ALL

  -- end events (-1)
  SELECT 
    CAST(ended AS DATETIME) AS ts,
    -1 AS delta
  FROM batch_jobs
  WHERE started IS NOT NULL
    AND ended IS NOT NULL
),
running AS (
  SELECT 
    ts,
    delta,
    SUM(delta) OVER (ORDER BY ts, delta) AS concurrent_jobs
  FROM events
)
SELECT 
  MAX(concurrent_jobs) AS peak_concurrent_jobs
FROM running;
