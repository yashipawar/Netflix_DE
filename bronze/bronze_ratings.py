from pyspark.sql import SparkSession
from pyspark.sql.functions import lit
import datetime, uuid

spark = SparkSession.builder.appName("Bronze Ratings").getOrCreate()

ratings_path = "/Workspace/Users/yashashri11.work@gmail.com/DEAssignment/ratings.csv"

df = spark.read.option("header", True).option("inferSchema", True).csv(ratings_path)

# Add audit columns
ingestion_time = datetime.datetime.now(datetime.timezone.utc).isoformat()
job_run_id = str(uuid.uuid4())

df = df.withColumn("ingestion_timestamp", lit(ingestion_time)) \
       .withColumn("source_file_path", lit(ratings_path)) \
       .withColumn("job_run_id", lit(job_run_id))

# Save as Delta table
df.write.format("delta").mode("overwrite").saveAsTable("bronze_ratings")
print("Bronze ratings table created.")
