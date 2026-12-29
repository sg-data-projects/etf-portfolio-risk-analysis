
import numpy as np
import pandas as pd


def calculate_downside_deviation(
    returns,
    target=0.0,
    periods_per_year=252
):
    """
    Calculate annualized downside deviation.

    Downside deviation measures the dispersion of returns
    below a specified target return.
    """

    if returns.empty:
        raise ValueError("Returns dataset is empty.")

    if returns.isna().any().any():
        raise ValueError("Returns contain missing values.")

    if periods_per_year <= 0:
        raise ValueError("Periods per year must be positive.")

    downside_returns = (returns - target).clip(upper=0)

    downside_deviation = np.sqrt(
        (downside_returns ** 2).mean()
    ) * np.sqrt(periods_per_year)

    return downside_deviation


def calculate_historical_var(returns, confidence_level=0.95):
    """
    Calculate historical Value at Risk (VaR).

    VaR represents the loss threshold corresponding
    to a specified confidence level.
    """

    if returns.empty:
        raise ValueError("Returns dataset is empty.")

    if returns.isna().any().any():
        raise ValueError("Returns contain missing values.")

    if not 0 < confidence_level < 1:
        raise ValueError("Confidence level must be between 0 and 1.")

    percentile = 1 - confidence_level

    var = -returns.quantile(percentile)

    return var


def calculate_historical_es(returns, confidence_level=0.95):
    """
    Calculate historical Expected Shortfall (ES).

    ES represents the average loss among observations
    falling at or below the historical VaR threshold.
    """

    if returns.empty:
        raise ValueError("Returns dataset is empty.")

    if returns.isna().any().any():
        raise ValueError("Returns contain missing values.")

    if not 0 < confidence_level < 1:
        raise ValueError("Confidence level must be between 0 and 1.")

    percentile = 1 - confidence_level

    var_threshold = returns.quantile(percentile)

    if isinstance(returns, pd.Series):
        expected_shortfall = -returns[
            returns <= var_threshold
        ].mean()

    else:
        expected_shortfall = -returns.where(
            returns.le(var_threshold, axis="columns")
        ).mean()

    return expected_shortfall


def calculate_drawdown(returns):
    """
    Calculate the historical drawdown series.

    Drawdown measures the percentage decline in investment
    value relative to its previous peak.
    """

    if returns.empty:
        raise ValueError("Returns dataset is empty.")

    if returns.isna().any().any():
        raise ValueError("Returns contain missing values.")

    wealth_index = (1 + returns).cumprod()

    running_peak = wealth_index.cummax().clip(lower=1)

    drawdown = wealth_index / running_peak - 1

    return drawdown


def calculate_max_drawdown(returns):
    """
    Calculate the maximum drawdown over the analysis period.
    """

    drawdown = calculate_drawdown(returns)

    return drawdown.min()
