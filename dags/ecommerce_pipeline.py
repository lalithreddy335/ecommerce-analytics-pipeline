from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas
import pandas as pd
import os

default_args = {
    'owner': 'lalith',
    'retries': 1,
    'retry_delay': timedelta(minutes=5)
}

def upload_to_snowflake():
    conn = snowflake.connector.connect(
        user='LALITHREDDY08',
        password='Lalithreddy@08',
        account='majtqgn-cy84052',
        warehouse='DEV_WH',
        database='ECOMMERCE_DB',
        schema='RAW'
    )
    cursor = conn.cursor()
    cursor.execute("USE DATABASE ECOMMERCE_DB")
    cursor.execute("USE SCHEMA RAW")

    csv_files = [f for f in os.listdir('data/raw') if f.endswith('.csv')]
    for file in csv_files:
        table_name = file.replace('.csv', '').upper()
        print(f"Uploading {table_name}...")
        df = pd.read_csv(f'data/raw/{file}')
        df.columns = [c.upper() for c in df.columns]
        write_pandas(conn, df, table_name, auto_create_table=True, overwrite=True)
        print(f"✅ {table_name} done!")
    conn.close()

with DAG(
    'ecommerce_pipeline',
    default_args=default_args,
    description='E-commerce Analytics Pipeline',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False
) as dag:

    upload_task = PythonOperator(
        task_id='upload_to_snowflake',
        python_callable=upload_to_snowflake
    )

    dbt_run = BashOperator(
        task_id='dbt_run',
        bash_command='cd /c/Users/lalit/OneDrive/Desktop/ecommerce-pipeline/ecommerce_dbt && dbt run'
    )

    upload_task >> dbt_run