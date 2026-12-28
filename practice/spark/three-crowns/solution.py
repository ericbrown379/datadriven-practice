from pyspark.sql import functions as F, Window

# Latest year in the transaction history
max_year = transactions.agg(F.year(F.max("transaction_date"))).first()[0]
# print(max_year)

# Filter to 3 calendar years, then shrink 100M rows before the join
product_counts = (
  transactions
  .filter(F.year("transaction_date") >= max_year - 2)
  .groupBy(F.year("transaction_date").alias("sales_year"), "product_id")
  .agg(F.count("*").alias("cnt"))
)

# product_counts.show(5, False)


# # Roll up to category
category_counts = (
  product_counts
  .join(F.broadcast(products.select("product_id", "category")), "product_id")
  .groupBy("sales_year", "category")
  .agg(F.sum("cnt").alias("transaction_count"))
)

# category_counts.show(5, False)



# # Keep the top category per year, including ties

w = Window.partitionBy("sales_year").orderBy(F.desc("transaction_count"))

result = (
  category_counts
  .withColumn("rnk", F.rank().over(w))
  .filter(F.col("rnk") == 1)
  .select("sales_year", "category", "transaction_count")
  .orderBy("sales_year", "category")
  )
