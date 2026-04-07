🛡️ NexusOps AI: Intelligent DevOps Troubleshooting
NexusOps AI is an AIOps platform that transforms raw infrastructure logs into searchable, semantic intelligence. Built on Oracle 23ai and Google Gemini, it allows engineers to find root causes using natural language.

🌟 Why it’s different:
Traditional log tools rely on exact keyword matching. NexusOps AI uses Vector Embeddings to understand technical context.

Traditional Search: "stuck" ≠ "CrashLoopBackOff"

NexusOps AI: Understands that "the pod is stuck in a loop" and "CrashLoopBackOff" are semantically identical.


🚀 1. Prerequisites (Docker Installation)
Run these commands on your Amazon Linux 2023 (EC2) to prepare the environment:

# Update and Install Docker
sudo dnf update -y
sudo dnf install -y docker
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker ec2-user

# Install Docker Compose (Modern V2)
mkdir -p ~/.docker/cli-plugins/
curl -SL https://github.com/docker/compose/releases/latest/download/docker-compose-linux-x86_64 -o ~/.docker/cli-plugins/docker-compose
chmod +x ~/.docker/cli-plugins/docker-compose

# Verify Versions
docker buildx version
docker compose version


(Note: Log out and back into your Linux Machine for the usermod changes to take effect.)




🔑 2. Get Your Google AI API Key
Go to the Google AI Studio.

Click on "Get API key".

Create a new API key in a new project.

Save this key—you will need it for the .env file below.





🛠️ 3. Setup & Installation
Step 1: Configure Environment Variables
Create a .env file in the project root:


# Oracle Database Credentials
ORACLE_USER=system
ORACLE_PWD=Uzair_DevOps_2026
ORACLE_DSN=oracle-db:1521/FREEPDB1

# Google AI Intelligence
GOOGLE_API_KEY=YOUR_GOOGLE_AI_STUDIO_KEY_HERE



Step 2: Launch Infrastructure


docker compose up --build -d


Note: Oracle Database takes ~5-7 minutes to initialize for the first time.




⚡ 4. Final Step: Data Ingestion


Once the containers are running, you must "train" the AI by pushing the DevOps knowledge base into the Oracle Vector Store:


docker exec -it nexusops-app python3 bulk_ingest.py


📊 5. How to Use
Access the Dashboard at: http://YOUR_EC2_PUBLIC_IP:8501

Enter a query like: "I can't access my S3 files"

The AI will calculate the Cosine Distance and find the most relevant historical log.





📁 Project Structure
app.py: Streamlit UI and Vector Search logic.

bulk_ingest.py: Semantic data pipeline using Gemini Embeddings.

init-db/: SQL scripts to initialize the Oracle Vector Schema.

setup.sh: Automation script for container synchronization.




