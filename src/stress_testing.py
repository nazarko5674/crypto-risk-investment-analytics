import pandas as pd
from pathlib import Path


# ==========================================
# 1. PROJECT SETTINGS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

INITIAL_PORTFOLIO = 609.62

WEIGHTS = {
    "BTCUSDT": 0.25,
    "ETHUSDT": 0.25,
    "SOLUSDT": 0.25,
    "BNBUSDT": 0.25
}


# ==========================================
# 2. DEFINE STRESS SCENARIOS
# ==========================================

scenarios = {

    "Moderate Decline": {
        "BTCUSDT": -0.05,
        "ETHUSDT": -0.07,
        "SOLUSDT": -0.08,
        "BNBUSDT": -0.06
    },

    "Strong Decline": {
        "BTCUSDT": -0.15,
        "ETHUSDT": -0.20,
        "SOLUSDT": -0.25,
        "BNBUSDT": -0.18
    },

    "Market Crisis": {
        "BTCUSDT": -0.30,
        "ETHUSDT": -0.40,
        "SOLUSDT": -0.50,
        "BNBUSDT": -0.35
    },

    "Bitcoin Shock": {
        "BTCUSDT": -0.20,
        "ETHUSDT": -0.25,
        "SOLUSDT": -0.30,
        "BNBUSDT": -0.22
    }
}


# ==========================================
# 3. CALCULATE STRESS TEST RESULTS
# ==========================================

results = []

for scenario_name, asset_changes in scenarios.items():

    portfolio_return = sum(
        WEIGHTS[symbol] * asset_changes[symbol]
        for symbol in WEIGHTS
    )

    portfolio_loss = (
        INITIAL_PORTFOLIO * portfolio_return
    )

    final_value = (
        INITIAL_PORTFOLIO + portfolio_loss
    )

    results.append({

        "Scenario": scenario_name,

        "Portfolio Return (%)": round(
            portfolio_return * 100, 2
        ),

        "Portfolio Loss (USDT)": round(
            portfolio_loss, 2
        ),

        "Final Portfolio Value (USDT)": round(
            final_value, 2
        )
    })


# ==========================================
# 4. CREATE RESULTS TABLE
# ==========================================

stress_results = pd.DataFrame(results)

print("=" * 75)

print("PORTFOLIO STRESS TESTING")

print("=" * 75)

print(f"\nInitial Portfolio Value: ${INITIAL_PORTFOLIO:.2f}")

print("\nSTRESS TEST RESULTS")

print(stress_results.to_string(index=False))


# ==========================================
# 5. SAVE RESULTS
# ==========================================

output_path = REPORT_DIR / "stress_testing.csv"

stress_results.to_csv(
    output_path,
    index=False
)


print("\nSTRESS TESTING COMPLETED!")

print(f"Report saved: {output_path}")