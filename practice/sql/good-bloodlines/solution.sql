SELECT
  framework,
  avg_accuracy
FROM (
SELECT
    framework,
    AVG(accuracy) AS avg_accuracy,
    DENSE_RANK() OVER (ORDER BY AVG(accuracy) DESC) AS rnk
 FROM ml_models
 GROUP BY framework 
 ) AS ranked
 WHERE rnk <= 3;
   
