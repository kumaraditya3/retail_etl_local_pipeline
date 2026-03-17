import os
from dotenv import load_dotenv
from pyspark.sql import SparkSession
import logging.config

def get_spark_session():
    env = os.getenv("APP_ENV", "dev")
    load_dotenv(f"/home/adityaksi301/my_airflow/dags/retail_etl_local/configs/.env.{env}")

    logging.config.fileConfig("/home/adityaksi301/my_airflow/dags/retail_etl_local/configs/logging.conf")
    logger = logging.getLogger('app')
    logger.info(f"Starting Spark Session in {env} mode")

    driver_path = os.getenv("DATABASE_DRIVER")

    return SparkSession.builder \
        .appName("retail_etl_local") \
        .master(os.getenv("SPARK_MASTER")) \
        .config("spark.jars", driver_path) \
        .getOrCreate()


def get_db_properties():
    return {
        "url": os.getenv("DATABASE_URL"),
        "user": os.getenv("DATABASE_USER"),
        "password": os.getenv("DATABASE_PASSWORD"),
        "driver": "org.postgresql.Driver"
    }