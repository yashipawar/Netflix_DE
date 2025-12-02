from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from orchestration.orchestration_pipeline import run_pipeline

default_args = {
    'owner': 'yashashri',
    'depends_on_past': False,
    'retries': 3,
    'retry_delay': timedelta(minutes=5),
    'start_date': datetime(2025, 12, 2)
}

with DAG('netflix_pipeline', default_args=default_args, schedule_interval=None) as dag:
    run_pipeline_task = PythonOperator(
        task_id='run_pipeline',
        python_callable=run_pipeline
    )
