import requests
import pandas as pd

from datetime import datetime, timedelta, timezone
from pathlib import Path


# ==========================================
# 1. PROJECT SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

BASE_URL = "https://api.binance.com/api/v3/klines"

SYMBOLS = [
    "BTCUSDT",
    "ETHUSDT",
    "SOLUSDT",
    "BNBUSDT"
]

INTERVAL = "1d"
LIMIT = 365


# ==========================================
# 2. DATE SETTINGS
# ==========================================

end_time = datetime.now(timezone.utc)

start_time = end_time - timedelta(days=365)

start_timestamp = int(start_time.timestamp() * 1000)


# ==========================================
# 3. DATA COLLECTION FUNCTION
# ==========================================

def download_crypto_data(symbol):

    print(f"\nDownloading {symbol}...")

    params = {
        "symbol": symbol,
        "interval": INTERVAL,
        "startTime": start_timestamp,
        "limit": LIMIT
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if not data:
        raise ValueError(f"No data returned for {symbol}")

    columns = [
        "open_time",
        "open",
        "high",
        "low",
        "close",
        "volume",
        "close_time",
        "quote_asset_volume",
        "number_of_trades",
        "taker_buy_base_volume",
        "taker_buy_quote_volume",
        "ignore"
    ]

    df = pd.DataFrame(data, columns=columns)

    # Convert date
    df["open_time"] = pd.to_datetime(
        df["open_time"],
        unit="ms",
        utc=True
    )

    # Convert numeric columns
    numeric_columns = [
        "open",
        "high",
        "low",
        "close",
        "volume",
        "quote_asset_volume",
        "number_of_trades"
    ]

    df[numeric_columns] = df[numeric_columns].apply(
        pd.to_numeric,
        errors="coerce"
    )

    # Select required columns
    df = df[
        [
            "open_time",
            "open",
            "high",
            "low",
            "close",
            "volume",
            "quote_asset_volume",
            "number_of_trades"
        ]
    ]

    # Remove duplicate timestamps
    df = df.drop_duplicates(subset=["open_time"])

    # Sort by date
    df = df.sort_values("open_time")

    # Save CSV
    output_path = OUTPUT_DIR / f"{symbol.lower()}_1d.csv"

    df.to_csv(output_path, index=False)

    print(f"Successfully downloaded: {symbol}")
    print(f"Records: {len(df)}")
    print(f"Saved to: {output_path}")


# ==========================================
# 4. DOWNLOAD ALL CRYPTOCURRENCIES
# ==========================================

for symbol in SYMBOLS:

    try:
        download_crypto_data(symbol)

    except requests.RequestException as error:
        print(f"API error for {symbol}: {error}")

    except (ValueError, KeyError) as error:
        print(f"Data error for {symbol}: {error}")


print("\nALL DOWNLOADS COMPLETED!")