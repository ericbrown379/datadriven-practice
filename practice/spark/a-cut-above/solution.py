from pyspark.sql import functions as F, Window

w = Window.partitionBy("category")

result = (
  products
  .withColumn("avg_price", F.avg("price").over(w))
  .filter(F.col("price") > F.col("avg_price"))
  .select("product_name", "category", "price", "avg_price")
)

result.show(200, False)
