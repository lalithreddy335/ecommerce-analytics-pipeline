import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas
import pandas as pd
import os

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
print("🎉 All done!")