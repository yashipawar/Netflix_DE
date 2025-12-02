from pyspark.sql import SparkSession
from pyspark.sql.functions import lit
import datetime, uuid

spark = SparkSession.builder.appName("Bronze Movies").getOrCreate()

movies_path = "/Workspace/Users/yashashri11.work@gmail.com/DEAssignment/movies.csv"

df = spark.read.option("header", True).option("inferSchema", True).csv(movies_path)

# Add audit columns
ingestion_time = datetime.datetime.now(datetime.timezone.utc).isoformat()
job_run_id = str(uuid.uuid4())

df = df.withColumn("ingestion_timestamp", lit(ingestion_time)) \
       .withColumn("source_file_path", lit(movies_path)) \
       .withColumn("job_run_id", lit(job_run_id))

df.write.format("delta").mode("overwrite").saveAsTable("bronze_movies")
print("Bronze movies table created.")
