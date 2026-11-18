import pandas as pd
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
# 2. LOAD CRYPTO DATA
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

    returns_data[symbol] = (
        df.set_index("open_time")[symbol]
    )


# ==========================================
# 3. CREATE RETURNS DATAFRAME
# ==========================================

returns_df = pd.DataFrame(returns_data)

returns_df = returns_df.dropna()

weights = pd.Series(WEIGHTS)


# ==========================================
# 4. CALCULATE PORTFOLIO RETURNS
# ==========================================

portfolio_returns = (
    returns_df * weights
).sum(axis=1)


# ==========================================
# 5. CALCULATE HISTORICAL VAR
# ==========================================

# 5% quantile = VaR 95%
var_95 = portfolio_returns.quantile(0.05)

# 1% quantile = VaR 99%
var_99 = portfolio_returns.quantile(0.01)


# Convert negative returns into positive loss percentages
var_95_pct = -var_95 * 100

var_99_pct = -var_99 * 100


# ==========================================
# 6. CALCULATE CVAR
# ==========================================

# Average losses beyond VaR threshold
cvar_95 = -portfolio_returns[
    portfolio_returns <= var_95
].mean() * 100

cvar_99 = -portfolio_returns[
    portfolio_returns <= var_99
].mean() * 100


# ==========================================
# 7. CALCULATE PORTFOLIO VALUE
# ==========================================

portfolio_value = (
    1 + portfolio_returns
).cumprod() * INITIAL_INVESTMENT

current_portfolio_value = portfolio_value.iloc[-1]


# ==========================================
# 8. CALCULATE MONETARY RISK
# ==========================================

var_95_usdt = current_portfolio_value * var_95_pct / 100

var_99_usdt = current_portfolio_value * var_99_pct / 100

cvar_95_usdt = current_portfolio_value * cvar_95 / 100

cvar_99_usdt = current_portfolio_value * cvar_99 / 100


# ==========================================
# 9. DISPLAY RESULTS
# ==========================================

print("=" * 65)

print("PORTFOLIO VALUE AT RISK ANALYSIS")

print("=" * 65)

print(f"\nCurrent Portfolio Value: ${current_portfolio_value:.2f}")

print("\nHISTORICAL VALUE AT RISK")

print(f"VaR 95%: {var_95_pct:.2f}%")

print(f"VaR 95% (USDT): ${var_95_usdt:.2f}")

print(f"VaR 99%: {var_99_pct:.2f}%")

print(f"VaR 99% (USDT): ${var_99_usdt:.2f}")


print("\nCONDITIONAL VALUE AT RISK")

print(f"CVaR 95%: {cvar_95:.2f}%")

print(f"CVaR 95% (USDT): ${cvar_95_usdt:.2f}")

print(f"CVaR 99%: {cvar_99:.2f}%")

print(f"CVaR 99% (USDT): ${cvar_99_usdt:.2f}")


# ==========================================
# 10. SAVE RESULTS
# ==========================================

results = pd.DataFrame({

    "Metric": [
        "VaR 95%",
        "VaR 99%",
        "CVaR 95%",
        "CVaR 99%"
    ],

    "Risk (%)": [
        var_95_pct,
        var_99_pct,
        cvar_95,
        cvar_99
    ],

    "Risk (USDT)": [
        var_95_usdt,
        var_99_usdt,
        cvar_95_usdt,
        cvar_99_usdt
    ]

})

results.to_csv(
    REPORT_DIR / "portfolio_var.csv",
    index=False
)


print("\nVAR ANALYSIS COMPLETED!")