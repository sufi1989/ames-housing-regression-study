"""Optional MLflow tracking helpers with a clear local default."""

from __future__ import annotations

from contextlib import contextmanager
import os
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def start_run(experiment_name: str = "ames-housing", tracking_uri: str | Path = "mlruns", **tags: str):
    """Start an MLflow run; import MLflow only when tracking is requested."""
    os.environ.setdefault("MLFLOW_ALLOW_FILE_STORE", "true")
    try:
        import mlflow
    except ImportError as exc:
        raise RuntimeError("MLflow tracking requires the mlflow package.") from exc

    tracking_uri = str(tracking_uri)
    uri = tracking_uri if "://" in tracking_uri else Path(tracking_uri).resolve().as_uri()
    mlflow.set_tracking_uri(uri)
    mlflow.set_experiment(experiment_name)
    return mlflow.start_run(tags=tags)


def log_results(params: dict[str, Any] | None = None, metrics: dict[str, float] | None = None):
    """Log parameters and metrics to the active MLflow run."""
    import mlflow

    if params:
        mlflow.log_params(params)
    if metrics:
        mlflow.log_metrics(metrics)


@contextmanager
def stage_run(stage_id: str, stage_name: str, config_path: str | Path | None = None):
    """Track one workflow stage and yield the active MLflow run."""
    os.environ.setdefault("MLFLOW_ALLOW_FILE_STORE", "true")
    try:
        import mlflow
    except ImportError as exc:
        raise RuntimeError("MLflow tracking requires the mlflow package.") from exc

    import tomllib

    path = Path(config_path) if config_path else ROOT / "workflow" / "mlflow_config.toml"
    with path.open("rb") as handle:
        config = tomllib.load(handle)
    tracking_uri = config.get("tracking_uri", "mlruns")
    tracking_uri = str(tracking_uri)
    uri = tracking_uri if "://" in tracking_uri else Path(tracking_uri).resolve().as_uri()
    mlflow.set_tracking_uri(uri)
    mlflow.set_experiment(config.get("experiment_name", "ames-housing"))
    with mlflow.start_run(run_name=stage_name, tags={"stage_id": stage_id, "stage_name": stage_name}) as run:
        mlflow.log_param("stage_id", stage_id)
        mlflow.log_param("stage_name", stage_name)
        yield run
