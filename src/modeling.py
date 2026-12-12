"""Reusable scikit-learn model pipeline builders."""

from __future__ import annotations

from typing import Sequence

from sklearn.base import RegressorMixin
from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge
from sklearn.pipeline import Pipeline

from .preprocessing import build_preprocessor


def build_regression_pipeline(
    numeric_columns: Sequence[str],
    categorical_columns: Sequence[str],
    estimator: RegressorMixin,
    *,
    scale_numeric: bool = True,
) -> Pipeline:
    """Combine preprocessing and an estimator into one leakage-safe pipeline."""
    return Pipeline(
        [
            (
                "preprocessor",
                build_preprocessor(
                    numeric_columns,
                    categorical_columns,
                    scale_numeric=scale_numeric,
                ),
            ),
            ("model", estimator),
        ]
    )


def linear_regression_pipeline(numeric_columns, categorical_columns):
    return build_regression_pipeline(numeric_columns, categorical_columns, LinearRegression())


def ridge_pipeline(numeric_columns, categorical_columns, alpha: float = 1.0):
    return build_regression_pipeline(numeric_columns, categorical_columns, Ridge(alpha=alpha))


def lasso_pipeline(numeric_columns, categorical_columns, alpha: float = 0.001):
    return build_regression_pipeline(numeric_columns, categorical_columns, Lasso(alpha=alpha, max_iter=10000))


def elastic_net_pipeline(numeric_columns, categorical_columns, alpha: float = 0.001, l1_ratio: float = 0.5):
    estimator = ElasticNet(alpha=alpha, l1_ratio=l1_ratio, max_iter=10000)
    return build_regression_pipeline(numeric_columns, categorical_columns, estimator)
