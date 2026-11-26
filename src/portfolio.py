
import numpy as np
import pandas as pd


def calculate_synthetic_bond_returns(
    bond_returns,
    target_weights=(0.51, 0.49)
):
    """
    Calculate daily returns of a synthetic global bond portfolio
    with monthly rebalancing.
    """

    target_weights = np.array(target_weights, dtype=float)

    if bond_returns.shape[1] != len(target_weights):
        raise ValueError(
            "The number of target weights must match the number of assets."
        )

    if not np.isclose(target_weights.sum(), 1.0):
        raise ValueError("Target weights must sum to 1.")

    if (target_weights < 0).any():
        raise ValueError("Target weights cannot be negative.")

    if bond_returns.isna().any().any():
        raise ValueError("Bond returns contain missing values.")

    synthetic_returns = []

    weights = target_weights.copy()
    previous_month = None

    for date, daily_returns in bond_returns.iterrows():

        current_month = date.to_period("M")

        # Reset weights at the beginning of each month
        if current_month != previous_month:
            weights = target_weights.copy()

        # Calculate daily portfolio return
        portfolio_return = np.dot(
            weights,
            daily_returns.values
        )

        synthetic_returns.append(portfolio_return)

        # Update weights after daily market movements
        weights = (
            weights * (1 + daily_returns.values)
            / (1 + portfolio_return)
        )

        previous_month = current_month

    return pd.Series(
        synthetic_returns,
        index=bond_returns.index,
        name="BNDW_synt"
    )
