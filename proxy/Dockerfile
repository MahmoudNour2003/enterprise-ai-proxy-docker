FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY proxy/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy proxy package
COPY proxy /app/proxy

# Set PYTHONPATH to include /app
ENV PYTHONPATH=/app

# Expose server port
EXPOSE 8000

# Healthcheck
HEALTHCHECK --interval=10s --timeout=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

# Run uvicorn server
CMD ["uvicorn", "proxy.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
