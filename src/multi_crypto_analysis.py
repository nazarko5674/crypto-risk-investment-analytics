import pandas as pd
from pathlib import Path

# ==========================================
# 1. PROJECT SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

CRYPTOCURRENCIES = [
    "BTCUSDT",
    "ETHUSDT",
    "SOLUSDT",
    "BNBUSDT"
]

results = []


# ==========================================
# 2. ANALYSIS FUNCTION
# ==========================================

def analyze_crypto(symbol):

    file_path = DATA_DIR / f"{symbol.lower()}_1d.csv"

    df = pd.read_csv(file_path)

    df["open_time"] = pd.to_datetime(
        df["open_time"],
        utc=True
    )

    df = df.sort_values("open_time").reset_index(drop=True)

    # Daily returns
    df["daily_return"] = df["close"].pct_change()

    # Cumulative returns
    df["cumulative_return"] = (
        df["close"] / df["close"].iloc[0]
    )

    # Running maximum
    df["running_max"] = df["cumulative_return"].cummax()

    # Drawdown
    df["drawdown"] = (
        df["cumulative_return"] / df["running_max"]
    ) - 1

    # Main metrics
    total_return = (
        df["close"].iloc[-1] / df["close"].iloc[0] - 1
    ) * 100

    average_daily_return = df["daily_return"].mean() * 100

    daily_volatility = df["daily_return"].std() * 100

    annualized_volatility = daily_volatility * (365 ** 0.5)

    maximum_drawdown = df["drawdown"].min() * 100

    best_day = df["daily_return"].max() * 100

    worst_day = df["daily_return"].min() * 100

    # Save results
    results.append({
        "Symbol": symbol,
        "Total Return (%)": round(total_return, 2),
        "Average Daily Return (%)": round(average_daily_return, 4),
        "Daily Volatility (%)": round(daily_volatility, 2),
        "Annualized Volatility (%)": round(annualized_volatility, 2),
        "Maximum Drawdown (%)": round(maximum_drawdown, 2),
        "Best Day (%)": round(best_day, 2),
        "Worst Day (%)": round(worst_day, 2)
    })

    print(f"Analyzed: {symbol}")


# ==========================================
# 3. ANALYZE ALL CRYPTOCURRENCIES
# ==========================================

for symbol in CRYPTOCURRENCIES:

    analyze_crypto(symbol)


# ==========================================
# 4. CREATE COMPARISON TABLE
# ==========================================

comparison = pd.DataFrame(results)

comparison = comparison.sort_values(
    by="Total Return (%)",
    ascending=False
)

print("\nCRYPTOCURRENCY COMPARISON")
print("=" * 100)

print(comparison.to_string(index=False))


# ==========================================
# 5. SAVE RESULTS
# ==========================================

output_path = REPORT_DIR / "crypto_comparison.csv"

comparison.to_csv(output_path, index=False)

print("\nAnalysis completed!")
print(f"Report saved: {output_path}")