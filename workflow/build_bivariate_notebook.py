"""Build the planned bivariate-analysis notebook without executing it."""

from pathlib import Path

import nbformat as nbf


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_PATH = ROOT / "notebooks" / "03_Bivariate_EDA.ipynb"


def markdown(text: str):
    return nbf.v4.new_markdown_cell(text.strip())


def code(text: str):
    return nbf.v4.new_code_cell(text.strip())


cells = [
    markdown(
        """
        # 03 - Bivariate Analysis

        This notebook executes the bivariate analysis plan for the Ames Housing regression study. It examines documented predictor candidates against the continuous `SalePrice` target, predictor-predictor relationships, missingness relationships, and data-quality relationships.

        The raw analysis data are not imputed, removed, encoded, capped, or transformed. Log-scale views are diagnostics only. Associations are not interpreted as causal, and bivariate strength is not used as a final feature-selection rule.
        """
    ),
    markdown(
        """
        ## Analysis 1: Setup, Context, and Pair Definitions

        Load the dataset and documented schema from `project_context/analysis_context.md`. Predictor roles and measurement types come from the documented schema rather than storage dtype or column-name assumptions.
        """
    ),
    code(
        r'''
from pathlib import Path
import json
import re
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

warnings.filterwarnings("ignore")
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", None)
pd.set_option("display.precision", 6)
sns.set_theme(style="whitegrid")

PROJECT_ROOT = Path.cwd().parent
CONTEXT_PATH = PROJECT_ROOT / "project_context" / "analysis_context.md"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "bivariate"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def safe_name(value):
    return re.sub(r'[<>:\\"/\\\\|?*]', '_', str(value))


def markdown_fields(text):
    fields = {}
    for line in text.splitlines():
        if line.startswith("- **") and ":** " in line:
            key, value = line[2:].split(":** ", 1)
            fields[key.strip("*")] = value
    return fields


def parse_value(value):
    if value == "Not recorded":
        return None
    if value == "Yes":
        return True
    if value == "No":
        return False
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


context_text = CONTEXT_PATH.read_text(encoding="utf-8")
dataset_section = re.search(r"(?ms)^## dataset\n(.*?)(?=^## |\Z)", context_text).group(1)
dataset_values = {key: parse_value(value) for key, value in markdown_fields(dataset_section).items()}
schema_section = re.search(r"(?ms)^### schema\n(.*?)(?=^### |\Z)", dataset_section).group(1)
schema = []
for entry_text in re.split(r"(?m)^#### Entry \d+\s*$", schema_section)[1:]:
    item_text, *nested_text = entry_text.split("##### ", 1)
    item = {key: parse_value(value) for key, value in markdown_fields(item_text).items()}
    nested = nested_text[0] if nested_text else ""
    for list_key in ("documented_order", "observed_values"):
        list_match = re.search(rf"(?ms)^{list_key}\n(.*?)(?=^##### |\Z)", nested)
        if list_match:
            item[list_key] = [parse_value(value) for value in re.findall(r"^- (.*?)$", list_match.group(1), re.MULTILINE)]
    consistency_match = re.search(r"(?ms)^type_consistency\n(.*?)(?=^##### |\Z)", nested)
    if consistency_match:
        item["type_consistency"] = {
            key: parse_value(value)
            for key, value in markdown_fields(consistency_match.group(1)).items()
        }
    schema.append(item)

documented = {item["name"]: item for item in schema}
data_path = Path(dataset_values["local_file_path"])
df = pd.read_csv(data_path, na_values=["NA"])

assert df.shape == (dataset_values["rows"], dataset_values["columns"])
assert list(df.columns) == [item["name"] for item in schema]
assert set(documented) == set(df.columns)
assert "SalePrice" in df.columns

predictor_names = [name for name, item in documented.items() if item.get("role") == "predictor_candidate"]
numeric_predictors = [name for name in predictor_names if documented[name].get("data_type") == "numeric"]
categorical_predictors = [name for name in predictor_names if documented[name].get("data_type") == "categorical"]
ordinal_predictors = [name for name in categorical_predictors if documented[name].get("measurement_type") == "ordinal"]
identifier_names = [name for name, item in documented.items() if item.get("role") == "identifier"]

print(f"Dataset shape: {df.shape}")
print(f"Predictor candidates: {len(predictor_names)}")
print(f"Numeric predictors: {len(numeric_predictors)}")
print(f"Categorical predictors: {len(categorical_predictors)}")
print(f"Ordinal predictors: {len(ordinal_predictors)}")
print(f"Identifiers excluded from ordinary relationships: {identifier_names}")
'''
    ),
    markdown(
        """
        ## Analysis 2: Pair Inventory

        Create an inventory of target, numeric-numeric, categorical-categorical, and missingness-variable relationships. Complete-pair counts and excluded pairs are retained for every relationship.
        """
    ),
    code(
        r'''
pair_inventory = []


def add_pair(variable_a, variable_b, pair_type, statistic, visualization):
    complete = int(df[[variable_a, variable_b]].notna().all(axis=1).sum())
    pair_inventory.append(
        {
            "variable_a": variable_a,
            "variable_b": variable_b,
            "role_a": documented[variable_a].get("role", "missingness_variable"),
            "role_b": documented[variable_b].get("role", "missingness_variable"),
            "measurement_type_a": documented[variable_a].get("measurement_type"),
            "measurement_type_b": documented[variable_b].get("measurement_type"),
            "pair_type": pair_type,
            "complete_pairs": complete,
            "excluded_pairs_due_to_missingness": int(len(df) - complete),
            "planned_statistic": statistic,
            "planned_visualization": visualization,
        }
    )


for column in predictor_names:
    add_pair(column, "SalePrice", "numeric-target" if column in numeric_predictors else "categorical-target", "Pearson/Spearman" if column in numeric_predictors else "group summaries and omnibus test", "scatter/smooth" if column in numeric_predictors else "box plot")
for index, column_a in enumerate(numeric_predictors):
    for column_b in numeric_predictors[index + 1:]:
        add_pair(column_a, column_b, "numeric-numeric", "Pearson/Spearman", "scatter/smooth for priority pairs")
for index, column_a in enumerate(categorical_predictors):
    for column_b in categorical_predictors[index + 1:]:
        add_pair(column_a, column_b, "categorical-categorical", "chi-square/Cramer's V", "contingency heatmap for priority pairs")
for column in df.columns:
    if df[column].isna().any():
        add_pair(column, "SalePrice", "missingness-variable", "observed versus missing price summaries", "two-group price plot")

pair_inventory_df = pd.DataFrame(pair_inventory)
pair_inventory_df.to_csv(OUTPUT_DIR / "pair_inventory.csv", index=False)
print(f"Pair inventory rows: {len(pair_inventory_df)}")
print(pair_inventory_df["pair_type"].value_counts().to_string())
'''
    ),
    markdown(
        """
        ## Analysis 3: Numeric Predictors Versus SalePrice

        Calculate complete-pair counts, Pearson and Spearman associations, bootstrap intervals where practical, and diagnostic flags. Raw-scale relationships are primary; log-`SalePrice` views are supplementary diagnostics.
        """
    ),
    code(
        r'''
rng = np.random.default_rng(42)


def bootstrap_correlation(x, y, method="spearman", iterations=200):
    values = []
    n = len(x)
    if n < 10:
        return (np.nan, np.nan)
    for _ in range(iterations):
        sample = rng.integers(0, n, size=n)
        if method == "pearson":
            values.append(stats.pearsonr(x[sample], y[sample]).statistic)
        else:
            values.append(stats.spearmanr(x[sample], y[sample]).statistic)
    return tuple(np.nanpercentile(values, [2.5, 97.5]))


numeric_target_rows = []
for column in numeric_predictors:
    pair = df[[column, "SalePrice"]].dropna()
    x = pair[column].to_numpy()
    y = pair["SalePrice"].to_numpy()
    if len(pair) >= 3 and x.std() > 0 and y.std() > 0:
        pearson = stats.pearsonr(x, y)
        spearman = stats.spearmanr(x, y)
        pearson_ci = bootstrap_correlation(x, y, "pearson")
        spearman_ci = bootstrap_correlation(x, y, "spearman")
        flags = []
        if abs(pearson.statistic - spearman.statistic) >= 0.15:
            flags.append("rank-linear difference")
        if column in documented and documented[column].get("measurement_type") in ("continuous", "discrete"):
            if pair[column].skew() > 1:
                flags.append("right-skewed predictor")
        numeric_target_rows.append(
            {
                "predictor": column,
                "complete_pairs": len(pair),
                "excluded_pairs": len(df) - len(pair),
                "pearson": pearson.statistic,
                "pearson_p": pearson.pvalue,
                "pearson_ci_low": pearson_ci[0],
                "pearson_ci_high": pearson_ci[1],
                "spearman": spearman.statistic,
                "spearman_p": spearman.pvalue,
                "spearman_ci_low": spearman_ci[0],
                "spearman_ci_high": spearman_ci[1],
                "diagnostic_flags": "; ".join(flags) if flags else "none from automated checks",
            }
        )

numeric_target_df = pd.DataFrame(numeric_target_rows).sort_values("spearman", key=lambda values: values.abs(), ascending=False)
numeric_target_df.to_csv(OUTPUT_DIR / "numeric_predictors_vs_saleprice.csv", index=False)
display(numeric_target_df)
'''
    ),
    code(
        r'''
for column in numeric_predictors:
    pair = df[[column, "SalePrice"]].dropna()
    if pair.empty:
        continue
    figure, axis = plt.subplots(figsize=(8, 5))
    sns.regplot(data=pair, x=column, y="SalePrice", scatter_kws={"alpha": 0.25, "s": 15}, line_kws={"color": "crimson"}, ax=axis)
    axis.set_title(f"{column} versus SalePrice")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"numeric_vs_saleprice_{column.replace('/', '_')}.png", dpi=120)
    plt.show()
    plt.close(figure)

positive_skewed = [row["predictor"] for row in numeric_target_rows if "right-skewed predictor" in row["diagnostic_flags"]]
for column in positive_skewed[:10]:
    pair = df[[column, "SalePrice"]].dropna()
    pair = pair[(pair[column] > 0) & (pair["SalePrice"] > 0)]
    if pair.empty:
        continue
    figure, axis = plt.subplots(figsize=(8, 5))
    sns.regplot(x=np.log1p(pair[column]), y=np.log1p(pair["SalePrice"]), scatter_kws={"alpha": 0.25, "s": 15}, line_kws={"color": "crimson"}, ax=axis)
    axis.set_title(f"Log diagnostic: {column} versus log SalePrice")
    axis.set_xlabel(f"log1p({column})")
    axis.set_ylabel("log1p(SalePrice)")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"log_diagnostic_{column.replace('/', '_')}.png", dpi=120)
    plt.show()
    plt.close(figure)
'''
    ),
    markdown(
        """
        ## Analysis 4: Categorical Predictors Versus SalePrice

        Preserve missing values as an explicit profiling group. Report group counts, proportions, price summaries, quantiles, Kruskal-Wallis tests where applicable, and epsilon-squared effect sizes. Small categories are flagged rather than silently grouped.
        """
    ),
    code(
        r'''
categorical_target_rows = []
categorical_group_rows = []
for column in categorical_predictors:
    values = df[column].astype(object).where(df[column].notna(), "<MISSING>")
    groups = []
    for category, group in df.assign(_category=values).groupby("_category", dropna=False, sort=False):
        prices = group["SalePrice"].dropna()
        categorical_group_rows.append(
            {
                "predictor": column,
                "category": category,
                "count": len(group),
                "proportion": len(group) / len(df),
                "saleprice_mean": prices.mean(),
                "saleprice_median": prices.median(),
                "saleprice_std": prices.std(),
                "saleprice_iqr": prices.quantile(0.75) - prices.quantile(0.25),
                "saleprice_min": prices.min(),
                "saleprice_max": prices.max(),
                "saleprice_q25": prices.quantile(0.25),
                "saleprice_q75": prices.quantile(0.75),
                "small_category_flag": len(group) < 20,
            }
        )
        if len(prices) > 0:
            groups.append(prices.to_numpy())
    if len(groups) >= 2 and sum(len(group) for group in groups) > len(groups):
        statistic, p_value = stats.kruskal(*groups)
        n = sum(len(group) for group in groups)
        k = len(groups)
        effect = max(0.0, (statistic - k + 1) / (n - k)) if n > k else np.nan
    else:
        statistic, p_value, effect = np.nan, np.nan, np.nan
    categorical_target_rows.append(
        {
            "predictor": column,
            "complete_pairs": int(df[column].notna().sum()),
            "missing_pairs": int(df[column].isna().sum()),
            "category_count_including_missing": values.nunique(dropna=False),
            "kruskal_wallis_h": statistic,
            "kruskal_wallis_p": p_value,
            "epsilon_squared": effect,
        }
    )

categorical_target_df = pd.DataFrame(categorical_target_rows).sort_values("epsilon_squared", ascending=False)
categorical_groups_df = pd.DataFrame(categorical_group_rows)
categorical_target_df.to_csv(OUTPUT_DIR / "categorical_predictors_vs_saleprice.csv", index=False)
categorical_groups_df.to_csv(OUTPUT_DIR / "categorical_saleprice_group_summaries.csv", index=False)
display(categorical_target_df)
display(categorical_groups_df)
'''
    ),
    code(
        r'''
for column in categorical_predictors:
    values = df[column].astype(object).where(df[column].notna(), "<MISSING>")
    counts = values.value_counts()
    order = documented[column].get("documented_order") if column in ordinal_predictors else None
    if order:
        order = [value for value in order if value in counts.index] + [value for value in counts.index if value not in order]
    else:
        order = counts.index.tolist()
    figure, axis = plt.subplots(figsize=(max(8, min(18, len(order) * 0.55)), 6))
    sns.boxplot(data=pd.DataFrame({column: values, "SalePrice": df["SalePrice"]}), x=column, y="SalePrice", order=order, ax=axis)
    axis.set_title(f"SalePrice by {column}")
    axis.tick_params(axis="x", rotation=60)
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"categorical_vs_saleprice_{column.replace('/', '_')}.png", dpi=120)
    plt.show()
    plt.close(figure)
'''
    ),
    markdown(
        """
        ## Analysis 5: Numeric Predictor Versus Numeric Predictor

        Calculate complete-pair Pearson and Spearman associations for every numeric predictor pair. Physically related pairs receive saved scatter diagnostics. Strong associations are flagged for later redundancy and multicollinearity review, not removed here.
        """
    ),
    code(
        r'''
numeric_pair_rows = []
for index, column_a in enumerate(numeric_predictors):
    for column_b in numeric_predictors[index + 1:]:
        pair = df[[column_a, column_b]].dropna()
        if len(pair) >= 3 and pair[column_a].std() > 0 and pair[column_b].std() > 0:
            pearson = stats.pearsonr(pair[column_a], pair[column_b])
            spearman = stats.spearmanr(pair[column_a], pair[column_b])
            numeric_pair_rows.append(
                {
                    "variable_a": column_a,
                    "variable_b": column_b,
                    "complete_pairs": len(pair),
                    "excluded_pairs": len(df) - len(pair),
                    "pearson": pearson.statistic,
                    "pearson_p": pearson.pvalue,
                    "spearman": spearman.statistic,
                    "spearman_p": spearman.pvalue,
                    "redundancy_flag": abs(spearman.statistic) >= 0.80,
                }
            )

numeric_pairs_df = pd.DataFrame(numeric_pair_rows).sort_values("spearman", key=lambda values: values.abs(), ascending=False)
numeric_pairs_df.to_csv(OUTPUT_DIR / "numeric_predictor_pairs.csv", index=False)
display(numeric_pairs_df.head(30))

priority_numeric_pairs = [
    ("1st Flr SF", "Gr Liv Area"),
    ("Total Bsmt SF", "BsmtFin SF 1"),
    ("Garage Cars", "Garage Area"),
    ("Year Built", "Year Remod/Add"),
]
for column_a, column_b in priority_numeric_pairs:
    if column_a not in df.columns or column_b not in df.columns:
        continue
    figure, axis = plt.subplots(figsize=(8, 5))
    sns.regplot(data=df, x=column_a, y=column_b, scatter_kws={"alpha": 0.25, "s": 15}, line_kws={"color": "crimson"}, ax=axis)
    axis.set_title(f"{column_a} versus {column_b}")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"numeric_pair_{safe_name(column_a)}_{safe_name(column_b)}.png", dpi=120)
    plt.show()
    plt.close(figure)
'''
    ),
    markdown(
        """
        ## Analysis 6: Categorical Predictor Versus Categorical Predictor

        Calculate contingency tables, chi-square statistics, expected-count warnings, and Cramer's V for every categorical pair. Priority relationships receive normalized heatmaps. Missing values remain explicit profiling levels.
        """
    ),
    code(
        r'''
def cramers_v(table, chi2):
    n = table.to_numpy().sum()
    if n == 0:
        return np.nan
    r, k = table.shape
    denominator = min(k - 1, r - 1)
    return np.sqrt((chi2 / n) / denominator) if denominator > 0 else np.nan


categorical_pair_rows = []
for index, column_a in enumerate(categorical_predictors):
    for column_b in categorical_predictors[index + 1:]:
        values_a = df[column_a].astype(object).where(df[column_a].notna(), "<MISSING>")
        values_b = df[column_b].astype(object).where(df[column_b].notna(), "<MISSING>")
        table = pd.crosstab(values_a, values_b, dropna=False)
        if table.size == 0:
            continue
        chi2, p_value, degrees, expected = stats.chi2_contingency(table)
        categorical_pair_rows.append(
            {
                "variable_a": column_a,
                "variable_b": column_b,
                "complete_profile_rows": int(len(df)),
                "chi2": chi2,
                "p_value": p_value,
                "degrees_of_freedom": degrees,
                "cramers_v": cramers_v(table, chi2),
                "minimum_expected_count": expected.min(),
                "small_expected_count_flag": bool((expected < 5).any()),
            }
        )

categorical_pairs_df = pd.DataFrame(categorical_pair_rows).sort_values("cramers_v", ascending=False)
categorical_pairs_df.to_csv(OUTPUT_DIR / "categorical_predictor_pairs.csv", index=False)
display(categorical_pairs_df.head(30))

priority_categorical_pairs = [
    ("MS Zoning", "Neighborhood"),
    ("Bldg Type", "House Style"),
    ("Garage Type", "Garage Finish"),
    ("Garage Qual", "Garage Cond"),
    ("Bsmt Qual", "Bsmt Cond"),
    ("Exter Qual", "Exter Cond"),
    ("Sale Type", "Sale Condition"),
]
for column_a, column_b in priority_categorical_pairs:
    if column_a not in df.columns or column_b not in df.columns:
        continue
    values_a = df[column_a].astype(object).where(df[column_a].notna(), "<MISSING>")
    values_b = df[column_b].astype(object).where(df[column_b].notna(), "<MISSING>")
    table = pd.crosstab(values_a, values_b, normalize="index")
    figure, axis = plt.subplots(figsize=(10, 7))
    sns.heatmap(table, cmap="Blues", annot=False, ax=axis)
    axis.set_title(f"Row-normalized: {column_a} versus {column_b}")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"categorical_pair_{safe_name(column_a)}_{safe_name(column_b)}.png", dpi=120)
    plt.show()
    plt.close(figure)
'''
    ),
    markdown(
        """
        ## Analysis 7: Missingness Versus SalePrice

        Compare observed and missing groups for every variable with missing values. Missingness indicators are used for profiling only and are not treated as modeling features in this stage.
        """
    ),
    code(
        r'''
missingness_rows = []
for column in df.columns:
    if not df[column].isna().any():
        continue
    observed = df.loc[df[column].notna(), "SalePrice"].dropna()
    missing = df.loc[df[column].isna(), "SalePrice"].dropna()
    if len(observed) and len(missing):
        test = stats.mannwhitneyu(observed, missing, alternative="two-sided")
        rank_biserial = 2 * test.statistic / (len(observed) * len(missing)) - 1
    else:
        test = type("Test", (), {"pvalue": np.nan})()
        rank_biserial = np.nan
    missingness_rows.append(
        {
            "variable": column,
            "observed_count": len(observed),
            "missing_count": len(missing),
            "observed_median": observed.median(),
            "missing_median": missing.median(),
            "observed_iqr": observed.quantile(0.75) - observed.quantile(0.25),
            "missing_iqr": missing.quantile(0.75) - missing.quantile(0.25),
            "mann_whitney_p": test.pvalue,
            "rank_biserial_effect": rank_biserial,
        }
    )
    figure, axis = plt.subplots(figsize=(6, 5))
    plot_data = pd.DataFrame({"SalePrice": df["SalePrice"], "missingness": np.where(df[column].isna(), "missing", "observed")})
    sns.boxplot(data=plot_data, x="missingness", y="SalePrice", ax=axis)
    axis.set_title(f"SalePrice by missingness: {column}")
    figure.tight_layout()
    figure.savefig(OUTPUT_DIR / f"missingness_vs_saleprice_{column.replace('/', '_')}.png", dpi=120)
    plt.show()
    plt.close(figure)

missingness_df = pd.DataFrame(missingness_rows).sort_values("rank_biserial_effect", key=lambda values: values.abs(), ascending=False)
missingness_df.to_csv(OUTPUT_DIR / "missingness_vs_saleprice.csv", index=False)
display(missingness_df)
'''
    ),
    markdown(
        """
        ## Analysis 8: Target and Data-Quality Relationships

        Audit `Gr Liv Area`, transaction condition and type, sale year, identifiers, and missingness patterns. These are review analyses only; unusual observations are not deleted or declared erroneous.
        """
    ),
    code(
        r'''
quality_rows = []
quality_pairs = [
    ("Gr Liv Area", "SalePrice"),
    ("Sale Condition", "SalePrice"),
    ("Sale Type", "SalePrice"),
    ("Yr Sold", "SalePrice"),
    ("Order", "SalePrice"),
    ("PID", "SalePrice"),
]
for column, target in quality_pairs:
    if column not in df.columns:
        continue
    pair = df[[column, target]].dropna()
    quality_rows.append({"variable": column, "target": target, "complete_pairs": len(pair), "excluded_pairs": len(df) - len(pair)})
    if pd.api.types.is_numeric_dtype(df[column]):
        figure, axis = plt.subplots(figsize=(8, 5))
        sns.scatterplot(data=pair, x=column, y=target, alpha=0.3, s=18, ax=axis)
        axis.set_title(f"Quality audit: {column} versus {target}")
        figure.tight_layout()
        figure.savefig(OUTPUT_DIR / f"quality_{column.replace('/', '_')}.png", dpi=120)
        plt.show()
        plt.close(figure)
    else:
        summary = pair.groupby(column)[target].agg(["count", "median", "mean"]).sort_values("count", ascending=False)
        summary.to_csv(OUTPUT_DIR / f"quality_{column.replace('/', '_')}_summary.csv")
        display(summary)

quality_df = pd.DataFrame(quality_rows)
quality_df.to_csv(OUTPUT_DIR / "target_quality_pair_inventory.csv", index=False)
display(quality_df)
'''
    ),
    markdown(
        """
        ## Analysis 9: Multiple-Testing and Interpretation Controls

        Report the number of tested associations and provide exploratory Benjamini-Hochberg adjusted p-values where a p-value table is available. Effect sizes, intervals, sample sizes, and plots remain primary evidence.
        """
    ),
    code(
        r'''
def benjamini_hochberg(p_values):
    values = np.asarray(p_values, dtype=float)
    adjusted = np.full(values.shape, np.nan)
    valid = np.isfinite(values)
    if not valid.any():
        return adjusted
    order = np.argsort(values[valid])
    sorted_values = values[valid][order]
    ranks = np.arange(1, len(sorted_values) + 1)
    corrected = sorted_values * len(sorted_values) / ranks
    corrected = np.minimum.accumulate(corrected[::-1])[::-1].clip(0, 1)
    valid_indices = np.where(valid)[0]
    adjusted[valid_indices[order]] = corrected
    return adjusted


test_counts = {
    "numeric_predictors_vs_saleprice": int(len(numeric_target_df)),
    "categorical_predictors_vs_saleprice": int(len(categorical_target_df)),
    "numeric_predictor_pairs": int(len(numeric_pairs_df)),
    "categorical_predictor_pairs": int(len(categorical_pairs_df)),
    "missingness_vs_saleprice": int(len(missingness_df)),
}
if not numeric_target_df.empty:
    numeric_target_df["spearman_p_bh"] = benjamini_hochberg(numeric_target_df["spearman_p"])
    numeric_target_df.to_csv(OUTPUT_DIR / "numeric_predictors_vs_saleprice.csv", index=False)
if not categorical_target_df.empty:
    categorical_target_df["kruskal_p_bh"] = benjamini_hochberg(categorical_target_df["kruskal_wallis_p"])
    categorical_target_df.to_csv(OUTPUT_DIR / "categorical_predictors_vs_saleprice.csv", index=False)
test_counts_df = pd.DataFrame([test_counts])
test_counts_df.to_csv(OUTPUT_DIR / "multiple_testing_summary.csv", index=False)
display(test_counts_df)
'''
    ),
    markdown(
        """
        ## Analysis 10: Completion Checks and Interpretation Boundary

        Confirm that every predictor candidate was examined against `SalePrice`, that identifiers were separated from ordinary predictor relationships, and that required output artifacts exist. This notebook does not make causal claims, final feature decisions, transformations, or modeling conclusions.
        """
    ),
    code(
        r'''
assert set(numeric_target_df["predictor"]) == set(numeric_predictors)
assert set(categorical_target_df["predictor"]) == set(categorical_predictors)
assert set(identifier_names).isdisjoint(set(numeric_target_df["predictor"]))
required_outputs = [
    "pair_inventory.csv",
    "numeric_predictors_vs_saleprice.csv",
    "categorical_predictors_vs_saleprice.csv",
    "categorical_saleprice_group_summaries.csv",
    "numeric_predictor_pairs.csv",
    "categorical_predictor_pairs.csv",
    "missingness_vs_saleprice.csv",
    "target_quality_pair_inventory.csv",
    "multiple_testing_summary.csv",
]
missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
assert not missing_outputs, missing_outputs
print("Bivariate completion checks passed.")
print(f"Predictor candidates examined against SalePrice: {len(predictor_names)}")
print(f"Numeric target associations: {len(numeric_target_df)}")
print(f"Categorical target associations: {len(categorical_target_df)}")
print(f"Numeric predictor pairs: {len(numeric_pairs_df)}")
print(f"Categorical predictor pairs: {len(categorical_pairs_df)}")
print(f"Missingness relationships: {len(missingness_df)}")
print("Interpretation boundary: associations and review flags only; no causal or final modeling conclusions.")
'''
    ),
]

notebook = nbf.v4.new_notebook(
    cells=cells,
    metadata={
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3"},
        "ames_housing": {"stage_id": "phase_1_bivariate", "plan": "plan/01_bivariate.md"},
    },
)
nbf.write(notebook, NOTEBOOK_PATH)
print(f"Created {NOTEBOOK_PATH}")
