# spark_job.py - Basic PySpark Job

# Initialize Spark Session
# spark = SparkSession.builder.appName("BigDataPipeline").getOrCreate()

# Read data from HDFS or local file
# df = spark.read.csv("data/input.csv", header=True, inferSchema=True)

# Perform basic transformations
# filtered_df = df.filter(df.value > 100)
# aggregated_df = df.groupBy("category").sum("amount")

# Write results
# aggregated_df.write.mode("overwrite").csv("data/output")

# Stop Spark session
# spark.stop()

print("Spark job completed")