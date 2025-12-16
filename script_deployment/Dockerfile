FROM python:3.11-slim

# Install system dependencies (WAJIB untuk sklearn + curl)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app
COPY app.py .
COPY model ./model

EXPOSE 5001

ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production

CMD ["python", "app.py"]