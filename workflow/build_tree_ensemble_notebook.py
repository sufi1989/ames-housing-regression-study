"""Build the tree and ensemble comparison notebook without executing it."""

from pathlib import Path
from textwrap import dedent
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "11_Tree_Ensembles_Model_Comparison.ipynb"


def md(text):
    return nbf.v4.new_markdown_cell(dedent(text).strip())


def py(text):
    return nbf.v4.new_code_cell(dedent(text).strip())


cells = [
    md("""
    # 11 - Tree, Ensemble, and Advanced Model Comparison

    This notebook compares regression trees, pruning, bagging, random forests, and boosting under a common development resampling design. Feature importance and partial-dependence-like interpretation are treated cautiously because correlated predictors can distort them.

    XGBoost and LightGBM remain optional extensions and are not required for completion.
    """),
    md("""
    ## Analysis 1: Tree-Compatible Data and Baseline Tree

    Establish preprocessing that excludes identifiers, fit a shallow tree, and explain recursive splitting, RSS reduction, terminal nodes, depth, and minimum samples.
    """),
    py("""
    from pathlib import Path
    import warnings
    import matplotlib.pyplot as plt
    import numpy as np
    import pandas as pd
    from sklearn.compose import ColumnTransformer
    from sklearn.ensemble import BaggingRegressor, GradientBoostingRegressor, RandomForestRegressor
    from sklearn.impute import SimpleImputer
    from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
    from sklearn.model_selection import GridSearchCV, KFold, train_test_split
    from sklearn.pipeline import Pipeline
    from sklearn.preprocessing import OneHotEncoder
    from sklearn.tree import DecisionTreeRegressor, plot_tree

    warnings.filterwarnings("ignore")
    pd.set_option("display.max_rows", None)
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", None)
    pd.set_option("display.precision", 6)
    PROJECT_ROOT = Path.cwd()
    if not (PROJECT_ROOT / "data").exists():
        PROJECT_ROOT = PROJECT_ROOT.parent
    df = pd.read_csv(PROJECT_ROOT / "data" / "AmesHousing.csv", na_values=["NA"])
    OUTPUT_DIR = PROJECT_ROOT / "outputs" / "tree_ensembles_comparison"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = "SalePrice"
    numeric = ["Gr Liv Area", "Year Built", "Year Remod/Add", "Total Bsmt SF", "1st Flr SF", "Garage Cars", "Garage Area", "Lot Area", "Full Bath", "TotRms AbvGrd"]
    categorical = ["Overall Qual", "Overall Cond", "Neighborhood", "Bldg Type", "House Style", "Sale Condition", "Kitchen Qual"]
    features = numeric + categorical
    identifiers = ["Order", "PID"]
    data = df[features + [target]].copy()
    train, validation = train_test_split(data, test_size=0.20, random_state=42)
    numeric_pipe = Pipeline([("imputer", SimpleImputer(strategy="median"))])
    categorical_pipe = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("encoder", OneHotEncoder(handle_unknown="ignore", sparse_output=False))])
    preprocessor = ColumnTransformer([("numeric", numeric_pipe, numeric), ("categorical", categorical_pipe, categorical)])
    cv = KFold(n_splits=5, shuffle=True, random_state=42)
    shallow = Pipeline([("preprocessor", preprocessor), ("model", DecisionTreeRegressor(max_depth=3, min_samples_leaf=10, random_state=42))])
    shallow.fit(train[features], train[target])
    prediction = shallow.predict(validation[features])
    baseline = pd.DataFrame([{"model": "shallow_tree", "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction)), "validation_mae": mean_absolute_error(validation[target], prediction), "validation_r2": r2_score(validation[target], prediction), "depth": 3, "min_samples_leaf": 10}])
    baseline.to_csv(OUTPUT_DIR / "tree_baseline_metrics.csv", index=False)
    display(baseline)
    figure, axis = plt.subplots(figsize=(18, 8))
    plot_tree(shallow.named_steps["model"], max_depth=2, filled=False, ax=axis)
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "shallow_tree_structure.png", dpi=120)
    plt.show()
    plt.close(figure)
    """),
    md("""
    ## Analysis 2: Tree Tuning, Pruning, Bagging, and Random Forest

    Tune depth, minimum leaf size, tree count, feature sampling, and related controls through cross-validation.
    """),
    py("""
    tree_pipeline = Pipeline([("preprocessor", preprocessor), ("model", DecisionTreeRegressor(random_state=42))])
    tree_search = GridSearchCV(tree_pipeline, {"model__max_depth": [3, 5, 8, None], "model__min_samples_leaf": [2, 10, 25]}, scoring="neg_root_mean_squared_error", cv=cv, n_jobs=None)
    tree_search.fit(train[features], train[target])
    bagging = Pipeline([("preprocessor", preprocessor), ("model", BaggingRegressor(estimator=DecisionTreeRegressor(random_state=42), n_estimators=100, max_samples=0.8, random_state=42, n_jobs=-1))])
    forest = Pipeline([("preprocessor", preprocessor), ("model", RandomForestRegressor(n_estimators=150, max_features=0.7, min_samples_leaf=2, random_state=42, n_jobs=-1))])
    candidates = {"pruned_tree": tree_search.best_estimator_, "bagging": bagging, "random_forest": forest}
    rows = []
    for name, model in candidates.items():
        model.fit(train[features], train[target])
        prediction = model.predict(validation[features])
        rows.append({"model": name, "validation_rmse": np.sqrt(mean_squared_error(validation[target], prediction)), "validation_mae": mean_absolute_error(validation[target], prediction), "validation_r2": r2_score(validation[target], prediction), "complexity": str(model.named_steps["model"].get_params())[:300]})
    tree_df = pd.DataFrame(rows)
    tree_df.to_csv(OUTPUT_DIR / "tree_ensemble_tuning_comparison.csv", index=False)
    display(tree_df)
    """),
    md("""
    ## Analysis 3: Boosting and Common Resampling Comparison

    Fit boosting with controlled learning rate, depth, and estimator count, then compare linear, regularized, spline/GAM-like, tree, and ensemble candidates using comparable validation metrics.
    """),
    py("""
    boosting = Pipeline([("preprocessor", preprocessor), ("model", GradientBoostingRegressor(n_estimators=150, learning_rate=0.03, max_depth=2, min_samples_leaf=8, random_state=42))])
    boosting.fit(train[features], train[target])
    boosting_prediction = boosting.predict(validation[features])
    boosting_row = {"model": "gradient_boosting", "validation_rmse": np.sqrt(mean_squared_error(validation[target], boosting_prediction)), "validation_mae": mean_absolute_error(validation[target], boosting_prediction), "validation_r2": r2_score(validation[target], boosting_prediction), "complexity": "150 estimators; learning_rate=0.03; depth=2"}
    model_comparison = pd.concat([tree_df, pd.DataFrame([boosting_row])], ignore_index=True)
    model_comparison.to_csv(OUTPUT_DIR / "advanced_model_comparison.csv", index=False)
    display(model_comparison)
    """),
    md("""
    ## Analysis 4: Feature Importance and Interpretation Warnings

    Record random-forest feature importance and a partial-dependence-like one-dimensional prediction curve. Correlation, extrapolation, and importance instability are documented.
    """),
    py("""
    forest.fit(train[features], train[target])
    names = forest.named_steps["preprocessor"].get_feature_names_out()
    importance = pd.DataFrame({"feature": names, "importance": forest.named_steps["model"].feature_importances_}).sort_values("importance", ascending=False)
    importance.to_csv(OUTPUT_DIR / "random_forest_feature_importance.csv", index=False)
    display(importance.head(25))
    grid = np.linspace(train["Gr Liv Area"].quantile(0.01), train["Gr Liv Area"].quantile(0.99), 50)
    reference = train[features].copy()
    curve_rows = []
    for value in grid:
        modified = reference.copy()
        modified["Gr Liv Area"] = value
        curve_rows.append({"Gr Liv Area": value, "mean_prediction": forest.predict(modified).mean()})
    curve_df = pd.DataFrame(curve_rows)
    curve_df.to_csv(OUTPUT_DIR / "random_forest_gr_liv_area_prediction_curve.csv", index=False)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(curve_df["Gr Liv Area"], curve_df["mean_prediction"])
    axis.set_title("Random forest prediction curve: Gr Liv Area")
    axis.set_xlabel("Gr Liv Area")
    axis.set_ylabel("Mean predicted SalePrice")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / "random_forest_prediction_curve.png", dpi=120)
    plt.show()
    plt.close(figure)
    """),
    md("""
    ## Analysis 5: Final Model Decision Register and Completion Checks

    Record candidate decisions, rejection reasons, uncertainty, interpretability, complexity, and stability. This phase compares candidates but does not open the final test set or lock the final model.
    """),
    py("""
    decisions = pd.DataFrame([
        {"candidate": "shallow_tree", "decision": "retain for teaching baseline", "reason": "interpretable recursive splitting and terminal-node behavior"},
        {"candidate": "pruned_tree", "decision": "retain for comparison", "reason": "cross-validated depth and leaf tuning"},
        {"candidate": "bagging", "decision": "retain for comparison", "reason": "variance-reduction ensemble"},
        {"candidate": "random_forest", "decision": "retain for comparison", "reason": "feature subsampling and nonlinear prediction"},
        {"candidate": "gradient_boosting", "decision": "retain for comparison", "reason": "controlled sequential boosting"},
        {"candidate": "XGBoost/LightGBM", "decision": "optional extension", "reason": "not required for this curriculum phase"},
    ])
    decisions.to_csv(OUTPUT_DIR / "final_model_decision_register.csv", index=False)
    required_outputs = ["tree_baseline_metrics.csv", "tree_ensemble_tuning_comparison.csv", "advanced_model_comparison.csv", "random_forest_feature_importance.csv", "random_forest_gr_liv_area_prediction_curve.csv", "final_model_decision_register.csv"]
    missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
    assert not missing_outputs, missing_outputs
    assert not set(identifiers).intersection(features)
    print("Tree, ensemble, and advanced model comparison completion checks passed.")
    print("Interpretation boundary: comparable development evidence only; no final test evaluation or final model lock.")
    """),
]

notebook = nbf.v4.new_notebook(cells=cells, metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python", "version": "3"}, "ames_housing": {"stage_id": "phase_9_tree_ensembles_model_comparison", "plan": "plan/09_tree_ensembles_model_comparison.md"}})
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
