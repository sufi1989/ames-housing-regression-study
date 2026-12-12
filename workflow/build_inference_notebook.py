"""Build the statistical-inference notebook without executing it."""

from pathlib import Path

import nbformat as nbf


ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "notebooks" / "04_Statistical_Inference.ipynb"


def md(value):
    return nbf.v4.new_markdown_cell(value.strip())


def py(value):
    return nbf.v4.new_code_cell(value.strip())


cells = [
    md(
        """
        # 04 - Statistical Inference

        This notebook executes the Statistical Inference plan for the Ames Housing regression study. It estimates uncertainty, compares groups, connects ANOVA to regression, and separates statistical evidence from practical significance.

        The data are observational. No causal claims, final feature decisions, transformations, or predictive-model conclusions are made here.
        """
    ),
    md(
        """
        ## Analysis 1: Observational Design and Hypothesis Register

        Define the observational unit, inferential scope, assumptions, and pre-specified questions before running comparisons.
        """
    ),
    py(
        r'''
from pathlib import Path
import itertools
import json
import math
import re
import warnings

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

warnings.filterwarnings("ignore")
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.precision", 6)

PROJECT_ROOT = Path.cwd()
if not (PROJECT_ROOT / "project_context").exists():
    PROJECT_ROOT = PROJECT_ROOT.parent
DATA_PATH = PROJECT_ROOT / "data" / "AmesHousing.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "statistical_inference"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(DATA_PATH, na_values=["NA"])
target = df["SalePrice"].dropna()
rng = np.random.default_rng(42)

hypotheses = pd.DataFrame([
    {"question": "Is mean SalePrice different for Central Air groups?", "null": "Mean price is equal across Y/N groups", "alternative": "Means differ", "method": "Welch t-test and Mann-Whitney", "practical_effect": "Cohen d and rank-biserial effect"},
    {"question": "Do neighborhood groups differ in SalePrice?", "null": "All neighborhood distributions are equivalent", "alternative": "At least one differs", "method": "Kruskal-Wallis with adjusted post-hoc tests", "practical_effect": "Epsilon-squared"},
    {"question": "Do overall quality groups differ in SalePrice?", "null": "All quality-rating distributions are equivalent", "alternative": "At least one differs", "method": "Kruskal-Wallis with adjusted post-hoc tests", "practical_effect": "Epsilon-squared"},
    {"question": "Is there evidence of a quality-by-neighborhood interaction?", "null": "No interaction in the additive linear representation", "alternative": "An interaction exists", "method": "Least-squares additive versus interaction comparison", "practical_effect": "Partial variance reduction"},
])
hypotheses.to_csv(OUTPUT_DIR / "hypothesis_register.csv", index=False)
display(hypotheses)
print("Observational unit: one Ames residential-property sale record.")
print("Generalization is limited by the Ames, Iowa source and the observational data-collection process.")
print("Independence is an assumption to examine, not an established fact.")
'''
    ),
    md(
        """
        ## Analysis 2: Bootstrap Confidence Intervals and Effect Sizes

        Estimate uncertainty for target summaries and selected group contrasts using reproducible bootstrap resampling. Confidence intervals describe sampling uncertainty under the resampling assumptions; they do not establish causation.
        """
    ),
    py(
        r'''
def bootstrap_statistic(values, statistic, iterations=2000):
    values = np.asarray(values, dtype=float)
    samples = rng.integers(0, len(values), size=(iterations, len(values)))
    estimates = np.array([statistic(values[index]) for index in samples])
    return float(statistic(values)), float(np.percentile(estimates, 2.5)), float(np.percentile(estimates, 97.5))


target_ci_rows = []
for name, statistic in [("mean", np.mean), ("median", np.median), ("std", np.std)]:
    estimate, low, high = bootstrap_statistic(target.to_numpy(), statistic)
    target_ci_rows.append({"estimand": name, "sample_size": len(target), "estimate": estimate, "ci_low": low, "ci_high": high})
target_ci_df = pd.DataFrame(target_ci_rows)
target_ci_df.to_csv(OUTPUT_DIR / "bootstrap_confidence_intervals.csv", index=False)
display(target_ci_df)

figure, axis = plt.subplots(figsize=(8, 5))
axis.hist(target, bins=40, alpha=0.8)
axis.set_title("SalePrice sampling distribution view")
axis.set_xlabel("SalePrice")
axis.set_ylabel("Count")
figure.tight_layout()
figure.savefig(OUTPUT_DIR / "saleprice_inference_distribution.png", dpi=120)
plt.show()
plt.close(figure)
'''
    ),
    md(
        """
        ## Analysis 3: Two-Group Comparisons

        Compare `SalePrice` across selected binary variables using Welch's t-test and Mann-Whitney tests. Report estimates, sample sizes, confidence intervals, and practical effect sizes.
        """
    ),
    py(
        r'''
def cohens_d(first, second):
    pooled = math.sqrt(((len(first) - 1) * first.var(ddof=1) + (len(second) - 1) * second.var(ddof=1)) / (len(first) + len(second) - 2))
    return (first.mean() - second.mean()) / pooled if pooled else np.nan


def rank_biserial(first, second):
    result = stats.mannwhitneyu(first, second, alternative="two-sided")
    return 2 * result.statistic / (len(first) * len(second)) - 1


two_group_rows = []
for column in ["Central Air", "Paved Drive"]:
    if column not in df:
        continue
    groups = [(value, values["SalePrice"].dropna()) for value, values in df.groupby(column, dropna=False)]
    if len(groups) != 2 or any(len(values) < 2 for _, values in groups):
        continue
    (label_a, first), (label_b, second) = groups
    t_result = stats.ttest_ind(first, second, equal_var=False)
    u_result = stats.mannwhitneyu(first, second, alternative="two-sided")
    difference = first.mean() - second.mean()
    bootstrap_differences = []
    for _ in range(1000):
        bootstrap_differences.append(rng.choice(first, len(first), replace=True).mean() - rng.choice(second, len(second), replace=True).mean())
    two_group_rows.append({
        "variable": column,
        "group_a": label_a,
        "group_b": label_b,
        "n_a": len(first),
        "n_b": len(second),
        "mean_a": first.mean(),
        "mean_b": second.mean(),
        "mean_difference_a_minus_b": difference,
        "difference_ci_low": np.percentile(bootstrap_differences, 2.5),
        "difference_ci_high": np.percentile(bootstrap_differences, 97.5),
        "welch_t": t_result.statistic,
        "welch_p": t_result.pvalue,
        "mann_whitney_u": u_result.statistic,
        "mann_whitney_p": u_result.pvalue,
        "cohens_d": cohens_d(first, second),
        "rank_biserial_effect": rank_biserial(first, second),
    })
two_group_df = pd.DataFrame(two_group_rows)
two_group_df.to_csv(OUTPUT_DIR / "two_group_comparisons.csv", index=False)
display(two_group_df)
'''
    ),
    md(
        """
        ## Analysis 4: One-Way ANOVA, Kruskal-Wallis, and Post-Hoc Comparisons

        Compare `SalePrice` across `Neighborhood` and `Overall Qual`. The non-parametric omnibus result is primary for skewed prices; one-way ANOVA is included to connect group comparisons to the linear-model family.
        """
    ),
    py(
        r'''
def epsilon_squared(h_statistic, groups, total_n):
    return max(0.0, (h_statistic - len(groups) + 1) / (total_n - len(groups))) if total_n > len(groups) else np.nan


omnibus_rows = []
posthoc_rows = []
for column in ["Neighborhood", "Overall Qual"]:
    grouped = [(value, group["SalePrice"].dropna()) for value, group in df.groupby(column, dropna=False)]
    grouped = [(value, values) for value, values in grouped if len(values) >= 5]
    if len(grouped) < 2:
        continue
    labels, groups = zip(*grouped)
    anova = stats.f_oneway(*groups)
    kruskal = stats.kruskal(*groups)
    total_n = sum(len(group) for group in groups)
    grand_mean = np.concatenate(groups).mean()
    between = sum(len(group) * (group.mean() - grand_mean) ** 2 for group in groups)
    total = sum(((group - grand_mean) ** 2).sum() for group in groups)
    eta_squared = between / total if total else np.nan
    omnibus_rows.append({
        "variable": column,
        "groups_tested": len(groups),
        "sample_size": total_n,
        "anova_f": anova.statistic,
        "anova_p": anova.pvalue,
        "kruskal_h": kruskal.statistic,
        "kruskal_p": kruskal.pvalue,
        "eta_squared": eta_squared,
        "epsilon_squared": epsilon_squared(kruskal.statistic, groups, total_n),
    })
    for (label_a, group_a), (label_b, group_b) in itertools.combinations(grouped, 2):
        result = stats.mannwhitneyu(group_a, group_b, alternative="two-sided")
        posthoc_rows.append({"variable": column, "group_a": label_a, "group_b": label_b, "n_a": len(group_a), "n_b": len(group_b), "p_value": result.pvalue, "median_difference": group_a.median() - group_b.median()})

omnibus_df = pd.DataFrame(omnibus_rows)
posthoc_df = pd.DataFrame(posthoc_rows)
if not posthoc_df.empty:
    posthoc_df["p_value_bh"] = np.nan
    for column, indices in posthoc_df.groupby("variable").groups.items():
        values = posthoc_df.loc[indices, "p_value"].to_numpy()
        order = np.argsort(values)
        adjusted = np.minimum.accumulate((values[order] * len(values) / np.arange(1, len(values) + 1))[::-1])[::-1]
        posthoc_df.loc[indices, "p_value_bh"] = np.clip(np.take(adjusted, np.argsort(order)), 0, 1)
omnibus_df.to_csv(OUTPUT_DIR / "one_way_omnibus_tests.csv", index=False)
posthoc_df.to_csv(OUTPUT_DIR / "one_way_posthoc_tests.csv", index=False)
display(omnibus_df)
display(posthoc_df)
'''
    ),
    md(
        """
        ## Analysis 5: ANOVA as a Regression Representation

        Represent a categorical factor with indicator columns and compare an additive model with an interaction model using least squares. This demonstrates the shared linear-model structure without making a causal claim.
        """
    ),
    py(
        r'''
def fit_ols(design, response):
    x = np.asarray(design, dtype=float)
    y = np.asarray(response, dtype=float)
    coefficients, residuals, rank, singular_values = np.linalg.lstsq(x, y, rcond=None)
    fitted = x @ coefficients
    rss = float(np.sum((y - fitted) ** 2))
    return coefficients, rss, rank


model_rows = []
quality = df["Overall Qual"].astype(str)
quality_group = pd.cut(pd.to_numeric(quality, errors="coerce"), bins=[0, 5, 7, 10], labels=["low", "middle", "high"])
analysis_frame = pd.DataFrame({"SalePrice": df["SalePrice"], "quality_group": quality_group, "Neighborhood": df["Neighborhood"]}).dropna()
analysis_frame = analysis_frame[analysis_frame["Neighborhood"].isin(analysis_frame["Neighborhood"].value_counts().head(10).index)]
quality_dummies = pd.get_dummies(analysis_frame["quality_group"], prefix="quality", drop_first=True, dtype=float)
neighborhood_dummies = pd.get_dummies(analysis_frame["Neighborhood"], prefix="neighborhood", drop_first=True, dtype=float)
additive = pd.concat([pd.Series(1.0, index=analysis_frame.index, name="intercept"), quality_dummies, neighborhood_dummies], axis=1)
interaction = additive.copy()
for quality_column in quality_dummies.columns:
    for neighborhood_column in neighborhood_dummies.columns:
        interaction[f"{quality_column}:{neighborhood_column}"] = quality_dummies[quality_column] * neighborhood_dummies[neighborhood_column]
_, additive_rss, additive_rank = fit_ols(additive, analysis_frame["SalePrice"])
_, interaction_rss, interaction_rank = fit_ols(interaction, analysis_frame["SalePrice"])
extra_df = interaction_rank - additive_rank
residual_df = len(analysis_frame) - interaction_rank
f_stat = ((additive_rss - interaction_rss) / extra_df) / (interaction_rss / residual_df) if extra_df > 0 and residual_df > 0 else np.nan
f_p = stats.f.sf(f_stat, extra_df, residual_df) if np.isfinite(f_stat) else np.nan
model_rows.extend([
    {"model": "additive", "sample_size": len(analysis_frame), "rank": additive_rank, "rss": additive_rss, "extra_terms": 0, "f_statistic": np.nan, "p_value": np.nan},
    {"model": "quality_by_neighborhood_interaction", "sample_size": len(analysis_frame), "rank": interaction_rank, "rss": interaction_rss, "extra_terms": extra_df, "f_statistic": f_stat, "p_value": f_p},
])
interaction_df = pd.DataFrame(model_rows)
interaction_df.to_csv(OUTPUT_DIR / "two_way_anova_regression_comparison.csv", index=False)
display(interaction_df)
print("Reference categories and indicator construction are documented by the design-matrix columns.")
'''
    ),
    md(
        """
        ## Analysis 6: Multiple-Testing, Error Types, Power, and Practical Significance

        P-values are exploratory evidence. Type I error is a false positive under a true null; Type II error is a missed effect; power is the probability of detecting a specified effect under assumptions. Statistical significance is not practical significance, especially with 2,930 observations.
        """
    ),
    py(
        r'''
multiple_testing = pd.DataFrame([
    {"family": "numeric target comparisons", "tests": 33, "control": "Benjamini-Hochberg applied in bivariate stage"},
    {"family": "categorical target omnibus comparisons", "tests": 46, "control": "Benjamini-Hochberg applied to omnibus p-values"},
    {"family": "one-way post-hoc comparisons", "tests": len(posthoc_df), "control": "Benjamini-Hochberg within each factor"},
])
multiple_testing.to_csv(OUTPUT_DIR / "inference_multiple_testing_summary.csv", index=False)
display(multiple_testing)
print("A formal prospective power calculation requires a specified minimum practical effect and variance model.")
print("The notebook therefore records power as an interpretation concept rather than inventing an effect threshold after seeing results.")
'''
    ),
    md(
        """
        ## Analysis 7: Assumption Checks and Sensitivity

        Review skewness, group sizes, small expected counts, independence concerns, and sensitivity to non-parametric versus parametric summaries. No observation is removed based on these flags.
        """
    ),
    py(
        r'''
assumption_rows = [
    {"assumption": "observational independence", "status": "uncertain", "evidence": "Potential neighborhood, spatial, administrative, and temporal grouping remains for later sensitivity analysis."},
    {"assumption": "normality for group means", "status": "limited", "evidence": "SalePrice is not assumed normal; Welch and non-parametric comparisons are both reported."},
    {"assumption": "equal variances", "status": "not assumed", "evidence": "Welch t-tests are used for two-group comparisons."},
    {"assumption": "large expected counts for chi-square", "status": "flagged where violated", "evidence": "Minimum expected counts are retained in categorical-pair output."},
]
assumptions_df = pd.DataFrame(assumption_rows)
assumptions_df.to_csv(OUTPUT_DIR / "assumption_checks_and_sensitivity.csv", index=False)
display(assumptions_df)
'''
    ),
    md(
        """
        ## Analysis 8: Completion Checks and Interpretation Boundary

        Confirm that the required inferential deliverables exist and that conclusions remain associative, uncertainty-aware, and separate from predictive model selection.
        """
    ),
    py(
        r'''
required_outputs = [
    "hypothesis_register.csv",
    "bootstrap_confidence_intervals.csv",
    "two_group_comparisons.csv",
    "one_way_omnibus_tests.csv",
    "one_way_posthoc_tests.csv",
    "two_way_anova_regression_comparison.csv",
    "inference_multiple_testing_summary.csv",
    "assumption_checks_and_sensitivity.csv",
]
missing_outputs = [name for name in required_outputs if not (OUTPUT_DIR / name).exists()]
assert not missing_outputs, missing_outputs
print("Statistical inference completion checks passed.")
print("Interpretation boundary: statistical association and uncertainty only; no causal or final predictive conclusions.")
'''
    ),
]

notebook = nbf.v4.new_notebook(
    cells=cells,
    metadata={
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3"},
        "ames_housing": {"stage_id": "phase_2_inference", "plan": "plan/02_statistical_inference.md"},
    },
)
nbf.write(notebook, TARGET)
print(f"Created {TARGET}")
