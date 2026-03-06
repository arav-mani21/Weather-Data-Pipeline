import pendulum
from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

from src.ingestion import ingest_data
from src.validation import validate_data
from src.transformation import transform_data
from src.load import load_data

local_tz = pendulum.timezone("America/New_York")

default_args = {
    'owner': 'arav-mani21',
    'retries': 2,
    'retry_delay': timedelta(minutes=2),
    'start_date': pendulum.datetime(2026, 1, 1, tz="America/New_York")
}

with DAG(
    'openweather_data_pipeline',
    default_args=default_args,
    description='Data processing pipeline using OpenWeather data as source',
    schedule='@hourly',
    catchup=False
) as dag:
    ingest = PythonOperator(
        task_id = 'ingest_data',
        python_callable=ingest_data
    )

    validate = PythonOperator(
        task_id = 'validate_data',
        python_callable=validate_data
    )

    transform = PythonOperator(
        task_id = 'transform_data',
        python_callable=transform_data
    )

    load = PythonOperator(
        task_id = "load_data",
        python_callable=load_data
    )

    ingest >> validate >> transform >> load