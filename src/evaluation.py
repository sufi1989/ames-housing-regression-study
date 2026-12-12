"""Leakage-aware regression evaluation helpers."""

from __future__ import annotations

from typing import Any

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def regression_metrics(y_true, y_pred) -> dict[str, float]:
    """Return the project's standard regression metrics."""
    return {
        "rmse": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "r2": float(r2_score(y_true, y_pred)),
    }


def summarize_cv_results(cv_results: dict[str, Any]) -> dict[str, float]:
    """Extract mean and standard deviation from common CV result keys."""
    summary = {}
    candidates = {
        "rmse": ("test_rmse", "test_neg_root_mean_squared_error"),
        "mae": ("test_mae", "test_neg_mean_absolute_error"),
        "r2": ("test_r2", "test_r2"),
    }
    for metric, keys in candidates.items():
        key = next((candidate for candidate in keys if candidate in cv_results), None)
        if key:
            values = np.asarray(cv_results[key], dtype=float)
            if key.startswith("test_neg_"):
                values = -values
            summary[f"{metric}_mean"] = float(values.mean())
            summary[f"{metric}_std"] = float(values.std(ddof=1))
    return summary
