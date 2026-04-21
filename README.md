🚀 Crypto Data Pipeline — End-to-End Data Engineering Project

📌 Overview

This project demonstrates a production-style batch data pipeline that ingests, processes, and transforms cryptocurrency market data.

It simulates a real-world data engineering workflow by integrating ingestion, storage, transformation, and orchestration into a fully automated system.

🧱 Architecture

Crypto API → Python ETL → PostgreSQL → dbt → Airflow → Docker

![Architecture](image.png)

⚙️ Tech Stack
🐍 Python — Data extraction & loading (ETL)
🗄️ PostgreSQL — Data storage layer
🔄 dbt — Transformation & data modeling
⏱️ Apache Airflow — Workflow orchestration
🐳 Docker — Containerized execution
🌐 REST API — Crypto data source

🔄 Pipeline Workflow
1. Data Extraction
Fetches real-time crypto prices from API
Parses JSON response
2. Data Loading
Inserts data into PostgreSQL (crypto_prices)
Ensures persistence using transactions
3. Data Transformation
dbt models:
stg_crypto_prices (staging)
fct_crypto_prices (analytics layer)
Converts raw data into structured, queryable format
4. Orchestration
Airflow DAG automates the workflow:
Task 1 → Python ETL
Task 2 → dbt run
Handles scheduling, dependencies, and execution

🧪 Sample Data Flow
API Response → Python → INSERT INTO PostgreSQL → dbt models → Analytics-ready tables

📊 Database Models
Layer	Table	Description
Raw	crypto_prices	Raw API ingestion
Staging	stg_crypto_prices	Cleaned & structured data
Final	fct_crypto_prices	Analytics-ready dataset

⚠️ Challenges & Solutions
🔴 Docker Networking Issue
Problem: localhost not accessible inside container
Fix: Used host.docker.internal
🔴 Python Import Error
Problem: ModuleNotFoundError: src
Fix: Set correct working directory (cwd)
🔴 dbt Configuration Issue
Problem: profiles.yml not found
Fix: Mounted .dbt folder into container
🔴 Silent Pipeline Failure
Problem: DAG success but no data
Fix: Added logging + validated DB connection

🧠 Key Learnings
Building end-to-end ETL pipelines
Understanding Docker networking in distributed systems
Using Airflow for orchestration
Data modeling with dbt
Debugging real-world pipeline issues
Thinking in systems, not just scripts

▶️ How to Run the Project
1. Clone Repository
git clone [<your-repo-url>](https://github.com/14005096/crypto-data-pipeline.git)
cd crypto-data-pipeline

2. Start Services
docker compose up --build

3. Access Airflow UI
http://localhost:8080
Username: airflow
Password: airflow

4. Run Pipeline
Enable DAG: crypto_pipeline
Click Trigger DAG

📈 Future Improvements
Data quality checks (dbt tests)
Monitoring & alerting
Dashboard integration (e.g., BI tools)
Move PostgreSQL into Docker network

🎯 Why This Project Matters

This project demonstrates the ability to:

Design scalable data pipelines
Work with modern data engineering tools
Handle real-world debugging scenarios
Build production-like systems end-to-end

👨‍💻 Author

Raghavender Reddy Lankapothu
Aspiring Data Engineer