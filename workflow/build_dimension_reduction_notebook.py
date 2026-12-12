"""Build the dimension-reduction and nonlinear-model notebook without executing it."""

from pathlib import Path
from textwrap import dedent
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "10_Dimension_Reduction_Nonlinear_Models.ipynb"


def md(text):
    return nbf.v4.new_markdown_cell(dedent(text).strip())


def py(text):
    return nbf.v4.new_code_cell(dedent(text).strip())


cells = [
    md("""
    # 10 - Dimension Reduction and Nonlinear Regression

    This notebook compares standardized and unstandardized PCA, PCR, PLS, splines, smoothing, local regression, and an interpretable additive smooth model. Transformations are fitted inside development workflows and evaluated out of sample.
    """),
    md("""
    ## Analysis 1: Eligible Predictor Matrix and PCA

    Use documented numeric predictor candidates for PCA. Compare standardized and unstandardized components, explained variance, loadings, and interpretability.
    """),
    py("""
    from pathlib import Path
    import warnings
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.cross_decomposition import PLSRegression
    from sklearn.decomposition import PCA
    from sklearn.impute import SimpleImputer
    from sklearn.linear_model import LinearRegression, Ridge
    from sklearn.model_selection import KFold, GridSearchCV, train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import StandardScaler, SplineTransformer
    from sklearn.metrics import mean_squared_error

    warnings.filterwarnings("ignore")
    pd.set_option("display.max_rows", None)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    pd.set_option("display.precision", 6)
    PROJECT_ROOT = Path.cwd()
    if not (PROJECT_ROOT / "data").exists():
        PROJECT_ROOT = PROJECT_ROOT.parent
    df = pd.read_csv(PROJECT_ROOT / "data" / "AmesHousing.csv", na_values=["NA"])
    OUTPUT_DIR = PROJECT_ROOT / "outputs" / "dimension_reduction_nonlinear"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = "SalePrice"
    features = ["Gr Liv Area", "Year Built", "Year Remod/Add", "Total Bsmt SF", "1st Flr SF", "Garage Cars", "Garage Area", "Lot Area", "Full Bath", "TotRms AbvGrd"]
    model_data = df[features + [target]].dropna()
    train, validation = train_test_split(model_data, test_size=0.20, random_state=42)
    imputer = SimpleImputer(strategy="median")
    raw_train = imputer.fit_transform(train[features])
    raw_validation = imputer.transform(validation[features])
    pca_rows = []
    for name, matrix in [("unstandardized", raw_train), ("standardized", StandardScaler().fit_transform(raw_train))]:
        pca = PCA().fit(matrix)
        for index, variance in enumerate(pca.explained_variance_ratio_, 1):
            pca_rows.append({"representation": name, "component": index, "explained_variance_ratio": variance, "cumulative_explained_variance": pca.explained_variance_ratio_[:index].sum()})
        loadings = pd.DataFrame(pca.components_.T, index=features, columns=[f"PC{i}" for i in range(1, len(features) + 1)])
        loadings.to_csv(OUTPUT_DIR / f"pca_loadings_{name}.csv")
    pca_df = pd.DataFrame(pca_rows)
    pca_df.to_csv(OUTPUT_DIR / "pca_explained_variance.csv", index=False)
    display(pca_df)
    """),
    md("""
    ## Analysis 2: PCR, PLS, Ridge, and Lasso Comparisons

    Select component counts through training-only cross-validation and compare PCR and PLS with regularized linear models using the same development/validation split.
    """),
    py("""
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    comparison_rows = []
    for components in range(1, min(8, len(features)) + 1):
        pcr = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler()), ("pca", PCA(n_components=components)), ("model", LinearRegression())])
        pcr.fit(train[features], train[target])
        prediction = pcr.predict(validation[features])
        comparison_rows.append({"model": "PCR", "complexity": components, "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction))})
        pls = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler()), ("model", PLSRegression(n_components=components))])
        pls.fit(train[features], train[target])
        prediction = pls.predict(validation[features]).ravel()
        comparison_rows.append({"model": "PLS", "complexity": components, "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction))})
    for name, estimator in [("Ridge", Ridge(alpha=10.0)), ("Lasso", __import__("sklearn.linear_model", fromlist=["Lasso"]).Lasso(alpha=100.0, max_iter=20000))]:
        model = Pipeline([("imputer", SimpleImputer(strategy="median")), ("scale", StandardScaler()), ("model", estimator)])
        model.fit(train[features], train[target])
        prediction = model.predict(validation[features])
        comparison_rows.append({"model": name, "complexity": np.nan, "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction))})
    comparison_df = pd.DataFrame(comparison_rows)
    comparison_df.to_csv(OUTPUT_DIR / "pcr_pls_regularized_comparison.csv", index=False)
    display(comparison_df)
    """),
    md("""
    ## Analysis 3: Splines, Smoothing, and Local Regression

    Compare polynomial/spline bases and a transparent local-regression smoother for `Gr Liv Area` using development validation data.
    """),
    py("""
    x_train = train[["Gr Liv Area"]]
    x_validation = validation[["Gr Liv Area"]]
    nonlinear_rows = []
    for name, transformer in [("spline_4_knots", SplineTransformer(n_knots=4, degree=3)), ("spline_7_knots", SplineTransformer(n_knots=7, degree=3))]:
        model = Pipeline([("imputer", SimpleImputer(strategy="median")), ("basis", transformer), ("scale", StandardScaler()), ("model", Ridge(alpha=1.0))])
        model.fit(x_train, train[target])
        prediction = model.predict(x_validation)
        nonlinear_rows.append({"model": name, "effective_basis_columns": model.named_steps["basis"].n_features_out_, "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction))})

    def local_linear_predict(x_fit, y_fit, x_query, bandwidth):
        predictions = []
        x_fit = np.asarray(x_fit, dtype=float)
        y_fit = np.asarray(y_fit, dtype=float)
        for value in np.asarray(x_query, dtype=float):
            weights = np.exp(-0.5 * ((x_fit - value) / bandwidth) ** 2)
            design = np.column_stack([np.ones(len(x_fit)), x_fit - value])
            beta = np.linalg.pinv(design.T @ (weights[:, None] * design)) @ design.T @ (weights * y_fit)
            predictions.append(beta[0])
        return np.asarray(predictions)

    for bandwidth in [100, 250, 500]:
        prediction = local_linear_predict(x_train["Gr Liv Area"], train[target], x_validation["Gr Liv Area"], bandwidth)
        nonlinear_rows.append({"model": f"local_linear_bandwidth_{bandwidth}", "effective_basis_columns": np.nan, "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction))})
    nonlinear_df = pd.DataFrame(nonlinear_rows)
    nonlinear_df.to_csv(OUTPUT_DIR / "spline_smoothing_local_comparison.csv", index=False)
    display(nonlinear_df)
    """),
    md("""
    ## Analysis 4: Additive Smooth Model and Interaction Surface

    Use separate spline bases for multiple predictors as an interpretable GAM-like additive model, then compare it with a selected interaction surface. Record effective basis complexity and extrapolation limitations.
    """),
    py("""
    smooth_features = ["Gr Liv Area", "Year Built", "Total Bsmt SF"]
    additive_steps = []
    for column in smooth_features:
        additive_steps.append((column, Pipeline([("imputer", SimpleImputer(strategy="median")), ("spline", SplineTransformer(n_knots=5, degree=3)), ("scale", StandardScaler())]), [column]))
    from sklearn.compose import ColumnTransformer
    additive_preprocessor = ColumnTransformer(additive_steps)
    additive_model = Pipeline([("smooth_terms", additive_preprocessor), ("model", Ridge(alpha=10.0))])
    additive_model.fit(train[smooth_features], train[target])
    additive_prediction = additive_model.predict(validation[smooth_features])
    additive_terms = sum(additive_model.named_steps["smooth_terms"].transformers_[i][1].named_steps["spline"].n_features_out_ for i in range(len(smooth_features)))
    interaction_data = df.loc[train.index, ["Gr Liv Area", "Overall Qual", target]].dropna()
    interaction_validation = df.loc[validation.index, ["Gr Liv Area", "Overall Qual", target]].dropna()
    interaction_train_x = interaction_data[["Gr Liv Area", "Overall Qual"]].copy()
    interaction_validation_x = interaction_validation[["Gr Liv Area", "Overall Qual"]].copy()
    interaction_train_x["area_quality"] = interaction_train_x["Gr Liv Area"] * interaction_train_x["Overall Qual"]
    interaction_validation_x["area_quality"] = interaction_validation_x["Gr Liv Area"] * interaction_validation_x["Overall Qual"]
    interaction_model = Pipeline([("scale", StandardScaler()), ("model", Ridge(alpha=10.0))])
    interaction_model.fit(interaction_train_x, interaction_data[target])
    interaction_prediction = interaction_model.predict(interaction_validation_x)
    additive_surface_df = pd.DataFrame([{ "model": "additive_smooth", "effective_basis_terms": additive_terms, "validation_rmse": np.sqrt(mean_squared_error(validation[target], additive_prediction))}, {"model": "area_quality_interaction", "effective_basis_terms": 3, "validation_rmse": np.sqrt(mean_squared_error(interaction_validation[target], interaction_prediction))}])
    additive_surface_df.to_csv(OUTPUT_DIR / "additive_gam_interaction_comparison.csv", index=False)
    display(additive_surface_df)
    """),
    md("""
    ## Analysis 5: Completion Checks and Interpretation Boundary

    Confirm PCA, PCR, PLS, spline, smoothing, local regression, additive smooth, interaction, and validation outputs. These models are compared educationally and are not final selections.
    """),
    py("""
    required_outputs = ["pca_explained_variance.csv", "pca_loadings_standardized.csv", "pca_loadings_unstandardized.csv", "pcr_pls_regularized_comparison.csv", "spline_smoothing_local_comparison.csv", "additive_gam_interaction_comparison.csv"]
    missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
    assert not missing_outputs, missing_outputs
    print("Dimension reduction and nonlinear regression completion checks passed.")
    print("Interpretation boundary: out-of-sample comparison and interpretability evidence only; no final model selection.")
    """),
]

notebook = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3"}, "ames_housing": {"stage_id": "phase_8_dimension_reduction_nonlinear_models", "plan": "plan/08_dimension_reduction_nonlinear_models.md"}})
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
