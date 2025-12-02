from pyspark.sql import SparkSession
from delta.tables import DeltaTable

spark = SparkSession.builder.appName("Gold Fact Ratings").getOrCreate()

silver_ratings = spark.table("silver_ratings")

# Full load or incremental
GOLD_FACT_RATINGS = "gold_fact_ratings"

if DeltaTable.isDeltaTable(spark, GOLD_FACT_RATINGS):
    delta_target = DeltaTable.forName(spark, GOLD_FACT_RATINGS)
    delta_target.alias("tgt").merge(
        silver_ratings.alias("src"),
        "tgt.userId = src.userId AND tgt.movieId = src.movieId AND tgt.rating_timestamp = src.rating_timestamp"
    ).whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()
    print("Incremental MERGE complete.")
else:
    silver_ratings.write.format("delta").mode("overwrite").saveAsTable(GOLD_FACT_RATINGS)
    print("Full load of gold_fact_ratings complete.")
