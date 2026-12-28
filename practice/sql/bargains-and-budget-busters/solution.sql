with all_costs AS (
  SELECT region, svc_name, amount FROM cloud_costs
  UNION ALL 
  SELECT region, svc_name, amount FROM cost_allocs
),
svc_extremes AS (
    SELECT
        region,
        svc_name,
        MAX(amount) AS max_amt,
        MIN(amount) AS min_amt
    FROM all_costs
    WHERE amount IS NOT NULL
    GROUP BY region, svc_name
),
ranked AS (
    SELECT
      region,
      svc_name,
      ROW_NUMBER() OVER (PARTITION BY region ORDER BY max_amt DESC, svc_name) AS rn_high,
      ROW_NUMBER() OVER (PARTITION BY region ORDER BY min_amt ASC, svc_name) AS rn_low
    FROM svc_extremes
)
SELECT
  region,
  MAX(CASE WHEN rn_high = 1 THEN svc_name END) AS most_expensive,
  MAX(CASE WHEN rn_low = 1 THEN svc_name END) AS cheapest
FROM ranked
GROUP BY region
ORDER BY region;
