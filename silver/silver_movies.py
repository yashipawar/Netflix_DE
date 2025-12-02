from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName("Silver Movies").getOrCreate()

bronze_movies = spark.table("bronze_movies")

# Normalize columns
silver_movies = bronze_movies.withColumnRenamed("id","movieId") \
                             .withColumnRenamed("title","title_clean")

silver_movies.write.format("delta").mode("overwrite").saveAsTable("silver_movies")
print("Silver movies table created.")
