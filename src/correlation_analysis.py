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

    # Calculate daily returns
    df[symbol] = df["close"].pct_change()

    # Store returns
    returns_data[symbol] = df.set_index("open_time")[symbol]


# ==========================================
# 3. CREATE RETURNS DATAFRAME
# ==========================================

returns_df = pd.DataFrame(returns_data)

# Remove rows with missing values
returns_df = returns_df.dropna()

print("DAILY RETURNS DATA")
print(returns_df.head())


# ==========================================
# 4. CORRELATION MATRIX
# ==========================================

correlation_matrix = returns_df.corr(method="pearson")

print("\nCORRELATION MATRIX")
print(correlation_matrix.round(3))


# ==========================================
# 5. SAVE CORRELATION MATRIX
# ==========================================

correlation_path = REPORT_DIR / "crypto_correlation.csv"

correlation_matrix.to_csv(correlation_path)


# ==========================================
# 6. CORRELATION HEATMAP
# ==========================================

plt.figure(figsize=(9, 7))

plt.imshow(
    correlation_matrix,
    cmap="coolwarm",
    vmin=-1,
    vmax=1
)

plt.colorbar(label="Correlation")

plt.xticks(
    range(len(SYMBOLS)),
    SYMBOLS
)

plt.yticks(
    range(len(SYMBOLS)),
    SYMBOLS
)

plt.title("Cryptocurrency Correlation Matrix")

for i in range(len(SYMBOLS)):
    for j in range(len(SYMBOLS)):

        plt.text(
            j,
            i,
            f"{correlation_matrix.iloc[i, j]:.2f}",
            ha="center",
            va="center"
        )

plt.tight_layout()

plt.savefig(
    REPORT_DIR / "crypto_correlation_heatmap.png",
    dpi=150
)

plt.show()

print("\nCORRELATION ANALYSIS COMPLETED!")