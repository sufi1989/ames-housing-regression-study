"""Build the simple linear regression notebook without executing it."""

from pathlib import Path

import nbformat as nbf


ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "05_Simple_Linear_Regression.ipynb"


def md(value):
    return nbf.v4.new_markdown_cell(value.strip())


def py(value):
    return nbf.v4.new_code_cell(value.strip())


cells = [
    md(
        """
        # 05 - Simple Linear Regression

        This notebook executes the simple linear regression plan. It demonstrates the conditional mean, OLS objective, fitted values, residuals, standard errors, confidence intervals, prediction intervals, sums of squares, and the difference between inference and prediction.

        Each predictor is fitted separately. No model is selected as final and no causal conclusion is made.
        """
    ),
    md(
        """
        ## Analysis 1: Setup and Model Definitions

        Use selected interpretable predictors from the prior EDA. `Overall Qual` is treated as an ordinal score for this educational simple-regression demonstration; this does not decide its later modeling representation.
        """
    ),
    py(
        r'''
from pathlib import Path
import math
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

from src.modeling import linear_regression_pipeline

warnings.filterwarnings("ignore")
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.precision", 6)

PROJECT_ROOT = Path.cwd()
if not (PROJECT_ROOT / "data").exists():
    PROJECT_ROOT = PROJECT_ROOT.parent
DATA_PATH = PROJECT_ROOT / "data" / "AmesHousing.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "simple_regression"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(DATA_PATH, na_values=["NA"])
target_name = "SalePrice"
predictors = ["Gr Liv Area", "Overall Qual", "Year Built", "Total Bsmt SF", "Garage Area"]
assert all(column in df.columns for column in predictors + [target_name])
print(f"Dataset shape: {df.shape}")
print(f"Selected predictors: {predictors}")
'''
    ),
    md(
        """
        ## Analysis 2: OLS Estimates, Inference, and Metrics

        For each predictor, fit `SalePrice = beta_0 + beta_1 X + error` using complete pairs. Calculate coefficients, fitted values, residuals, RSS, TSS, explained variation, degrees of freedom, standard errors, t-statistics, F-statistics, confidence intervals, RMSE, MAE, `R^2`, and adjusted `R^2`.
        """
    ),
    py(
        r'''
def fit_simple_ols(frame, predictor):
    complete = frame[[predictor, target_name]].dropna()
    x = complete[predictor].to_numpy(dtype=float)
    y = complete[target_name].to_numpy(dtype=float)
    design = np.column_stack([np.ones(len(x)), x])
    coefficients, _, rank, _ = np.linalg.lstsq(design, y, rcond=None)
    fitted = design @ coefficients
    residuals = y - fitted
    n = len(y)
    p = design.shape[1]
    residual_df = n - rank
    rss = float(np.sum(residuals ** 2))
    tss = float(np.sum((y - y.mean()) ** 2))
    explained = tss - rss
    sigma2 = rss / residual_df
    covariance = sigma2 * np.linalg.inv(design.T @ design)
    standard_errors = np.sqrt(np.diag(covariance))
    t_statistics = coefficients / standard_errors
    t_p_values = 2 * stats.t.sf(np.abs(t_statistics), residual_df)
    alpha = 0.05
    critical = stats.t.ppf(1 - alpha / 2, residual_df)
    ci_low = coefficients - critical * standard_errors
    ci_high = coefficients + critical * standard_errors
    f_statistic = (explained / (p - 1)) / (rss / residual_df)
    f_p_value = stats.f.sf(f_statistic, p - 1, residual_df)
    return {
        "predictor": predictor,
        "n": n,
        "missing_excluded": len(frame) - n,
        "intercept": coefficients[0],
        "slope": coefficients[1],
        "intercept_se": standard_errors[0],
        "slope_se": standard_errors[1],
        "slope_t": t_statistics[1],
        "slope_p": t_p_values[1],
        "slope_ci_low": ci_low[1],
        "slope_ci_high": ci_high[1],
        "f_statistic": f_statistic,
        "f_p_value": f_p_value,
        "residual_df": residual_df,
        "rss": rss,
        "tss": tss,
        "explained_variation": explained,
        "r2": explained / tss,
        "adjusted_r2": 1 - (1 - explained / tss) * (n - 1) / residual_df,
        "rmse": math.sqrt(rss / n),
        "mae": float(np.mean(np.abs(residuals))),
        "x": x,
        "y": y,
        "design": design,
        "fitted": fitted,
        "residuals": residuals,
        "coefficients": coefficients,
        "covariance": covariance,
    }


fits = {predictor: fit_simple_ols(df, predictor) for predictor in predictors}
coefficient_rows = []
pipeline_rows = []
for predictor, result in fits.items():
    row = {"predictor": predictor}
    row.update({key: value for key, value in result.items() if isinstance(value, (int, float, np.integer, np.floating))})
    coefficient_rows.append(row)
coefficient_df = pd.DataFrame(coefficient_rows)
coefficient_df.to_csv(OUTPUT_DIR / "simple_regression_inference_metrics.csv", index=False)
display(coefficient_df)
'''
    ),
    md(
        """
        ## Analysis 3: Fitted Values, Residuals, and Intervals

        Show confidence intervals for the conditional mean and wider prediction intervals for new individual observations. These intervals answer different questions and are not interchangeable.
        """
    ),
    py(
        r'''
interval_rows = []
for predictor, result in fits.items():
    x = result["x"]
    y = result["y"]
    beta = result["coefficients"]
    design = result["design"]
    residual_df = result["residual_df"]
    sigma = math.sqrt(result["rss"] / residual_df)
    inverse = np.linalg.inv(design.T @ design)
    grid = np.linspace(x.min(), x.max(), 100)
    grid_design = np.column_stack([np.ones(len(grid)), grid])
    means = grid_design @ beta
    leverage = np.einsum("ij,jk,ik->i", grid_design, inverse, grid_design)
    critical = stats.t.ppf(0.975, residual_df)
    mean_margin = critical * sigma * np.sqrt(leverage)
    prediction_margin = critical * sigma * np.sqrt(1 + leverage)
    for value, mean, mean_low, mean_high, prediction_low, prediction_high in zip(grid, means, means - mean_margin, means + mean_margin, means - prediction_margin, means + prediction_margin):
        interval_rows.append({"predictor": predictor, "x": value, "fitted_mean": mean, "mean_ci_low": mean_low, "mean_ci_high": mean_high, "prediction_low": prediction_low, "prediction_high": prediction_high})
    interval_frame = pd.DataFrame({"x": x, "y": y, "fitted": result["fitted"], "residual": result["residuals"]})
    interval_frame.nlargest(10, "residual", keep="all").to_csv(OUTPUT_DIR / f"residual_examples_{predictor.replace('/', '_')}.csv", index=False)
    figure, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].scatter(x, y, alpha=0.25, s=15)
    axes[0].plot(grid, means, color="crimson")
    axes[0].fill_between(grid, means - mean_margin, means + mean_margin, color="orange", alpha=0.3, label="95% mean CI")
    axes[0].fill_between(grid, means - prediction_margin, means + prediction_margin, color="steelblue", alpha=0.15, label="95% prediction interval")
    axes[0].set_title(f"{predictor}: fitted line and intervals")
    axes[0].set_xlabel(predictor)
    axes[0].set_ylabel(target_name)
    axes[0].legend()
    axes[1].scatter(result["fitted"], result["residuals"], alpha=0.25, s=15)
    axes[1].axhline(0, color="crimson")
    axes[1].set_title(f"{predictor}: residuals versus fitted")
    axes[1].set_xlabel("Fitted SalePrice")
    axes[1].set_ylabel("Residual")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"fitted_intervals_residuals_{predictor.replace('/', '_')}.png", dpi=120)
    plt.show()
    plt.close(figure)

interval_df = pd.DataFrame(interval_rows)
interval_df.to_csv(OUTPUT_DIR / "fitted_and_prediction_intervals.csv", index=False)
display(interval_df.groupby("predictor").head(2))
'''
    ),
    md(
        """
        ## Analysis 4: Scikit-Learn Pipeline Verification

        Fit the reusable scikit-learn pipeline for each single numeric predictor. The pipeline keeps preprocessing and estimation together while this notebook retains the explicit OLS calculations for interpretation.
        """
    ),
    py(
        r'''
for predictor, result in fits.items():
    complete = df[[predictor, target_name]].dropna()
    pipeline = linear_regression_pipeline([predictor], [])
    pipeline.fit(complete[[predictor]], complete[target_name])
    predictions = pipeline.predict(complete[[predictor]])
    pipeline_rows.append({
        "predictor": predictor,
        "manual_pipeline_max_absolute_difference": float(np.max(np.abs(predictions - result["fitted"]))),
        "pipeline_rmse": float(np.sqrt(np.mean((complete[target_name].to_numpy() - predictions) ** 2))),
    })
pipeline_df = pd.DataFrame(pipeline_rows)
pipeline_df.to_csv(OUTPUT_DIR / "pipeline_verification.csv", index=False)
display(pipeline_df)
assert pipeline_df["manual_pipeline_max_absolute_difference"].max() < 1e-6
'''
    ),
    md(
        """
        ## Analysis 5: Matrix and Geometric OLS Demonstration

        Verify the two-parameter OLS calculation using the design matrix, projection matrix, fitted values, and residual orthogonality. This is a mathematical demonstration on a selected Ames relationship, not a separate model-selection procedure.
        """
    ),
    py(
        r'''
example = fits["Gr Liv Area"]
design = example["design"]
projection = design @ np.linalg.inv(design.T @ design) @ design.T
projection_fitted = projection @ example["y"]
orthogonality = design.T @ example["residuals"]
matrix_report = pd.DataFrame([
    {"quantity": "max fitted-value difference", "value": np.max(np.abs(projection_fitted - example["fitted"]))},
    {"quantity": "intercept residual inner product", "value": orthogonality[0]},
    {"quantity": "predictor residual inner product", "value": orthogonality[1]},
    {"quantity": "design matrix columns", "value": design.shape[1]},
])
matrix_report.to_csv(OUTPUT_DIR / "ols_matrix_geometry_check.csv", index=False)
display(matrix_report)
'''
    ),
    md(
        """
        ## Analysis 6: Log-Target Diagnostic and Prediction Versus Inference

        Compare a log-`SalePrice` diagnostic view without replacing the stored target. The notebook distinguishes coefficient uncertainty and confidence intervals from individual-observation prediction intervals and from out-of-sample generalization.
        """
    ),
    py(
        r'''
log_rows = []
for predictor in predictors:
    complete = df[[predictor, target_name]].dropna()
    positive = complete[(complete[predictor] > 0) & (complete[target_name] > 0)]
    if len(positive) < 3:
        continue
    correlation = stats.pearsonr(np.log1p(positive[predictor]), np.log1p(positive[target_name]))
    log_rows.append({"predictor": predictor, "positive_pairs": len(positive), "log_pearson": correlation.statistic, "p_value": correlation.pvalue})
log_df = pd.DataFrame(log_rows)
log_df.to_csv(OUTPUT_DIR / "log_target_diagnostics.csv", index=False)
display(log_df)
print("Inference asks what the estimated relationship and uncertainty mean under the model.")
print("Prediction asks how accurately a procedure performs for new observations; training fit alone does not answer that question.")
print("Bias and variance are introduced conceptually here and assessed through validation in later phases.")
'''
    ),
    md(
        """
        ## Analysis 7: Completion Checks and Interpretation Boundary

        Confirm that every selected model has inference metrics, intervals, residual examples, pipeline verification, and matrix checks. No simple regression is declared final.
        """
    ),
    py(
        r'''
required_outputs = [
    "simple_regression_inference_metrics.csv",
    "fitted_and_prediction_intervals.csv",
    "pipeline_verification.csv",
    "ols_matrix_geometry_check.csv",
    "log_target_diagnostics.csv",
]
missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
assert not missing_outputs, missing_outputs
assert set(coefficient_df["predictor"]) == set(predictors)
assert pipeline_df["manual_pipeline_max_absolute_difference"].max() < 1e-6
print("Simple linear regression completion checks passed.")
print("Interpretation boundary: simple associations and OLS learning objectives only; no final model selection or causal conclusions.")
'''
    ),
]

notebook = nbf.v4.new_notebook(
    cells=cells,
    metadata={
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3"},
        "ames_housing": {"stage_id": "phase_3_simple_regression", "plan": "plan/03_simple_linear_regression.md"},
    },
)
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
