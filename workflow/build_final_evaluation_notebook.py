"""Build the final evaluation and reporting notebook without executing it."""

from pathlib import Path
from textwrap import dedent
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "12_Final_Evaluation_Reporting.ipynb"


def md(text):
    return nbf.v4.new_markdown_cell(dedent(text).strip())


def py(text):
    return nbf.v4.new_code_cell(dedent(text).strip())


cells = [
    md("""
    # 12 - Final Evaluation and Reporting

    This notebook performs the one-time final evaluation of a locked development procedure. The final test set is opened only after the model, preprocessing, features, hyperparameters, and evaluation protocol are recorded.

    This is the final predictive evaluation stage, not an invitation to retune against test results.
    """),
    md("""
    ## Analysis 1: Locked Final Model and Evaluation Protocol

    Record the selected procedure, development/test split, features, preprocessing, hyperparameters, metrics, and leakage rules before evaluating the final test set.
    """),
    py("""
    from pathlib import Path
    import warnings
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.compose import ColumnTransformer
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.impute import SimpleImputer
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    from sklearn.model_selection import KFold, cross_validate, train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import OneHotEncoder

    warnings.filterwarnings("ignore")
    pd.set_option("display.max_rows", None)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    pd.set_option("display.precision", 6)
    PROJECT_ROOT = Path.cwd()
    if not (PROJECT_ROOT / "data").exists():
        PROJECT_ROOT = PROJECT_ROOT.parent
    df = pd.read_csv(PROJECT_ROOT / "data" / "AmesHousing.csv", na_values=["NA"])
    OUTPUT_DIR = PROJECT_ROOT / "outputs" / "final_evaluation"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = "SalePrice"
    numeric = ["Gr Liv Area", "Year Built", "Year Remod/Add", "Total Bsmt SF", "1st Flr SF", "Garage Cars", "Garage Area", "Lot Area", "Full Bath", "TotRms AbvGrd"]
    categorical = ["Overall Qual", "Overall Cond", "Neighborhood", "Bldg Type", "House Style", "Sale Condition", "Kitchen Qual"]
    features = numeric + categorical
    identifiers = ["Order", "PID"]
    data = df[features + [target]].copy()
    development, final_test = train_test_split(data, test_size=0.20, random_state=42)
    numeric_pipe = Pipeline([("imputer", SimpleImputer(strategy="median"))])
    categorical_pipe = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))])
    preprocessor = ColumnTransformer([("numeric", numeric_pipe, numeric), ("categorical", categorical_pipe, categorical)])
    locked_model = Pipeline([("preprocessor", preprocessor), ("model", RandomForestRegressor(n_estimators=300, max_features=0.7, min_samples_leaf=2, random_state=42, n_jobs=-1))])
    locked_record = pd.DataFrame([{"model": "RandomForestRegressor", "features": ", ".join(features), "numeric_preprocessing": "median imputation", "categorical_preprocessing": "most-frequent imputation plus one-hot encoding", "n_estimators": 300, "max_features": 0.7, "min_samples_leaf": 2, "random_state": 42, "final_test_usage": "one evaluation after lock", "identifiers_excluded": ", ".join(identifiers)}])
    locked_record.to_csv(OUTPUT_DIR / "locked_final_model_record.csv", index=False)
    display(locked_record)
    """),
    md("""
    ## Analysis 2: Development Cross-Validation and One-Time Final Test Evaluation

    Refit the locked workflow on development data, summarize cross-validation uncertainty, and evaluate once on the untouched final test set.
    """),
    py("""
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    cv_result = cross_validate(locked_model, development[features], development[target], cv=cv, scoring={"rmse": "neg_root_mean_squared_error", "mae": "neg_mean_absolute_error", "r2": "r2"}, return_train_score=True)
    locked_model.fit(development[features], development[target])
    test_prediction = locked_model.predict(final_test[features])
    cv_metrics = pd.DataFrame([{"source": "development_cv", "rmse_mean": -cv_result["test_rmse"].mean(), "rmse_std": cv_result["test_rmse"].std(ddof=1), "mae_mean": -cv_result["test_mae"].mean(), "mae_std": cv_result["test_mae"].std(ddof=1), "r2_mean": cv_result["test_r2"].mean()}])
    test_metrics = pd.DataFrame([{"source": "final_test_once", "rmse": np.sqrt(mean_squared_error(final_test[target], test_prediction)), "mae": mean_absolute_error(final_test[target], test_prediction), "r2": r2_score(final_test[target], test_prediction), "n": len(final_test)}])
    cv_metrics.to_csv(OUTPUT_DIR / "development_cross_validation_metrics.csv", index=False)
    test_metrics.to_csv(OUTPUT_DIR / "final_test_metrics.csv", index=False)
    display(cv_metrics)
    display(test_metrics)
    """),
    md("""
    ## Analysis 3: Final Test Error Analysis

    Inspect largest absolute and relative errors and residual behavior without retuning the model.
    """),
    py("""
    errors = final_test[[target] + ["Neighborhood", "Overall Qual", "Sale Condition"]].copy()
    errors["prediction"] = test_prediction
    errors["error"] = errors[target] - errors["prediction"]
    errors["absolute_error"] = errors["error"].abs()
    errors["relative_absolute_error"] = errors["absolute_error"] / errors[target].replace(0, np.nan)
    errors["price_quartile"] = pd.qcut(errors[target], 4, labels=["Q1", "Q2", "Q3", "Q4"])
    errors.to_csv(OUTPUT_DIR / "final_test_predictions_and_errors.csv", index=False)
    display(errors.nlargest(25, "absolute_error"))
    figure, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].scatter(final_test[target], test_prediction, alpha=0.3, s=16)
    limits = [min(final_test[target].min(), test_prediction.min()), max(final_test[target].max(), test_prediction.max())]
    axes[0].plot(limits, limits, color="crimson")
    axes[0].set_xlabel("Observed SalePrice")
    axes[0].set_ylabel("Predicted SalePrice")
    axes[0].set_title("Final test observed versus predicted")
    axes[1].scatter(test_prediction, errors["error"], alpha=0.3, s=16)
    axes[1].axhline(0, color="crimson")
    axes[1].set_xlabel("Predicted SalePrice")
    axes[1].set_ylabel("Error")
    axes[1].set_title("Final test residuals")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "final_test_error_plots.png", dpi=120)
    plt.show()
    plt.close(figure)
    """),
    md("""
    ## Analysis 4: Segmented Error Performance

    Report error metrics by pre-specified price range, neighborhood, quality, sale condition, sale year, and missingness-related availability where available.
    """),
    py("""
    segment_rows = []
    segments = {"price_quartile": errors["price_quartile"], "Neighborhood": final_test["Neighborhood"], "Overall Qual": final_test["Overall Qual"], "Sale Condition": final_test["Sale Condition"], "Yr Sold": df.loc[final_test.index, "Yr Sold"]}
    for segment_name, values in segments.items():
        segment_frame = errors.copy()
        segment_frame["segment"] = values.to_numpy()
        for label, group in segment_frame.groupby("segment", dropna=False):
            if len(group) < 5:
                continue
            segment_rows.append({"segment_variable": segment_name, "segment": label, "n": len(group), "rmse": np.sqrt(np.mean(group["error"] ** 2)), "mae": np.mean(group["absolute_error"]), "mean_error": group["error"].mean()})
    segment_df = pd.DataFrame(segment_rows)
    segment_df.to_csv(OUTPUT_DIR / "segmented_error_performance.csv", index=False)
    display(segment_df)
    """),
    md("""
    ## Analysis 5: Statistical and Predictive Conclusions

    Separate statistical interpretation from predictive performance and document reproducibility, limitations, provenance, and the one-time test boundary.
    """),
    py("""
    conclusions = pd.DataFrame([
        {"track": "predictive", "statement": "The locked Random Forest procedure has the reported development cross-validation and one-time final-test performance.", "evidence": "final_test_metrics.csv and development_cross_validation_metrics.csv"},
        {"track": "statistical", "statement": "This final predictive evaluation does not establish causal effects of housing attributes.", "evidence": "observational design and prior inference limitations"},
        {"track": "generalization", "statement": "Generalization is limited to the documented Ames, Iowa data context and the final-test sampling design.", "evidence": "locked model record and project provenance"},
    ])
    conclusions.to_csv(OUTPUT_DIR / "statistical_and_predictive_conclusions.csv", index=False)
    reproducibility = pd.DataFrame([
        {"check": "data path and loading rule", "status": "documented"},
        {"check": "features and identifiers", "status": "documented"},
        {"check": "preprocessing and hyperparameters", "status": "locked and documented"},
        {"check": "random seed and split", "status": "documented"},
        {"check": "final test opened once", "status": "yes"},
        {"check": "limitations and provenance", "status": "documented"},
    ])
    reproducibility.to_csv(OUTPUT_DIR / "reproducibility_limitations_checklist.csv", index=False)
    display(conclusions)
    display(reproducibility)
    """),
    md("""
    ## Analysis 6: Completion Checks and Final Boundary

    Confirm that the locked model record, one-time test metrics, error analysis, segment report, CV comparison, conclusions, and reproducibility checklist exist. No further model tuning is permitted against the final test results.
    """),
    py("""
    required_outputs = ["locked_final_model_record.csv", "development_cross_validation_metrics.csv", "final_test_metrics.csv", "final_test_predictions_and_errors.csv", "segmented_error_performance.csv", "statistical_and_predictive_conclusions.csv", "reproducibility_limitations_checklist.csv"]
    missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
    assert not missing_outputs, missing_outputs
    assert len(final_test) > 0
    print("Final evaluation and reporting completion checks passed.")
    print("The final test set was evaluated once and must not be used for further tuning.")
    """),
]

notebook = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3"}, "ames_housing": {"stage_id": "phase_10_final_evaluation_reporting", "plan": "plan/10_final_evaluation_reporting.md"}})
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
