SELECT
    rnk,
    variant,
    user_id
FROM (
SELECT 
    variant,
    user_id,
    value,
    DENSE_RANK() OVER (ORDER BY value DESC) AS rnk
FROM ab_results
WHERE test_name = 'onboarding_v3'
GROUP BY variant, user_id
)
WHERE rnk <= 10
ORDER BY rnk
