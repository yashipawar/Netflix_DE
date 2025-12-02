# Netflix Medallion Architecture DE Assignment

## Overview
End-to-end ETL pipeline using Medallion Architecture (Bronze → Silver → Gold) with:
- Incremental loads (Delta MERGE)
- Data Quality checks
- Orchestration DAG simulation

## Folder Structure
- bronze/: Bronze ingestion scripts
- silver/: Silver transformation scripts
- gold/: Gold metrics and tables
- incremental/: Incremental processing
- dq/: Data quality rules and checks
- orchestration/: Pipeline orchestration code
- config/: Configuration files
- dags/: Airflow DAGs
- architecture.png: Architecture diagram

## How to Run
1. Import notebooks or .py files into Databricks CE.  
2. Run Bronze → Silver → Gold → Incremental → DQ → Orchestration in order.  
3. Verify DQ metrics table and outputs.

