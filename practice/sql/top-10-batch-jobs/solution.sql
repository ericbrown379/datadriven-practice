


SELECT
    job_name,
    rnk
FROM (
SELECT 
    job_name,
    DENSE_RANK() OVER (ORDER BY rows_done DESC) AS rnk
FROM batch_jobs
) ranked
WHERE rnk <= 10
ORDER BY rnk, job_name
