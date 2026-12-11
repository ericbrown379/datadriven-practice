
SELECT
  ad_campaign,
  total_revenue
FROM(
SELECT
    ad_campaign,
    SUM(revenue) AS total_revenue,
    DENSE_RANK() OVER (ORDER BY SUM(revenue) DESC) AS rnk
FROM ad_impressions
WHERE LOWER(ad_campaign) NOT LIKE '%test%'
GROUP BY ad_campaign
) ranked
WHERE rnk <= 2
