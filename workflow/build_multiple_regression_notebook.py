"""Build the multiple-regression and ANOVA notebook without executing it."""

from pathlib import Path
from textwrap import dedent
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "06_Multiple_Regression_ANOVA.ipynb"


def md(text):
    return nbf.v4.new_markdown_cell(dedent(text).strip())


def py(text):
    return nbf.v4.new_code_cell(dedent(text).strip())


cells = [
    md("""
    # 06 - Multiple Regression and ANOVA

    This notebook uses a mixed-type scikit-learn pipeline, an explicit indicator design matrix, partial-effect comparisons, one-way ANOVA equivalence, and a quality-by-neighborhood interaction. Coefficients are conditional associations, not causal effects.
    """),
    md("""
    ## Analysis 1: Modeling Specification and Design Matrix

    Define variables, reference-category treatment, missing-value handling, and identifier exclusion.
    """),
    py("""
    from pathlib import Path
    import warnings
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from scipy import stats
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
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
    df = pd.read_csv(PROJECT_ROOT / "data" / "AmesHousing.csv", na_values=["NA"])
    OUTPUT_DIR = PROJECT_ROOT / "outputs" / "multiple_regression_anova"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = "SalePrice"
    numeric_features = ["Gr Liv Area", "Year Built", "Total Bsmt SF", "Garage Cars", "Garage Area"]
    categorical_features = ["Overall Qual", "Overall Cond", "Neighborhood", "Bldg Type", "House Style", "Sale Condition"]
    features = numeric_features + categorical_features
    identifiers = ["Order", "PID"]
    assert all(column in df.columns for column in features + identifiers + [target])
    assert not set(identifiers).intersection(features)
    specification = pd.DataFrame([{"variable": c, "representation": "numeric" if c in numeric_features else "categorical with reference level", "missing_handling": "pipeline imputation"} for c in features])
    specification.to_csv(OUTPUT_DIR / "modeling_variable_specification.csv", index=False)
    display(specification)
    """),
    md("""
    ## Analysis 2: Additive Multiple Regression Pipeline

    Fit the mixed-type pipeline and compare training and validation performance without using a final test set.
    """),
    py("""
    X_train, X_validation, y_train, y_validation = train_test_split(df[features], df[target], test_size=0.20, random_state=42)
    pipeline = build_regression_pipeline(numeric_features, categorical_features, LinearRegression(), scale_numeric=False)
    pipeline.fit(X_train, y_train)
    train_predictions = pipeline.predict(X_train)
    validation_predictions = pipeline.predict(X_validation)
    performance = pd.DataFrame([{"split": "train", **regression_metrics(y_train, train_predictions)}, {"split": "validation", **regression_metrics(y_validation, validation_predictions)}])
    performance.to_csv(OUTPUT_DIR / "multiple_regression_train_validation_metrics.csv", index=False)
    display(performance)
    figure, axis = plt.subplots(figsize=(7, 6))
    axis.scatter(y_validation, validation_predictions, alpha=0.3, s=16)
    limits = [min(y_validation.min(), validation_predictions.min()), max(y_validation.max(), validation_predictions.max())]
    axis.plot(limits, limits, color="crimson")
    axis.set_xlabel("Observed SalePrice")
    axis.set_ylabel("Validation predicted SalePrice")
    axis.set_title("Additive pipeline validation predictions")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "multiple_regression_validation_predictions.png", dpi=120)
    plt.show()
    plt.close(figure)
    """),
    md("""
    ## Analysis 3: Explicit Additive OLS and Partial Effects

    Build an indicator design matrix with reference categories and calculate conditional coefficients, standard errors, t-statistics, and confidence intervals.
    """),
    py("""
    complete = df[features + [target]].dropna()
    design = pd.get_dummies(complete[features], columns=categorical_features, drop_first=True, dtype=float)
    design.insert(0, "intercept", 1.0)
    x_matrix = design.to_numpy(dtype=float)
    y_values = complete[target].to_numpy(dtype=float)
    beta, _, rank, _ = np.linalg.lstsq(x_matrix, y_values, rcond=None)
    fitted = x_matrix @ beta
    residual = y_values - fitted
    rss = float(np.sum(residual ** 2))
    residual_df = len(y_values) - rank
    standard_error = np.sqrt(np.diag((rss / residual_df) * np.linalg.pinv(x_matrix.T @ x_matrix)))
    t_values = beta / standard_error
    p_values = 2 * stats.t.sf(np.abs(t_values), residual_df)
    critical = stats.t.ppf(0.975, residual_df)
    coefficient_df = pd.DataFrame({"term": design.columns, "coefficient": beta, "standard_error": standard_error, "t_statistic": t_values, "p_value": p_values, "ci_low": beta - critical * standard_error, "ci_high": beta + critical * standard_error})
    coefficient_df.to_csv(OUTPUT_DIR / "multiple_regression_coefficients.csv", index=False)
    design.columns.to_series().rename("design_matrix_column").to_frame().to_csv(OUTPUT_DIR / "design_matrix_columns.csv", index=False)
    display(coefficient_df)
    marginal_rows = []
    for column in ["Gr Liv Area", "Year Built", "Total Bsmt SF", "Garage Area"]:
        pair = df[[column, target]].dropna()
        term = coefficient_df[coefficient_df["term"] == column]
        marginal_rows.append({"variable": column, "marginal_pearson": stats.pearsonr(pair[column], pair[target]).statistic, "partial_coefficient": term["coefficient"].iloc[0] if not term.empty else np.nan, "partial_p_value": term["p_value"].iloc[0] if not term.empty else np.nan})
    pd.DataFrame(marginal_rows).to_csv(OUTPUT_DIR / "marginal_vs_partial_effects.csv", index=False)
    print(f"Complete-case observations: {len(complete)}; design columns: {design.shape[1]}; rank: {rank}")
    """),
    md("""
    ## Analysis 4: One-Way ANOVA as Regression

    Compare the `Overall Qual` omnibus group test with its dummy-variable regression representation.
    """),
    py("""
    anova_frame = df[["Overall Qual", target]].dropna()
    groups = [group[target].to_numpy() for _, group in anova_frame.groupby("Overall Qual") if len(group) >= 5]
    anova_result = stats.f_oneway(*groups)
    grand_mean = anova_frame[target].mean()
    between = sum(len(group) * (group.mean() - grand_mean) ** 2 for group in groups)
    total = sum((anova_frame[target] - grand_mean) ** 2)
    anova_design = pd.get_dummies(anova_frame["Overall Qual"].astype(str), drop_first=True, dtype=float)
    anova_design.insert(0, "intercept", 1.0)
    anova_beta, _, anova_rank, _ = np.linalg.lstsq(anova_design.to_numpy(), anova_frame[target].to_numpy(), rcond=None)
    anova_fitted = anova_design.to_numpy() @ anova_beta
    anova_report = pd.DataFrame([{"factor": "Overall Qual", "groups": len(groups), "sample_size": len(anova_frame), "anova_f": anova_result.statistic, "anova_p": anova_result.pvalue, "eta_squared": between / total, "regression_rank": anova_rank, "regression_rss": np.sum((anova_frame[target].to_numpy() - anova_fitted) ** 2)}])
    anova_report.to_csv(OUTPUT_DIR / "one_way_anova_regression_equivalence.csv", index=False)
    display(anova_report)
    """),
    md("""
    ## Analysis 5: Two-Way ANOVA and Interaction

    Fit a quality-by-neighborhood interaction and compare additive versus interaction residual sums of squares with conditional plots.
    """),
    py("""
    interaction_frame = df[["Overall Qual", "Neighborhood", target]].dropna().copy()
    interaction_frame["quality_group"] = pd.cut(interaction_frame["Overall Qual"], bins=[0, 5, 7, 10], labels=["low", "middle", "high"])
    top_neighborhoods = interaction_frame["Neighborhood"].value_counts().head(8).index
    interaction_frame = interaction_frame[interaction_frame["Neighborhood"].isin(top_neighborhoods)].dropna()
    quality = pd.get_dummies(interaction_frame["quality_group"], prefix="quality", drop_first=True, dtype=float)
    neighborhood = pd.get_dummies(interaction_frame["Neighborhood"], prefix="neighborhood", drop_first=True, dtype=float)
    additive = pd.concat([pd.Series(1.0, index=interaction_frame.index, name="intercept"), quality, neighborhood], axis=1)
    interaction = additive.copy()
    for q in quality.columns:
        for n in neighborhood.columns:
            interaction[f"{q}:{n}"] = quality[q] * neighborhood[n]
    def fit_rss(design_frame):
        beta, _, rank, _ = np.linalg.lstsq(design_frame.to_numpy(), interaction_frame[target].to_numpy(), rcond=None)
        residual = interaction_frame[target].to_numpy() - design_frame.to_numpy() @ beta
        return float(np.sum(residual ** 2)), rank
    additive_rss, additive_rank = fit_rss(additive)
    interaction_rss, interaction_rank = fit_rss(interaction)
    extra = interaction_rank - additive_rank
    df_resid = len(interaction_frame) - interaction_rank
    f_stat = ((additive_rss - interaction_rss) / extra) / (interaction_rss / df_resid) if extra else np.nan
    report = pd.DataFrame([{"sample_size": len(interaction_frame), "neighborhood_levels": len(top_neighborhoods), "additive_rss": additive_rss, "interaction_rss": interaction_rss, "additive_rank": additive_rank, "interaction_rank": interaction_rank, "extra_terms": extra, "f_statistic": f_stat, "p_value": stats.f.sf(f_stat, extra, df_resid) if np.isfinite(f_stat) else np.nan}])
    report.to_csv(OUTPUT_DIR / "quality_neighborhood_interaction.csv", index=False)
    conditional = interaction_frame.groupby(["quality_group", "Neighborhood"])[target].agg(["count", "mean", "median"]).reset_index()
    conditional.to_csv(OUTPUT_DIR / "quality_neighborhood_conditional_summaries.csv", index=False)
    display(report)
    display(conditional)
    figure, axis = plt.subplots(figsize=(12, 6))
    for label, values in conditional.groupby("quality_group"):
        axis.plot(values["Neighborhood"], values["mean"], marker="o", label=str(label))
    axis.set_title("Conditional mean SalePrice by quality group and neighborhood")
    axis.tick_params(axis="x", rotation=60)
    axis.legend(title="Quality group")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "quality_neighborhood_interaction.png", dpi=120)
    plt.show()
    plt.close(figure)
    """),
    md("""
    ## Analysis 6: Completion Checks and Interpretation Boundary

    Confirm required design, pipeline, coefficient, ANOVA, partial-effect, and interaction outputs. No causal or final-model conclusion is made.
    """),
    py("""
    required_outputs = ["modeling_variable_specification.csv", "multiple_regression_train_validation_metrics.csv", "multiple_regression_coefficients.csv", "design_matrix_columns.csv", "marginal_vs_partial_effects.csv", "one_way_anova_regression_equivalence.csv", "quality_neighborhood_interaction.csv", "quality_neighborhood_conditional_summaries.csv"]
    missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
    assert not missing_outputs, missing_outputs
    assert not set(identifiers).intersection(features)
    print("Multiple regression and ANOVA completion checks passed.")
    print("Interpretation boundary: conditional associations and development performance only; no causal or final-model conclusions.")
    """),
]

notebook = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3"}, "ames_housing": {"stage_id": "phase_4_multiple_regression_anova", "plan": "plan/04_multiple_regression_anova.md"}})
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
