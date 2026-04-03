from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ETL Job") \
    .getOrCreate()

df = spark.read.csv("/scripts/data.csv", header=True, inferSchema=True)

# Simple transformation
df_filtered = df.filter(df.age > 25)

# Save output
df_filtered.write.mode("overwrite").parquet("/scripts/output")

print("Spark job completed")

spark.stop()