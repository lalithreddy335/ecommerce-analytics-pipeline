# 🛒 E-Commerce Analytics Pipeline

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Snowflake](https://img.shields.io/badge/Snowflake-Data%20Warehouse-29B5E8)
![dbt](https://img.shields.io/badge/dbt-Transformation-FF694B)
![Airflow](https://img.shields.io/badge/Airflow-Orchestration-017CEE)
![PowerBI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811)

## 📌 Project Overview
End-to-end data pipeline for analyzing 100K+ orders from the Olist Brazilian E-commerce dataset. Built a modern data stack using Snowflake, dbt, and Airflow to enable real-time KPI tracking in Power BI.

## 🏗️ Architecture
Raw CSVs → Python Ingestion → Snowflake (RAW) → dbt (Staging + Marts) → Power BI Dashboard

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python | Data ingestion & pipeline scripting |
| Snowflake | Cloud data warehouse (RAW → STAGING → MARTS) |
| dbt | SQL transformations & data modeling |
| Apache Airflow | Pipeline orchestration & scheduling |
| Power BI | Business KPI dashboard |
| Git/GitHub | Version control |

## 📊 Business Problems Solved
- 💰 Which states & cities generate the most revenue?
- 🚚 Are orders being delivered on time?
- 💳 Which payment methods are most popular?
- 📈 What are the monthly order growth trends?
- 🏪 Which sellers are underperforming?

## 📁 Project Structure
ecommerce-analytics-pipeline/

│

├── 📂 dags/

│   └── ecommerce_pipeline.py

│

├── 📂 data/

│   └── raw/

│

├── 📂 ecommerce_dbt/

│   └── models/

│       ├── staging/

│       │   ├── stg_orders.sql

│       │   ├── stg_customers.sql

│       │   ├── stg_order_items.sql

│       │   ├── stg_payments.sql

│       │   └── sources.yml

│       └── marts/

│           └── fct_orders.sql

│

├── upload_to_snowflake.py

└── README.md

## 🔄 Pipeline Flow
1. Raw CSV files (9 tables, 100K+ orders)
2. Python → bulk loads into Snowflake RAW schema
3. dbt Staging → clean, rename, cast data types
4. dbt Marts → fct_orders (joins all sources)
5. Power BI → real-time KPI visualization
6. Airflow → schedules & automates steps daily

## 🚀 How to Run
1. Upload raw data:
```bash
python upload_to_snowflake.py
```
2. Run dbt:
```bash
cd ecommerce_dbt && dbt run
```
3. Trigger Airflow:
```bash
airflow dags trigger ecommerce_pipeline
```

## 📈 Key Metrics Tracked
- Total Revenue
- Total Orders
- Average Delivery Time
- Revenue by State
- Orders by Month
- Payment Method Distribution