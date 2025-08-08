import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import window, avg, col, to_timestamp

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

print(">>> Reading cleaned data from S3")
df = spark.read.csv("s3://akshithabucketchimbili/cleaned_data/", header=True)

print(">>> Converting timestamp column to proper type")
df = df.withColumn("timestamp", to_timestamp(col("timestamp")))

print(">>> Applying 5-minute windowed aggregation")
agg_df = df.groupBy(window(col("timestamp"), "5 minutes")).agg(
    avg("temperature").alias("avg_temperature"),
    avg("humidity").alias("avg_humidity")
).select(
    col("window.start").alias("window_start"),
    col("window.end").alias("window_end"),
    col("avg_temperature"),
    col("avg_humidity")
)

print(">>> Showing sample aggregated data")
agg_df.show(5, truncate=False)

print(">>> Writing aggregated data to S3")
agg_df.write.mode("overwrite").csv("s3://akshithabucketchimbili/aggregated_data/", header=True)

print(">>> Job completed successfully")
job.commit()

