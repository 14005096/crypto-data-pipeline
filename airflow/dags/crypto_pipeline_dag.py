from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import subprocess


def run_pipeline():
    subprocess.run(
        ["python", "/opt/airflow/project/src/load/load_to_postgres.py"],
        #cwd="/opt/airflow/project",  
        check=True
    )


def run_dbt():
    subprocess.run(
        ["dbt", "run"],
        cwd="/opt/airflow/project/crypto_dbt",
        #["python", "crypto_dbt"],
        #cwd="/opt/airflow/project", 
        check=True
    )


with DAG(
    dag_id="crypto_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
) as dag:

    task1 = PythonOperator(
        task_id="extract_load",
        python_callable=run_pipeline,
    )

    task2 = PythonOperator(
        task_id="dbt_transform",
        python_callable=run_dbt,
    )

    task1 >> task2