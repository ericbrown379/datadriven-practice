from pyspark.sql import functions as F

result = (
  api_calls
  .groupBy("endpoint")
  .agg(F.countDistinct("user_id").alias("user_count"))
  .orderBy(F.desc("user_count"))
)

result.show(200, False)
