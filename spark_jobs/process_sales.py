from src.utils import get_spark_session, get_db_properties
from src.schema import SALES_SCHEMA
import os

def run_pipeline():
    # Initialize session and properties
    spark = get_spark_session()
    db_properties = get_db_properties() # Using 'db_properties' consistently

    # 1. Extract
    raw_df = spark.read.format("csv") \
        .option("header", "true") \
        .schema(SALES_SCHEMA) \
        .load(os.getenv("INPUT_PATH"))

    # 2. Transform
    transformed_df = raw_df.groupBy("customer_id") \
        .sum("amount") \
        .withColumnRenamed("sum(amount)", "total_spent")

    # 3. Load
    transformed_df.write \
        .format("jdbc") \
        .option("url", db_properties['url']) \
        .option("dbtable", "public.customer_metrics") \
        .option("user", db_properties['user']) \
        .option("password", db_properties['password']) \
        .option("driver", "org.postgresql.Driver") \
        .mode("overwrite") \
        .save()

    print("ETL Job Completed Successfully!")

if __name__ == "__main__":
    run_pipeline()