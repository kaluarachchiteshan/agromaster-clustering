"""Farmer-facing outputs built from regime labels (filled in during notebook 07)."""

import pandas as pd


def risk_calendar(regimes: pd.DataFrame) -> pd.DataFrame:
    """Share of Glut weeks per (Commodity, month) — the oversupply-risk heatmap."""
    raise NotImplementedError("Implement in notebook 07, then move here.")


def transition_matrix(regimes: pd.DataFrame, commodity: str) -> pd.DataFrame:
    """P(next week's regime | this week's regime) for one commodity."""
    raise NotImplementedError("Implement in notebook 07, then move here.")


def best_market(regimes: pd.DataFrame, commodity: str, state: str, week) -> pd.DataFrame:
    """Nearby markets ranked by regime and price for a given week."""
    raise NotImplementedError("Implement in notebook 07, then move here.")


def farmer_report(commodity: str, state: str) -> str:
    """One advisory card: status, price vs normal, recovery, best mandi, risky months."""
    raise NotImplementedError("Implement in notebook 07, then move here.")
