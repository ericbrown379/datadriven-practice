from pyspark.sql import functions as F, Window

w = Window.partitionBy("svc_name").orderBy("bill_date", "cost_id")

result = (
  cloud_costs
  .withColumn("price_change", F.col("amount") - F.lag("amount").over(w))
  .select("svc_name", "bill_date", "amount", "price_change")
)

result.show(200, False)
