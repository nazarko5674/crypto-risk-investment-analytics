import pandas as pd
from pathlib import Path

# 1. Визначаємо шлях до файлу
BASE_DIR = Path(__file__).resolve().parent.parent

input_path = BASE_DIR / "data" / "raw" / "btcusdt_1d.csv"

# 2. Завантажуємо дані
df = pd.read_csv(input_path)

# 3. Перетворюємо дату
df["open_time"] = pd.to_datetime(df["open_time"], utc=True)

# 4. Основна інформація
print("=" * 50)
print("DATA QUALITY REPORT")
print("=" * 50)

print(f"\nTotal rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")

# 5. Перевірка пропущених значень
print("\n1. MISSING VALUES")
print(df.isnull().sum())

# 6. Перевірка дублікатів
duplicates = df.duplicated().sum()

print("\n2. DUPLICATES")
print(f"Duplicate rows: {duplicates}")

# 7. Перевірка пропущених дат
df = df.sort_values("open_time")

date_range = pd.date_range(
    start=df["open_time"].min(),
    end=df["open_time"].max(),
    freq="D"
)

missing_dates = date_range.difference(df["open_time"])

print("\n3. MISSING DATES")
print(f"Missing dates: {len(missing_dates)}")

if len(missing_dates) > 0:
    print(missing_dates)

# 8. Перевірка логіки OHLC
invalid_ohlc = df[
    (df["high"] < df["low"]) |
    (df["high"] < df["open"]) |
    (df["high"] < df["close"]) |
    (df["low"] > df["open"]) |
    (df["low"] > df["close"])
]

print("\n4. OHLC VALIDATION")
print(f"Invalid OHLC rows: {len(invalid_ohlc)}")

# 9. Перевірка від'ємних значень
numeric_columns = [
    "open",
    "high",
    "low",
    "close",
    "volume",
    "quote_asset_volume",
    "number_of_trades"
]

negative_values = (df[numeric_columns] < 0).sum()

print("\n5. NEGATIVE VALUES")
print(negative_values)

# 10. Перевірка типів даних
print("\n6. DATA TYPES")
print(df.dtypes)

# 11. Загальна статистика
print("\n7. DESCRIPTIVE STATISTICS")
print(df[numeric_columns].describe())

print("\nDATA QUALITY CHECK COMPLETED!")