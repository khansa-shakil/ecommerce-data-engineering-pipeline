from pyspark.sql import SparkSession
from pathlib import Path

spark = SparkSession.builder \
    .appName("EcommerceDataPipeline") \
    .master("local[*]") \
    .getOrCreate()

file_path = list(Path("data/processed").glob("*.csv"))[0]

df = spark.read.csv(
    str(file_path),
    header=True,
    inferSchema=True)
print("Total Records:", df.count())

print("\nDataset Schema:")
df.printSchema()

print("\nFirst 10 Records:")
df.show(10, truncate=False)

from pyspark.sql.functions import (
    sum, countDistinct, date_format, round)

monthly_sales = df.groupBy(
    date_format("InvoiceDate", "yyyy-MM").alias("Month")).agg(
    round(sum("Revenue"), 2).alias("Total_Revenue"),
    countDistinct("Invoice").alias("Total_Invoices"))

print("\nMonthly Sales Analysis:")
monthly_sales.orderBy("Month").show()

country_sales = df.groupBy("Country").agg(
    round(sum("Revenue"), 2).alias("Total_Revenue"),
    countDistinct("Invoice").alias("Total_Invoices"))

print("\nTop 10 Countries by Revenue:")
country_sales.orderBy(
    country_sales["Total_Revenue"].desc()).show(10)

monthly_sales.write \
    .mode("overwrite") \
    .parquet("data/processed/monthly_sales")

print("Monthly sales saved successfully!")

country_sales.write \
    .mode("overwrite") \
    .parquet("data/processed/country_sales")

print("Country sales saved successfully!")
print("\nChecking saved files:")

print("Monthly Sales:", Path("data/processed/monthly_sales").exists())
print("Country Sales:", Path("data/processed/country_sales").exists())

spark.stop()
