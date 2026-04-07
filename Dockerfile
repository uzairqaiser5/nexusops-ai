FROM python:3.9-slim

WORKDIR /app

# 1. Install Oracle client and networking tools
# netcat-openbsd is needed for the 'nc' command in setup.sh
RUN apt-get update && apt-get install -y \
    libaio1t64 \
    procps \
    netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# 2. Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3. Copy all project files into the container
COPY . .

# 4. Make the automation script executable
RUN chmod +x setup.sh

# 5. Expose the Streamlit port
EXPOSE 8501

# 6. Change CMD to run our custom setup script
# This script will handle waiting for the DB, Ingestion, and then Streamlit
CMD ["./setup.sh"]
