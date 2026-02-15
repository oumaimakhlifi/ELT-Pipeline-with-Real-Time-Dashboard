import sys
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

sys.path.append('/opt/airflow/api-request')


def safe_main_callable():
    from insert_records import main
    return main()  

default_args = {
    'description': 'A DAG to orchestrate data',
    'start_date': datetime(2026, 2, 14),  
    'catchup': False
}

dag = DAG(
    dag_id='weather_api_dbt_orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=1)
)

with dag:

    task1 = PythonOperator(
        task_id='ingest_data_task',
        python_callable=safe_main_callable
    )

    task2 = DockerOperator(
    task_id='transform_data_task',
    image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
    command='run',
    working_dir='/usr/app/my_project',
    mounts=[
        Mount(source='/root/repos/weather-data-project/dbt/my_project/my_project', target='/usr/app/my_project', type='bind'),
        Mount(source='/root/repos/weather-data-project/dbt/my_project/profiles.yml', target='/usr/app/profiles.yml', type='bind')
    ],
    network_mode='my-network',
    docker_url='unix://var/run/docker.sock',
    auto_remove='success'
    )
    task1 >> task2
