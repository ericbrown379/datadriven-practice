from pyspark.sql import functions as F

u = users.select("user_id")


a = ad_impressions.select("user_id")


def count_join(how, label):
  return (
    u.join(a, "user_id", how)
    .agg(F.count("*").alias("row_count"))
    .select(F.lit(label).alias("join_type"), "row_count")
  )

result = (
  count_join("inner", "inner_join")
  .unionAll(count_join("left", "left_join"))
  .unionAll(count_join("full", "full_outer_join"))
)

result.show(200, False)
