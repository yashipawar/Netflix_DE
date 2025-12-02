from pyspark.sql import SparkSession
from pyspark.sql.functions import col, to_timestamp

spark = SparkSession.builder.appName("Silver Ratings").getOrCreate()

bronze_ratings = spark.table("bronze_ratings")

# Convert timestamp column, deduplicate
silver_ratings = bronze_ratings \
    .withColumn("rating_timestamp", to_timestamp(col("timestamp"))) \
    .dropDuplicates(["userId","movieId","rating_timestamp"])

silver_ratings.write.format("delta").mode("overwrite").saveAsTable("silver_ratings")
print("Silver ratings table created.")
