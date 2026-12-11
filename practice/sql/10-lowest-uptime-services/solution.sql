


WITH service_min AS (
SELECT 
    svc_name,
    MIN(uptime) AS min_uptime
 FROM svc_health 
 GROUP BY svc_name
 ),
 ranked AS (
     SELECT 
       svc_name,
       min_uptime,
       DENSE_RANK() OVER (ORDER BY min_uptime ASC) AS rk
     FROM service_min
 )
 SELECT
     svc_name,
     min_uptime
 FROM ranked
 WHERE rk <= 10
 ORDER BY min_uptime ASC;
       
 
 
