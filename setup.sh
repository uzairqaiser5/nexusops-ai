#!/bin/bash

echo "⏳ NexusOps AI: Waiting for Oracle Database to fully initialize..."

# Loop until we can actually log in, not just see the port
# We try to run a simple 'SELECT 1' to verify the credentials work
until python3 -c "import os, oracledb; oracledb.connect(user=os.getenv('ORACLE_USER'), password=os.getenv('ORACLE_PWD'), dsn=os.getenv('ORACLE_DSN'), mode=oracledb.AUTH_MODE_SYSDBA)" &> /dev/null
do
  echo "🕒 Database is starting or credentials not ready yet... retrying in 10s"
  sleep 10
done

echo "✅ Database connection verified!"
echo "🚀 Running automatic data ingestion..."
python3 bulk_ingest.py

echo "📊 Starting NexusOps AI Dashboard..."
streamlit run app.py --server.port=8501 --server.address=0.0.0.0
