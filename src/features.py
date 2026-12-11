"""Weekly regime features (filled in during notebook 03).

Planned features per (Commodity, State, week):
    rel_to_median  Modal price / rolling median price
    weekly_return  % change from the previous week
    volatility     rolling std of weekly returns
    spread         (Max_Price - Min_Price) / Modal_Price
    n_markets      number of markets reporting that week
"""

import pandas as pd

from . import config


def make_weekly(df: pd.DataFrame, group_cols=("Commodity", "State")) -> pd.DataFrame:
    """Aggregate daily market prices to one weekly row per group."""
    raise NotImplementedError("Implement in notebook 03, then move here.")


def add_regime_features(weekly: pd.DataFrame,
                        group_cols=("Commodity", "State")) -> pd.DataFrame:
    """Add the FEATURE_COLUMNS from config to the weekly table."""
    raise NotImplementedError("Implement in notebook 03, then move here.")


def seasonal_curves(weekly: pd.DataFrame) -> pd.DataFrame:
    """Average normalised price by week-of-year per commodity (for notebook 04f)."""
    raise NotImplementedError("Implement in notebook 04f, then move here.")
