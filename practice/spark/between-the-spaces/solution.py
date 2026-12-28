from pyspark.sql import functions as F

result = (
  chat_msgs
  .select(
    "msg_id",
    (
      F.length("content")
      - F.length(F.regexp_replace("content", " ", ""))
      + 1
    ).alias("word_count"),
  )
  .orderBy("msg_id")
)

result
