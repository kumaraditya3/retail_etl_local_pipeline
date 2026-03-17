from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

PROJECT_ROOT = "/home/adityaksi301/my_airflow/dags/retail_etl_local"

default_args = {
    'owner': 'aditya',
    'depends_on_past': False,
    'start_date': datetime(2026, 3, 5),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'retail_sales_etl',
    default_args=default_args,
    description='Pipeline to process retail sales data to Postgres',
    schedule_interval='@daily',
    catchup=False,
    tags=['retail', 'pyspark']
) as dag:
    run_spark_job = BashOperator(
        task_id='process_sales_data',
        env={
            'PYTHONPATH': PROJECT_ROOT,
            'APP_ENV': 'dev'
        },
        bash_command=f"/home/adityaksi301/my_airflow/airflow-env/bin/python3 {PROJECT_ROOT}/spark_jobs/process_sales.py"
    )

    run_spark_job