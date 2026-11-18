import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path


# ==========================================
# 1. PROJECT SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

SYMBOLS = [
    "BTCUSDT",
    "ETHUSDT",
    "SOLUSDT",
    "BNBUSDT"
]

WEIGHTS = {
    "BTCUSDT": 0.25,
    "ETHUSDT": 0.25,
    "SOLUSDT": 0.25,
    "BNBUSDT": 0.25
}

INITIAL_INVESTMENT = 1000


# ==========================================
# 2. LOAD CLOSING PRICES
# ==========================================

prices_data = {}

for symbol in SYMBOLS:

    file_path = DATA_DIR / f"{symbol.lower()}_1d.csv"

    df = pd.read_csv(file_path)

    df["open_time"] = pd.to_datetime(
        df["open_time"],
        utc=True
    )

    df = df.sort_values("open_time")

    prices_data[symbol] = (
        df.set_index("open_time")["close"]
    )


# Create one DataFrame with all closing prices
prices_df = pd.DataFrame(prices_data)

# Keep only dates available for all assets
prices_df = prices_df.dropna()

prices_df = prices_df.sort_index()


# ==========================================
# 3. CALCULATE DAILY RETURNS
# ==========================================

returns_df = prices_df.pct_change().dropna()

weights = pd.Series(WEIGHTS)


# ==========================================
# 4. BUY & HOLD STRATEGY
# ==========================================

# Calculate cumulative growth of each asset
asset_growth = (1 + returns_df).cumprod()

# Initial allocation for each cryptocurrency
initial_allocations = weights * INITIAL_INVESTMENT

# Calculate the value of each asset in the portfolio
asset_values = asset_growth.mul(initial_allocations, axis=1)

# Total Buy & Hold portfolio value
buy_hold_value = asset_values.sum(axis=1)


# ==========================================
# 5. DAILY REBALANCING STRATEGY
# ==========================================

# Calculate daily portfolio return using fixed weights
daily_rebalanced_returns = returns_df.mul(
    weights,
    axis=1
).sum(axis=1)

# Calculate portfolio value over time
daily_rebalanced_value = (
    1 + daily_rebalanced_returns
).cumprod() * INITIAL_INVESTMENT


# ==========================================
# 6. ADD INITIAL PORTFOLIO VALUE
# ==========================================

initial_date = prices_df.index[0]

buy_hold_value.loc[initial_date] = INITIAL_INVESTMENT

daily_rebalanced_value.loc[initial_date] = INITIAL_INVESTMENT

buy_hold_value = buy_hold_value.sort_index()

daily_rebalanced_value = daily_rebalanced_value.sort_index()


# ==========================================
# 7. CREATE COMPARISON DATAFRAME
# ==========================================

comparison_df = pd.DataFrame({

    "Buy & Hold": buy_hold_value,

    "Daily Rebalancing": daily_rebalanced_value

})


# ==========================================
# 8. CALCULATE PERFORMANCE METRICS
# ==========================================

def calculate_metrics(portfolio_value):

    daily_returns = portfolio_value.pct_change().dropna()

    total_return = (
        portfolio_value.iloc[-1] /
        INITIAL_INVESTMENT - 1
    ) * 100

    annualized_volatility = (
        daily_returns.std() * (365 ** 0.5)
    ) * 100

    running_max = portfolio_value.cummax()

    drawdown = (
        portfolio_value / running_max
    ) - 1

    maximum_drawdown = drawdown.min() * 100

    annualized_return = (
        (portfolio_value.iloc[-1] / INITIAL_INVESTMENT)
        ** (365 / len(daily_returns)) - 1
    ) * 100

    return {
        "Final Value (USDT)": round(portfolio_value.iloc[-1], 2),
        "Total Return (%)": round(total_return, 2),
        "Annualized Return (%)": round(annualized_return, 2),
        "Annualized Volatility (%)": round(annualized_volatility, 2),
        "Maximum Drawdown (%)": round(maximum_drawdown, 2)
    }


# Calculate metrics for both strategies
buy_hold_metrics = calculate_metrics(buy_hold_value)

rebalancing_metrics = calculate_metrics(daily_rebalanced_value)


# ==========================================
# 9. CREATE FINAL COMPARISON TABLE
# ==========================================

results = pd.DataFrame({

    "Buy & Hold": buy_hold_metrics,

    "Daily Rebalancing": rebalancing_metrics

})


print("=" * 70)

print("BUY & HOLD VS DAILY REBALANCING")

print("=" * 70)

print(results)


# ==========================================
# 10. SAVE RESULTS
# ==========================================

comparison_df.to_csv(
    REPORT_DIR / "portfolio_strategies.csv"
)

results.to_csv(
    REPORT_DIR / "strategy_comparison.csv"
)


# ==========================================
# 11. PORTFOLIO PERFORMANCE CHART
# ==========================================

plt.figure(figsize=(14, 6))

plt.plot(
    comparison_df.index,
    comparison_df["Buy & Hold"],
    label="Buy & Hold"
)

plt.plot(
    comparison_df.index,
    comparison_df["Daily Rebalancing"],
    label="Daily Rebalancing"
)

plt.axhline(
    y=INITIAL_INVESTMENT,
    linestyle="--",
    label="Initial Investment"
)

plt.title("Buy & Hold vs Daily Rebalancing")

plt.xlabel("Date")

plt.ylabel("Portfolio Value (USDT)")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "strategy_comparison.png",
    dpi=150
)

plt.show()


print("\nSTRATEGY COMPARISON COMPLETED!")