import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

print(">>> Reading from sample_data.csv")
datasource = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    connection_options={"paths": ["s3://akshithabucketchimbili/sample_data.csv"]},
    format="csv",
    format_options={"withHeader": True}
)

print(">>> Dropping nulls using DropNullFields")
cleaned = DropNullFields.apply(frame=datasource)

print(">>> Writing cleaned data to cleaned_data/")
glueContext.write_dynamic_frame.from_options(
    frame=cleaned,
    connection_type="s3",
    connection_options={"path": "s3://akshithabucketchimbili/cleaned_data/"},
    format="csv"
)

print(">>> Job completed")
job.commit()
