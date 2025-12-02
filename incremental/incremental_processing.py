from pyspark.sql import SparkSession
from delta.tables import DeltaTable

spark = SparkSession.builder.appName("Incremental Processing").getOrCreate()

incremental_df = spark.table("bronze_ratings")  # Example: new data

GOLD_FACT_RATINGS = "gold_fact_ratings"

delta_target = DeltaTable.forName(spark, GOLD_FACT_RATINGS)

delta_target.alias("tgt").merge(
    incremental_df.alias("src"),
    "tgt.userId = src.userId AND tgt.movieId = src.movieId AND tgt.rating_timestamp = src.rating_timestamp"
).whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()

print("Incremental processing done.")
