from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("ETL Flights") \
    .master("local[*]") \
    .getOrCreate()

# Читаем CSV из raw слоя
df = spark.read.csv("hdfs://namenode:9000/data/raw/flights.csv", header=True, inferSchema=True)

