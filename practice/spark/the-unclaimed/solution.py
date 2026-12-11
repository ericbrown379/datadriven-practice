from pyspark.sql import functions as F


bounds = employees.agg(
  F.min("user_id").alias("lo"),
  F.max("user_id").alias("hi"),
)

all_ids = bounds.select(
  F.explode(F.sequence(F.col("lo"), F.col("hi"))).alias("missing_user_id")
)

held = (
  employees
  .where(F.col("user_id").isNotNull())
  .select(F.col("user_id").alias("missing_user_id"))
  .distinct()
)

result = (
  all_ids
  .join(held, on="missing_user_id", how="left_anti")
  .orderBy("missing_user_id")
)
