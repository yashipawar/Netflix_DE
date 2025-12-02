from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Gold Dim Movies").getOrCreate()

silver_movies = spark.table("silver_movies")
silver_movies.write.format("delta").mode("overwrite").saveAsTable("gold_dim_movies")
print("Gold dim_movies table created.")
