"""Centralized data loading helpers."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]


def load_housing_data(path: str | Path | None = None) -> pd.DataFrame:
    """Load Ames Housing data using the project's established NA rule."""
    data_path = Path(path) if path else ROOT / "data" / "AmesHousing.csv"
    return pd.read_csv(data_path, na_values=["NA"])
