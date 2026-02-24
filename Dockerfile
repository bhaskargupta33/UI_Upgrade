# ===============================
# Base Image
# ===============================
FROM python:3.11-slim

# ===============================
# Environment Variables
# ===============================
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

ENV STREAMLIT_SERVER_HEADLESS=true
ENV STREAMLIT_SERVER_PORT=8501
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0
ENV STREAMLIT_SERVER_ENABLE_CORS=false

# ===============================
# Set Working Directory
# ===============================
WORKDIR /app

# ===============================
# System Dependencies
# ===============================
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    libssl-dev \
    libffi-dev \
    python3-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# ===============================
# Install Python Dependencies
# ===============================
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
        streamlit==1.31.0 \
        pandas==2.1.4 \
        numpy==1.26.4 \
        boto3==1.34.34 \
        pymysql==1.1.0 \
        sqlalchemy==2.0.25 \
        openpyxl==3.1.2 \
        yagmail==0.15.293 \
        bcrypt==4.1.2 \
        plotly==5.18.0

# ===============================
# Copy Application Files
# ===============================
COPY . /app

# ===============================
# Expose Port
# ===============================
EXPOSE 8501

# ===============================
# Run Streamlit App
# ===============================
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
