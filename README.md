# 🚀 Crypto Data Pipeline (Docker + Cron)

This project is a **mini data engineering pipeline** designed to automatically collect live cryptocurrency data from the [CoinGecko API](https://www.coingecko.com/).  
It runs inside a **Docker container** and uses **cron jobs** to schedule data collection at fixed intervals.  

The pipeline saves the data in both **CSV** (tabular format for analytics) and **JSON** (raw format for flexibility).

---
## 📂 Project Structure
crypto-pipeline/
│
├── Dockerfile # Docker image setup instructions
├── requirements.txt # Python dependencies
├── cronjob # Cron job schedule definition
├── scripts/
│ └── fetch_crypto.py # Python script that fetches and stores crypto data
├── data/ # Folder where data will be saved
└── README.md # Documentation

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
git clone https://github.com/Harish07malviya/crypto-pipeline.git
cd crypto-pipeline

### 2️⃣ Build the Docker image
docker build -t crypto-cron .
This creates an image called crypto-cron with Python, cron, and your script inside.

### 3️⃣ Run the Docker container
docker run -d \
  --name crypto-cron-container \
  -v ${PWD}/data:/app/data \
  crypto-cron


-d → runs container in background
--name → gives the container a friendly name
-v → mounts local data/ folder to /app/data so files are saved outside the container

## ⏱ Cron Job
The cron job is defined in the cronjob file:
* * * * * /usr/local/bin/python /app/scripts/fetch_crypto.py >> /var/log/cron.log 2>> /var/log/crypto-error.log

This means:
* * * * * → runs every minute

Standard output (stdout) is written to /var/log/cron.log
Errors (stderr) are written to /var/log/crypto-error.log

## 🔍 Monitoring the Pipeline
Check cron activity:
docker exec -it crypto-cron-container tail -f /var/log/cron.log

Check errors (if any):
docker exec -it crypto-cron-container tail -f /var/log/crypto-error.log

## 📊 Output Data
Inside the data/ folder you will find:
crypto_prices.csv → clean tabular data
crypto_prices.json → raw API responses with timestamps

# Example CSV schema:
timestamp,id,symbol,current_price,market_cap,total_volume,
price_change_percentage_1h_in_currency,
price_change_percentage_24h_in_currency,
price_change_percentage_7d_in_currency

## 🛑 Stopping the Pipeline
Stop the container:
docker stop crypto-cron-container

Remove the container:
docker rm crypto-cron-container

If you also want to remove the image:
docker rmi crypto-cron

## 📌 Quick Commands Recap
# Build image
docker build -t crypto-cron .
# Run container
docker run -d --name crypto-cron-container -v ${PWD}/data:/app/data crypto-cron
# Check logs
docker exec -it crypto-cron-container tail -f /var/log/cron.log
docker exec -it crypto-cron-container tail -f /var/log/crypto-error.log
# Stop + remove container
docker stop crypto-cron-container
docker rm crypto-cron-container
