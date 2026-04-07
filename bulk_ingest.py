import os
import oracledb
import array
from google import genai
from dotenv import load_dotenv

# 1. Load Environment Variables
load_dotenv()

# 2. Initialize Google Gemini Client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def get_embedding(text):
    """Converts log text into a 3072-dimension vector using Gemini"""
    result = client.models.embed_content(
        model="gemini-embedding-2-preview", 
        contents=text
    )
    return result.embeddings[0].values

def ingest_data():
    """Connects to Oracle and populates the Knowledge Base"""
    
    # Connection details from .env (DSN should be oracle-db:1521/FREEPDB1)
    conn = oracledb.connect(
        user=os.getenv("ORACLE_USER"),
        password=os.getenv("ORACLE_PWD"),
        dsn=os.getenv("ORACLE_DSN"),
        mode=oracledb.AUTH_MODE_SYSDBA
    )
    
    # --- THE DEVOPS KNOWLEDGE BASE ---
    devops_scenarios = [
        "Error: 403 Forbidden - AWS S3 bucket 'production-assets' policy denied access",
        "Timeout: 504 Gateway Timeout - Nginx could not reach the Python Gunicorn socket",
        "Database Error: ORA-00942: table or view 'USERS_TEMP' does not exist",
        "Kubernetes Alert: Pod 'api-gateway' is in CrashLoopBackOff due to OOMKilled",
        "Security Warning: 50+ failed login attempts detected from IP 103.4.12.5",
        "Terraform Error: ResourceGroupNotFound - Azure resource 'prod-db' was deleted",
        "Docker: Error response from daemon: conflict: image 'web-app:v1' is in use",
        "Jenkins: Build #402 failed - Unit tests for 'payment-module' did not pass",
        "Network Error: DNS resolution failed for 'api.nexusops.internal'",
        "Permission Error: User 'uzair' does not have sudo privileges on node-01",
        "Memory Alert: Java Heap Space is at 95% for service 'billing-engine'"
    ]

    try:
        with conn.cursor() as cursor:
            # Check if data already exists to avoid duplicates
            cursor.execute("SELECT count(*) FROM devops_logs")
            count = cursor.fetchone()[0]
            
            if count > 0:
                print(f"✅ Database already contains {count} logs. Skipping bulk ingestion.")
                return

            print(f"🚀 Starting ingestion of {len(devops_scenarios)} DevOps scenarios...")
            
            for log_text in devops_scenarios:
                # Generate the Vector DNA
                vector_data = get_embedding(log_text)
                formatted_vector = array.array("f", vector_data)
                
                # Insert into Oracle 23ai
                sql = "INSERT INTO devops_logs (content, log_vector) VALUES (:1, :2)"
                cursor.execute(sql, [log_text, formatted_vector])
                print(f"  ✔ Ingested: {log_text[:50]}...")
            
            conn.commit()
            print("\n✨ Ingestion Complete! NexusOps AI is now trained.")

    except Exception as e:
        print(f"❌ Ingestion Failed: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    ingest_data()
