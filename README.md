# Crypto Risk & Investment Analytics

### Cryptocurrency Market Analysis, Portfolio Performance & Risk Assessment

A data analytics project focused on cryptocurrency market analysis, portfolio performance evaluation, risk measurement, and investment strategy comparison using Python, SQL, and Power BI.

The project analyzes four major cryptocurrencies: Bitcoin (BTC), Ethereum (ETH), Solana (SOL), and BNB.

---

## Project Overview

The main goal of this project is to analyze cryptocurrency market behavior, evaluate portfolio performance, identify investment risks, and compare different portfolio management strategies.

The analysis uses historical daily market data collected from the Binance Spot API.

### Cryptocurrencies Analyzed

- BTCUSDT — Bitcoin
- ETHUSDT — Ethereum
- SOLUSDT — Solana
- BNBUSDT — BNB

### Dataset

- Data source: Binance Spot API
- Time interval: 1 day
- Period: November 18, 2025 – November 17, 2026
- 365 daily observations per cryptocurrency
- 364 daily return observations

---

## Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Data collection, processing, and financial analysis |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical calculations |
| SQL | Data querying and analytical operations |
| Power BI | Interactive dashboards and data visualization |
| Git & GitHub | Version control and project documentation |

---

## Power BI Dashboard

The interactive Power BI report contains four analytical pages.

### 1. Market Overview

![Market Overview](power_bi/Screenshots/01_market_overview.png)

Provides an overview of cryptocurrency market performance and key asset metrics.

### 2. Portfolio Performance

![Portfolio Performance](power_bi/Screenshots/02_portfolio_performance.png)

Evaluates portfolio value, returns, daily performance, drawdowns, and investment strategy results.

### 3. Risk Analysis

![Risk Analysis](power_bi/Screenshots/03_risk_analysis.png)

Analyzes portfolio risk through Historical VaR, CVaR, stress testing, and cryptocurrency correlation.

### 4. Strategy Analysis

![Strategy Analysis](power_bi/Screenshots/04_strategy_analysis.png)

Compares two portfolio management strategies:

- Buy & Hold
- Daily Rebalancing

---

## Portfolio Performance

The portfolio simulation uses an initial investment of 1,000 USDT with equal allocation across four cryptocurrencies.

| Metric | Result |
|---|---:|
| Initial Investment | 1,000 USDT |
| Final Portfolio Value | 609.62 USDT |
| Total Return | -39.04% |
| Average Daily Return | -0.1017% |
| Annualized Return | -39.12% |
| Annualized Volatility | 49.90% |
| Maximum Drawdown | -47.18% |
| Sharpe Ratio | -0.744 |

---

## Risk Analysis

The project applies several financial risk measurement techniques.

### Value at Risk (VaR)

Historical one-day portfolio risk estimates:

| Metric | Result |
|---|---:|
| VaR 95% | 4.05% |
| VaR 99% | 7.05% |
| CVaR 95% | 5.94% |
| CVaR 99% | 9.55% |

### Stress Testing

Four hypothetical market scenarios are evaluated:

- Moderate Decline
- Strong Decline
- Market Crisis
- Bitcoin Shock

### Correlation Analysis

Pearson correlation is used to evaluate relationships between daily cryptocurrency returns and assess potential diversification benefits.

---

## Investment Strategy Comparison

Two portfolio strategies are compared:

- Buy & Hold
- Daily Rebalancing

| Metric | Buy & Hold | Daily Rebalancing |
|---|---:|---:|
| Final Portfolio Value | 602.11 USDT | 609.62 USDT |
| Total Return | -39.79% | -39.04% |
| Annualized Return | -39.87% | -39.12% |
| Annualized Volatility | 49.46% | 49.90% |
| Maximum Drawdown | -46.95% | -47.18% |

Daily Rebalancing achieved a slightly higher final portfolio value in this historical simulation, but also showed slightly higher volatility and maximum drawdown.

---

## Project Structure

```text
crypto-risk-investment-analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│
├── power_bi/
│   ├── Screenshots/
│   ├── Crypto_Risk_Investment_Analytics.pbix
│   └── README.md
│
├── reports/
│   ├── CSV analytical results
│   ├── PNG analytical visualizations
│   ├── English audit report
│   └── Ukrainian audit report
│
├── sql/
│
├── src/
│   ├── binance_data.py
│   ├── correlation_analysis.py
│   ├── eda_analysis.py
│   ├── multi_crypto_analysis.py
│   ├── portfolio_analysis.py
│   ├── portfolio_strategies.py
│   ├── portfolio_var.py
│   ├── stress_testing.py
│   └── validate_data.py
│
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Reports & Documentation

Detailed project audit reports are available in the `reports/` directory:

- Detailed Audit Report — English
- Detailed Audit Report — Ukrainian

The reports cover data quality, analytical methodology, portfolio performance, risk metrics, strategy comparison, and project limitations.

---

## Key Findings

- Bitcoin demonstrated the strongest total return among the four analyzed assets.
- Solana showed the highest annualized volatility and maximum drawdown.
- Cryptocurrency daily returns exhibited strong positive correlations.
- Daily Rebalancing slightly outperformed Buy & Hold in final portfolio value during the analyzed period.
- Historical risk metrics and stress testing highlight the potential downside exposure of the portfolio.

---

## Limitations

- The analysis is based on historical market data.
- Stress-testing scenarios are hypothetical assumptions.
- Transaction fees, slippage, taxes, and market impact are not included in the strategy comparison.
- Historical performance does not guarantee future results.
- Risk metrics are estimates and do not represent maximum possible losses.

---

## Disclaimer

This project is created for educational and analytical purposes only.

It does not constitute financial or investment advice.

---

## Author

**Nazar**

Data Analytics Portfolio Project

GitHub: [@nazarko5674](https://github.com/nazarko5674)