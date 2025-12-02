from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Silver Users").getOrCreate()

# Assuming we extract unique users from silver_ratings
silver_ratings = spark.table("silver_ratings")

silver_users = silver_ratings.select("userId").distinct()
silver_users.write.format("delta").mode("overwrite").saveAsTable("silver_users")
print("Silver users table created.")
