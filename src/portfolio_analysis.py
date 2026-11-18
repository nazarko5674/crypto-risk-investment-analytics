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

# Equal portfolio weights
WEIGHTS = {
    "BTCUSDT": 0.25,
    "ETHUSDT": 0.25,
    "SOLUSDT": 0.25,
    "BNBUSDT": 0.25
}

INITIAL_INVESTMENT = 1000

RISK_FREE_RATE = 0.0


# ==========================================
# 2. LOAD DAILY RETURNS
# ==========================================

returns_data = {}

for symbol in SYMBOLS:

    file_path = DATA_DIR / f"{symbol.lower()}_1d.csv"

    df = pd.read_csv(file_path)

    df["open_time"] = pd.to_datetime(
        df["open_time"],
        utc=True
    )

    df = df.sort_values("open_time")

    df[symbol] = df["close"].pct_change()

    returns_data[symbol] = df.set_index("open_time")[symbol]


returns_df = pd.DataFrame(returns_data)

returns_df = returns_df.dropna()


# ==========================================
# 3. CALCULATE PORTFOLIO RETURNS
# ==========================================

weights = pd.Series(WEIGHTS)

portfolio_returns = (
    returns_df * weights
).sum(axis=1)


# ==========================================
# 4. CALCULATE PORTFOLIO VALUE
# ==========================================

portfolio_value = (
    1 + portfolio_returns
).cumprod() * INITIAL_INVESTMENT


# ==========================================
# 5. CALCULATE RISK METRICS
# ==========================================

total_return = (
    portfolio_value.iloc[-1] /
    INITIAL_INVESTMENT - 1
) * 100

daily_volatility = portfolio_returns.std() * 100

annualized_volatility = (
    portfolio_returns.std() * (365 ** 0.5)
) * 100

average_daily_return = portfolio_returns.mean() * 100

annualized_return = (
    (1 + portfolio_returns).prod() **
    (365 / len(portfolio_returns)) - 1
) * 100


# Maximum Drawdown
running_max = portfolio_value.cummax()

drawdown = (
    portfolio_value / running_max
) - 1

maximum_drawdown = drawdown.min() * 100


# Sharpe Ratio
daily_risk_free_rate = (
    (1 + RISK_FREE_RATE) ** (1 / 365) - 1
)

excess_returns = (
    portfolio_returns - daily_risk_free_rate
)

sharpe_ratio = (
    excess_returns.mean() /
    portfolio_returns.std()
) * (365 ** 0.5)


# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

print("=" * 60)
print("PORTFOLIO RISK ANALYSIS")
print("=" * 60)

print(f"\nInitial Investment: ${INITIAL_INVESTMENT:,.2f}")

print(f"Final Portfolio Value: ${portfolio_value.iloc[-1]:,.2f}")

print(f"Total Return: {total_return:.2f}%")

print(f"Average Daily Return: {average_daily_return:.4f}%")

print(f"Annualized Return: {annualized_return:.2f}%")

print(f"Daily Volatility: {daily_volatility:.2f}%")

print(f"Annualized Volatility: {annualized_volatility:.2f}%")

print(f"Maximum Drawdown: {maximum_drawdown:.2f}%")

print(f"Sharpe Ratio: {sharpe_ratio:.3f}")


# ==========================================
# 7. SAVE PORTFOLIO DATA
# ==========================================

portfolio_df = pd.DataFrame({
    "daily_return": portfolio_returns,
    "portfolio_value": portfolio_value,
    "drawdown": drawdown
})

portfolio_df.to_csv(
    REPORT_DIR / "portfolio_performance.csv"
)


# ==========================================
# 8. PORTFOLIO PERFORMANCE CHART
# ==========================================

plt.figure(figsize=(14, 6))

plt.plot(
    portfolio_value.index,
    portfolio_value.values,
    label="Portfolio Value"
)

plt.title("Portfolio Performance - Last 365 Days")

plt.xlabel("Date")

plt.ylabel("Portfolio Value (USDT)")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "portfolio_performance.png",
    dpi=150
)

plt.show()


# ==========================================
# 9. DRAWDOWN CHART
# ==========================================

plt.figure(figsize=(14, 6))

plt.plot(
    drawdown.index,
    drawdown.values * 100,
    label="Portfolio Drawdown"
)

plt.title("Portfolio Maximum Drawdown Analysis")

plt.xlabel("Date")

plt.ylabel("Drawdown (%)")

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "portfolio_drawdown.png",
    dpi=150
)

plt.show()


print("\nPORTFOLIO ANALYSIS COMPLETED!")