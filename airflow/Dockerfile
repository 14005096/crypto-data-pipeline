FROM apache/airflow:2.8.1

USER root

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    git \
    && apt-get clean

USER airflow

# Install Python packages
RUN pip install --no-cache-dir \
    dbt-postgres \
    psycopg2-binary \
    requests \
    python-dotenv
    
ENV PYTHONPATH="/opt/airflow/project"