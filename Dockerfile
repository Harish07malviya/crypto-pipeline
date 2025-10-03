# Use the latest slim-bookworm variant for fewer CVEs
FROM python:3.11-slim-bookworm AS base

# Ensure system packages are up to date
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends cron \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy dependencies first for better caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY scripts/ ./scripts/
COPY cronjob /etc/cron.d/crypto-cron

# Fix cronjob permissions and ensure newline at EOF
RUN chmod 0644 /etc/cron.d/crypto-cron \
    && echo "" >> /etc/cron.d/crypto-cron \
    && crontab /etc/cron.d/crypto-cron

# Create data + log dirs with safe permissions
RUN mkdir -p /app/data \
    && chmod -R 777 /app/data \
    && touch /var/log/cron.log /var/log/crypto-error.log \
    && chmod 666 /var/log/cron.log /var/log/crypto-error.log

# Run cron in the foreground (best practice with JSON CMD form)
CMD ["cron", "-f"]
