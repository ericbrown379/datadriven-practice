from pyspark.sql import functions as F, Window

daily = (
  err_tracks
  .filter(F.col("first_at").isNotNull())
  .groupBy(F.to_date("first_at").alias("error_date"))
  .agg(F.count("*").alias("error_count"))
)


w = Window.orderBy("error_date")

result = (
  daily
  .withColumn("prev_count", F.lag("error_count").over(w))
  .withColumn("daya_over_day_change", F.col("error_count") - F.col("prev_count"))
  .orderBy("error_date")
)

result.show(200, False)
