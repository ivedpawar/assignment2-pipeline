from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    'start_date': datetime(2024, 1, 1),
}

with DAG(
    dag_id='etl_pipeline',
    schedule_interval=None,
    default_args=default_args,
    catchup=False
) as dag:

    generate_data = BashOperator(
        task_id='generate_data',
        bash_command='python /scripts/generate_data.py'
    )

    run_spark = BashOperator(
    task_id='run_spark_job',
    bash_command='docker exec spark-master /opt/spark/bin/spark-submit /scripts/spark_job.py'
    )

    generate_data >> run_spark