
from pathlib import Path

import pandas as pd
import yfinance as yf


def download_etf_prices(tickers, start_date, end_date, output_file):
    """
    Download adjusted historical ETF prices from Yahoo Finance,
    clean the dataset and save it as a CSV file.
    """

    downloaded_data = yf.download(
        tickers=tickers,
        start=start_date,
        end=end_date,
        auto_adjust=True,
        actions=False,
        progress=True
    )

    if downloaded_data.empty:
        raise ValueError("No historical data were downloaded.")

    # Extract adjusted closing prices
    prices = downloaded_data["Close"].copy()

    # Keep original ticker order
    prices = prices.reindex(columns=tickers)

    # Clean and sort data
    prices = prices.sort_index()
    prices = prices[~prices.index.duplicated(keep="last")]
    prices = prices.dropna(how="all")
    prices.index.name = "Date"

    # Validate downloaded prices
    if prices.empty:
        raise ValueError("The downloaded price dataset is empty.")

    if prices.isna().any().any():
        raise ValueError("The downloaded price dataset contains missing values.")

    # Export dataset
    output_file = Path(output_file)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    prices.to_csv(output_file)

    return prices


def load_etf_prices(input_file):
    """Load historical ETF prices from a CSV file."""

    return pd.read_csv(
        input_file,
        index_col="Date",
        parse_dates=True
    )


def calculate_daily_returns(prices, start_date=None, end_date=None):
    """
    Calculate daily simple returns from adjusted closing prices.
    """

    returns = prices.pct_change(fill_method=None)
    returns = returns.dropna(how="any")

    if start_date is not None:
        returns = returns.loc[start_date:]

    if end_date is not None:
        returns = returns.loc[:end_date]

    return returns.copy()


def load_etf_returns(input_file):
    """Load historical ETF returns from a CSV file."""

    return pd.read_csv(
        input_file,
        index_col="Date",
        parse_dates=True
    )
