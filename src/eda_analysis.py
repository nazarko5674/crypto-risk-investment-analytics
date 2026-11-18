import pandas as pd
from pathlib import Path

# 1. Завантаження даних
BASE_DIR = Path(__file__).resolve().parent.parent

file_path = BASE_DIR / "data" / "raw" / "btcusdt_1d.csv"

df = pd.read_csv(file_path)

df["open_time"] = pd.to_datetime(df["open_time"], utc=True)

# 2. Основні статистичні показники
print("=" * 60)
print("BITCOIN - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

print("\n1. BASIC STATISTICS")

print(f"Average price: {df['close'].mean():,.2f} USDT")
print(f"Maximum price: {df['high'].max():,.2f} USDT")
print(f"Minimum price: {df['low'].min():,.2f} USDT")

# 3. Найбільше зростання та падіння за день
df["daily_change_pct"] = df["close"].pct_change() * 100

best_day = df.loc[df["daily_change_pct"].idxmax()]
worst_day = df.loc[df["daily_change_pct"].idxmin()]

print("\n2. BEST AND WORST DAYS")

print(
    f"Best day: {best_day['open_time']} "
    f"({best_day['daily_change_pct']:.2f}%)"
)

print(
    f"Worst day: {worst_day['open_time']} "
    f"({worst_day['daily_change_pct']:.2f}%)"
)

# 4. Середня денна дохідність
average_return = df["daily_change_pct"].mean()

print("\n3. AVERAGE DAILY RETURN")
print(f"Average daily return: {average_return:.4f}%")

# 5. Волатильність
volatility = df["daily_change_pct"].std()

print("\n4. VOLATILITY")
print(f"Daily volatility: {volatility:.4f}%")

annual_volatility = volatility * (365 ** 0.5)

print(f"Annualized volatility: {annual_volatility:.2f}%")

# 6. Загальна зміна ціни
first_price = df["close"].iloc[0]
last_price = df["close"].iloc[-1]

total_return = ((last_price / first_price) - 1) * 100

print("\n5. TOTAL PRICE CHANGE")
print(f"Total price change: {total_return:.2f}%")

print("\nEDA ANALYSIS COMPLETED!")

# ==========================================
# 6. DATA VISUALIZATION
# ==========================================

import matplotlib.pyplot as plt

# Створюємо папку для графіків
reports_path = BASE_DIR / "reports"
reports_path.mkdir(exist_ok=True)

# Сортуємо дані за датою
df = df.sort_values("open_time")

# 1. Bitcoin Price Trend
plt.figure(figsize=(14, 6))

plt.plot(
    df["open_time"],
    df["close"],
    label="BTC Closing Price"
)

plt.title("Bitcoin Price Trend - Last 365 Days")
plt.xlabel("Date")
plt.ylabel("Price (USDT)")
plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(reports_path / "btc_price_trend.png", dpi=150)
plt.show()


# 2. Bitcoin Trading Volume
plt.figure(figsize=(14, 6))

plt.bar(
    df["open_time"],
    df["volume"],
    label="Trading Volume"
)

plt.title("Bitcoin Trading Volume - Last 365 Days")
plt.xlabel("Date")
plt.ylabel("Volume (BTC)")
plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(reports_path / "btc_trading_volume.png", dpi=150)
plt.show()


# 3. Daily Returns
plt.figure(figsize=(14, 6))

plt.plot(
    df["open_time"],
    df["daily_change_pct"],
    label="Daily Return"
)

plt.axhline(y=0, linestyle="--")

plt.title("Bitcoin Daily Returns - Last 365 Days")
plt.xlabel("Date")
plt.ylabel("Daily Return (%)")
plt.legend()
plt.grid(True)

plt.tight_layout()

plt.savefig(reports_path / "btc_daily_returns.png", dpi=150)
plt.show()

print("\nAll charts saved successfully!")