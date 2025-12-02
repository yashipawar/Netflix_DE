from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Gold Dim Users").getOrCreate()

silver_users = spark.table("silver_users")
silver_users.write.format("delta").mode("overwrite").saveAsTable("gold_dim_users")
print("Gold dim_users table created.")
