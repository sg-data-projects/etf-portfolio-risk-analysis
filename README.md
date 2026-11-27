# Geographic and Asset-Class Diversification in ETF Portfolios

**A Comparative Analysis of Portfolio Allocation Strategies (2014–2025)**

## Overview

This project investigates how geographic and asset-class diversification affect the risk and performance of ETF portfolios over the 2014–2025 period.

The analysis compares US, global and global ex-US equity exposures, progressively incorporating bonds and gold to examine the impact of different asset allocation strategies.

In addition, the project aims to evaluate whether quantitative portfolio allocation methods, specifically Global Minimum Variance and Risk Parity, can improve risk-adjusted performance compared with simple allocation strategies.

Historical performance, risk characteristics and portfolio resilience across different market conditions are considered throughout the analysis.

## Research Questions

The project addresses two main research questions:

- **RQ1 – Geographic and asset-class diversification:** How do geographic diversification and asset-class diversification affect portfolio performance and risk?
- **RQ2 – Portfolio optimization:** Does portfolio optimization improve risk-adjusted performance compared with simple allocation strategies?

## Investment Universe

The investment universe consists of six exchange-traded funds (ETFs), representing three equity exposures and three complementary asset classes.

| Ticker | Investment exposure |
|---|---|
| VTI | US equities |
| VXUS | Global ex-US equities |
| VT | Global equities |
| BND | US bonds |
| BNDX | International bonds |
| GLD | Gold |

A synthetic global bond portfolio, named `BNDW_synt`, is constructed by combining BND and BNDX with target weights of 51% and 49%, respectively. The portfolio is rebalanced monthly to maintain these target weights.

## Methodology

The analysis is structured in several stages:

1. **Data collection and preparation:** historical adjusted prices are retrieved from Yahoo Finance, daily returns are calculated, and the synthetic global bond portfolio is constructed.
2. **Exploratory data analysis:** descriptive statistics, historical performance, volatility, downside risk and correlations are examined.
3. **Strategic portfolio construction:** nine portfolios are designed by combining three geographic equity exposures with different asset allocations.
4. **Portfolio optimization:** Global Minimum Variance and Risk Parity strategies are evaluated against equal-weight benchmarks.
5. **Out-of-sample evaluation:** optimized portfolio strategies are assessed using historical data not employed in the corresponding weight estimation.

The optimization and out-of-sample stages are planned extensions of the current analysis.

## Repository Structure

```text
etf-portfolio-risk-analysis/
│
├── data/
│   └── .gitkeep
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   └── 02_exploratory_analysis.ipynb
│
├── src/
│   ├── data.py
│   ├── metrics.py
│   └── portfolio.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Data Sources

Historical ETF price data are obtained from Yahoo Finance using the `yfinance` Python library.

The analysis covers the period from January 2014 to December 2025. Historical prices are downloaded from 31 December 2013 to provide the initial reference point for return calculations.

The downloaded CSV files are generated locally and excluded from version control. This keeps the repository lightweight while allowing the datasets to be reproduced by running the data collection notebook.

## How to Run

1. Clone the repository.
2. Install the required Python packages:

```bash
pip install -r requirements.txt
```

3. Open and run `notebooks/01_data_collection.ipynb` to download historical prices and generate the daily return dataset.
4. Open and run `notebooks/02_exploratory_analysis.ipynb` to reproduce the exploratory analysis.

The notebooks should be executed in numerical order.

## Current Status

The data collection pipeline and exploratory analysis have been implemented.

The subsequent stages, including strategic portfolio comparison, quantitative optimization and out-of-sample evaluation, are part of the planned project development.# Geographic and Asset-Class Diversification in ETF Portfolios

**A Comparative Analysis of Portfolio Allocation Strategies (2014–2025)**

## Overview

This project investigates how geographic and asset-class diversification affect the risk and performance of ETF portfolios over the 2014–2025 period.

The analysis compares US, global and global ex-US equity exposures, progressively incorporating bonds and gold to examine the impact of different asset allocation strategies.

In addition, the project aims to evaluate whether quantitative portfolio allocation methods, specifically Global Minimum Variance and Risk Parity, can improve risk-adjusted performance compared with simple allocation strategies.

Historical performance, risk characteristics and portfolio resilience across different market conditions are considered throughout the analysis.

## Research Questions

The project addresses two main research questions:

- **RQ1 – Geographic and asset-class diversification:** How do geographic diversification and asset-class diversification affect portfolio performance and risk?
- **RQ2 – Portfolio optimization:** Does portfolio optimization improve risk-adjusted performance compared with simple allocation strategies?

## Investment Universe

The investment universe consists of six exchange-traded funds (ETFs), representing three equity exposures and three complementary asset classes.

| Ticker | Investment exposure |
|---|---|
| VTI | US equities |
| VXUS | Global ex-US equities |
| VT | Global equities |
| BND | US bonds |
| BNDX | International bonds |
| GLD | Gold |

A synthetic global bond portfolio, named `BNDW_synt`, is constructed by combining BND and BNDX with target weights of 51% and 49%, respectively. The portfolio is rebalanced monthly to maintain these target weights.

## Methodology

The analysis is structured in several stages:

1. **Data collection and preparation:** historical adjusted prices are retrieved from Yahoo Finance, daily returns are calculated, and the synthetic global bond portfolio is constructed.
2. **Exploratory data analysis:** descriptive statistics, historical performance, volatility, downside risk and correlations are examined.
3. **Strategic portfolio construction:** nine portfolios are designed by combining three geographic equity exposures with different asset allocations.
4. **Portfolio optimization:** Global Minimum Variance and Risk Parity strategies are evaluated against equal-weight benchmarks.
5. **Out-of-sample evaluation:** optimized portfolio strategies are assessed using historical data not employed in the corresponding weight estimation.

The optimization and out-of-sample stages are planned extensions of the current analysis.

## Repository Structure

```text
etf-portfolio-risk-analysis/
│
├── data/
│   └── .gitkeep
│
├── notebooks/
│   ├── 01_data_collection.ipynb
│   └── 02_exploratory_analysis.ipynb
│
├── src/
│   ├── data.py
│   ├── metrics.py
│   └── portfolio.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Data Sources

Historical ETF price data are obtained from Yahoo Finance using the `yfinance` Python library.

The analysis covers the period from January 2014 to December 2025. Historical prices are downloaded from 31 December 2013 to provide the initial reference point for return calculations.

The downloaded CSV files are generated locally and excluded from version control. This keeps the repository lightweight while allowing the datasets to be reproduced by running the data collection notebook.

## How to Run

1. Clone the repository.
2. Install the required Python packages:

```bash
pip install -r requirements.txt
```

3. Open and run `notebooks/01_data_collection.ipynb` to download historical prices and generate the daily return dataset.
4. Open and run `notebooks/02_exploratory_analysis.ipynb` to reproduce the exploratory analysis.

The notebooks should be executed in numerical order.

## Current Status

The data collection pipeline and exploratory analysis have been implemented.

The subsequent stages, including strategic portfolio comparison, quantitative optimization and out-of-sample evaluation, are part of the planned project development.