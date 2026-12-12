"""Build the model-assessment and regularization notebook without executing it."""

from pathlib import Path
from textwrap import dedent
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "09_Model_Assessment_Selection_Regularization.ipynb"


def md(text):
    return nbf.v4.new_markdown_cell(dedent(text).strip())


def py(text):
    return nbf.v4.new_code_cell(dedent(text).strip())


cells = [
    md("""
    # 09 - Model Assessment, Selection, and Regularization

    This notebook establishes a leakage-safe development evaluation protocol, compares baseline and educational selection procedures, and evaluates Ridge, Lasso, and Elastic Net regularization. The final test set remains untouched and no final model is locked here.
    """),
    md("""
    ## Analysis 1: Split and Resampling Design

    Define development data, cross-validation, metrics, and the untouched final-test boundary before tuning.
    """),
    py("""
    from pathlib import Path
    import warnings
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.linear_model import ElasticNet, Lasso, LinearRegression, Ridge
    from sklearn.model_selection import GridSearchCV, KFold, cross_validate, train_test_split
    from src.data_loading import load_housing_data
    from src.evaluation import regression_metrics
    from src.modeling import build_regression_pipeline

    warnings.filterwarnings("ignore")
    pd.set_option("display.max_rows", None)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    pd.set_option("display.precision", 6)
    PROJECT_ROOT = Path.cwd()
    if not (PROJECT_ROOT / "data").exists():
        PROJECT_ROOT = PROJECT_ROOT.parent
    df = load_housing_data(PROJECT_ROOT / "data" / "AmesHousing.csv")
    OUTPUT_DIR = PROJECT_ROOT / "outputs" / "model_assessment_regularization"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = "SalePrice"
    numeric = ["Gr Liv Area", "Year Built", "Year Remod/Add", "Total Bsmt SF", "1st Flr SF", "Garage Cars", "Garage Area", "Lot Area", "Full Bath", "TotRms AbvGrd"]
    categorical = ["Overall Qual", "Overall Cond", "Neighborhood", "Bldg Type", "House Style", "Sale Condition", "Kitchen Qual"]
    features = numeric + categorical
    development, final_test = train_test_split(df[features + [target]], test_size=0.20, random_state=42)
    X_development = development[features]
    y_development = development[target]
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    scoring = {"rmse": "neg_root_mean_squared_error", "mae": "neg_mean_absolute_error", "r2": "r2"}
    split_report = pd.DataFrame([{"development_rows": len(development), "final_test_rows": len(final_test), "cv_folds": 5, "random_seed": 42, "final_test_used": False}])
    split_report.to_csv(OUTPUT_DIR / "split_resampling_specification.csv", index=False)
    display(split_report)
    """),
    md("""
    ## Analysis 2: Baseline, Selection Procedures, and Cross-Validation

    Establish a plain baseline and demonstrate constrained forward/backward educational selection on numeric candidates. Compare by cross-validation rather than training error.
    """),
    py("""
    def cv_summary(name, estimator, X=X_development, y=y_development):
        result = cross_validate(estimator, X, y, cv=cv, scoring=scoring, n_jobs=None, return_train_score=True)
        return {"model": name, "cv_rmse_mean": -result["test_rmse"].mean(), "cv_rmse_std": result["test_rmse"].std(ddof=1), "cv_mae_mean": -result["test_mae"].mean(), "cv_mae_std": result["test_mae"].std(ddof=1), "cv_r2_mean": result["test_r2"].mean(), "train_rmse_mean": -result["train_rmse"].mean()}

    baseline = build_regression_pipeline(numeric, categorical, LinearRegression(), scale_numeric=False)
    comparison_rows = [cv_summary("plain_multiple_linear_baseline", baseline)]
    selected_numeric = []
    remaining = list(numeric)
    for step in range(1, min(5, len(numeric)) + 1):
        candidates = []
        for candidate in remaining:
            columns = selected_numeric + [candidate]
            candidate_model = build_regression_pipeline(columns, [], LinearRegression(), scale_numeric=False)
            candidates.append((cv_summary(f"forward_step_{step}_{candidate}", candidate_model, X_development[columns], y_development)["cv_rmse_mean"], candidate))
        _, chosen = min(candidates)
        selected_numeric.append(chosen)
        remaining.remove(chosen)
        comparison_rows.append(cv_summary(f"forward_selected_{step}", build_regression_pipeline(selected_numeric, [], LinearRegression(), scale_numeric=False), X_development[selected_numeric], y_development))
    backward_columns = list(numeric)
    for step in range(1, min(5, len(numeric) - 1) + 1):
        candidates = []
        for candidate in backward_columns:
            columns = [column for column in backward_columns if column != candidate]
            candidates.append((cv_summary(f"backward_step_{step}_{candidate}", build_regression_pipeline(columns, [], LinearRegression(), scale_numeric=False), X_development[columns], y_development)["cv_rmse_mean"], candidate))
        _, removed = min(candidates)
        backward_columns.remove(removed)
    comparison_rows.append(cv_summary("backward_selected", build_regression_pipeline(backward_columns, [], LinearRegression(), scale_numeric=False), X_development[backward_columns], y_development))
    selection_df = pd.DataFrame(comparison_rows)
    selection_df.to_csv(OUTPUT_DIR / "baseline_selection_cross_validation.csv", index=False)
    display(selection_df)
    print("Selection methods are educational searches and are not final decisions.")
    """),
    md("""
    ## Analysis 3: Ridge, Lasso, Elastic Net, and Coefficient Paths

    Standardize and preprocess inside each fold. Tune regularization on development data only, report uncertainty, and inspect coefficient paths and selected-feature instability.
    """),
    py("""
    ridge_pipeline = build_regression_pipeline(numeric, categorical, Ridge(), scale_numeric=True)
    lasso_pipeline = build_regression_pipeline(numeric, categorical, Lasso(max_iter=20000), scale_numeric=True)
    elastic_pipeline = build_regression_pipeline(numeric, categorical, ElasticNet(max_iter=20000), scale_numeric=True)
    grids = {
        "ridge": (ridge_pipeline, {"model__alpha": np.logspace(-2, 3, 8)}),
        "lasso": (lasso_pipeline, {"model__alpha": np.logspace(-4, 1, 8)}),
        "elastic_net": (elastic_pipeline, {"model__alpha": np.logspace(-4, 1, 6), "model__l1_ratio": [0.2, 0.5, 0.8]}),
    }
    regularization_rows = []
    searches = {}
    for name, (estimator, params) in grids.items():
        search = GridSearchCV(estimator, params, scoring="neg_root_mean_squared_error", cv=cv, return_train_score=True, n_jobs=None)
        search.fit(X_development, y_development)
        searches[name] = search
        regularization_rows.append({"model": name, "best_cv_rmse": -search.best_score_, "best_params": str(search.best_params_), "candidate_count": len(search.cv_results_["mean_test_score"])})
    regularization_df = pd.DataFrame(regularization_rows)
    regularization_df.to_csv(OUTPUT_DIR / "regularization_tuning_summary.csv", index=False)
    display(regularization_df)
    path_rows = []
    for name, search in searches.items():
        model = search.best_estimator_.named_steps["model"]
        names = search.best_estimator_.named_steps["preprocessor"].get_feature_names_out()
        for feature, coefficient in zip(names, model.coef_):
            path_rows.append({"model": name, "feature": feature, "coefficient": coefficient, "nonzero": abs(coefficient) > 1e-10})
    paths_df = pd.DataFrame(path_rows)
    paths_df.to_csv(OUTPUT_DIR / "regularization_coefficient_paths.csv", index=False)
    display(paths_df.groupby("model")["nonzero"].sum().to_frame("nonzero_count"))
    """),
    md("""
    ## Analysis 4: Bootstrap Stability and Training Versus Generalization

    Use bootstrap development resamples to study performance variability and compare training behavior with cross-validation evidence.
    """),
    py("""
    rng = np.random.default_rng(42)
    bootstrap_rows = []
    for iteration in range(50):
        indices = rng.integers(0, len(X_development), len(X_development))
        sample_x = X_development.iloc[indices]
        sample_y = y_development.iloc[indices]
        model = searches["ridge"].best_estimator_
        model.fit(sample_x, sample_y)
        prediction = model.predict(X_development)
        bootstrap_rows.append({"iteration": iteration, "rmse_on_development": np.sqrt(np.mean((y_development - prediction) ** 2)), "mae_on_development": np.mean(np.abs(y_development - prediction))})
    bootstrap_df = pd.DataFrame(bootstrap_rows)
    bootstrap_df.to_csv(OUTPUT_DIR / "bootstrap_performance_stability.csv", index=False)
    stability_summary = pd.DataFrame([{ "metric": "rmse", "mean": bootstrap_df["rmse_on_development"].mean(), "std": bootstrap_df["rmse_on_development"].std(), "ci_low": bootstrap_df["rmse_on_development"].quantile(0.025), "ci_high": bootstrap_df["rmse_on_development"].quantile(0.975)}, {"metric": "mae", "mean": bootstrap_df["mae_on_development"].mean(), "std": bootstrap_df["mae_on_development"].std(), "ci_low": bootstrap_df["mae_on_development"].quantile(0.025), "ci_high": bootstrap_df["mae_on_development"].quantile(0.975)}])
    stability_summary.to_csv(OUTPUT_DIR / "bootstrap_stability_summary.csv", index=False)
    display(stability_summary)
    print("Training error is not generalization error; the final test set remains untouched.")
    """),
    md("""
    ## Analysis 5: Completion Checks and Interpretation Boundary

    Confirm the split design, baseline and selection comparisons, cross-validation, regularization, coefficient paths, bootstrap stability, and leakage controls.
    """),
    py("""
    required_outputs = ["split_resampling_specification.csv", "baseline_selection_cross_validation.csv", "regularization_tuning_summary.csv", "regularization_coefficient_paths.csv", "bootstrap_performance_stability.csv", "bootstrap_stability_summary.csv"]
    missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
    assert not missing_outputs, missing_outputs
    assert len(final_test) > 0
    print("Model assessment, selection, and regularization completion checks passed.")
    print("Interpretation boundary: development validation and stability evidence only; final test set remains untouched.")
    """),
]

notebook = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3"}, "ames_housing": {"stage_id": "phase_7_model_assessment_selection_regularization", "plan": "plan/07_model_assessment_selection_regularization.md"}})
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
