import os, requests, csv, json
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(__file__), "../data")
os.makedirs(DATA_DIR, exist_ok=True)

def fetch_and_store():
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": "bitcoin,ethereum,cardano,solana",
        "order": "market_cap_desc",
        "per_page": 100,
        "page": 1,
        "sparkline": False,
        "price_change_percentage": "1h,24h,7d"
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    payload = resp.json()
    ts = datetime.utcnow().isoformat()

    # JSON log
    with open(os.path.join(DATA_DIR, "crypto_prices.json"), "a") as jf:
        jf.write(json.dumps({"timestamp": ts, "data": payload}) + "\n")

    # CSV log
    csv_path = os.path.join(DATA_DIR, "crypto_prices.csv")
    write_header = not os.path.exists(csv_path)
    with open(csv_path, "a", newline="") as cf:
        fieldnames = [
            "timestamp", "id", "symbol", "current_price", "market_cap",
            "total_volume", "price_change_percentage_1h_in_currency",
            "price_change_percentage_24h_in_currency",
            "price_change_percentage_7d_in_currency"
        ]
        writer = csv.DictWriter(cf, fieldnames=fieldnames)
        if write_header:
            writer.writeheader()
        for coin in payload:
            writer.writerow({
                "timestamp": ts,
                "id": coin.get("id"),
                "symbol": coin.get("symbol"),
                "current_price": coin.get("current_price"),
                "market_cap": coin.get("market_cap"),
                "total_volume": coin.get("total_volume"),
                "price_change_percentage_1h_in_currency": coin.get("price_change_percentage_1h_in_currency"),
                "price_change_percentage_24h_in_currency": coin.get("price_change_percentage_24h_in_currency"),
                "price_change_percentage_7d_in_currency": coin.get("price_change_percentage_7d_in_currency")
            })

if __name__ == "__main__":
    fetch_and_store()
