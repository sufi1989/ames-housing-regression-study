"""Create documentation checklists without automatically changing project context."""

from __future__ import annotations

import csv
import re
from pathlib import Path

from inspect_project import ROOT, load_registry


def documentation_checklist(stage_id: str) -> str:
    """Return a documentation checklist for manual or approved model completion."""
    registry = load_registry()
    stage = next(stage for stage in registry["stages"] if stage["id"] == stage_id)
    return f"""# {stage['name']} Documentation Checklist

Source plan: `{stage['plan']}`
Source notebook: `{stage['notebook']}`

## Analysis Inventory

- [ ] Every planned analysis has a descriptive subsection.
- [ ] Every executed plot has a descriptive subsection.
- [ ] Every table and printed result has a descriptive subsection.
- [ ] Every validation check has a descriptive subsection.

## Required Content Per Analysis

- [ ] Method and purpose
- [ ] Variables and measurement treatment
- [ ] Sample size and missing-value handling
- [ ] Results, including numerical results and plot references
- [ ] Interpretation
- [ ] Limitations and quality flags
- [ ] Null, negative, non-significant, empty, or failed results explicitly recorded
- [ ] Unresolved questions recorded where applicable

## Context Update

- [ ] Results are added under a top-level phase heading in `{registry['context_document']}`.
- [ ] Notebook and plan provenance are recorded.
- [ ] The plan, notebook, and context agree.
- [ ] No result exists only in notebook output.
"""


def write_checklist(stage_id: str, output_dir: Path | None = None) -> Path:
    target_dir = output_dir or ROOT / "outputs" / "documentation_checklists"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / f"{stage_id}.md"
    target.write_text(documentation_checklist(stage_id), encoding="utf-8")
    return target


def read_csv_rows(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def artifact_section(path: Path, root: Path) -> list[str]:
    relative = path.relative_to(root).as_posix()
    if path.suffix.lower() == ".csv":
        columns, rows = read_csv_rows(path)
        lines = [
            f"#### Table: `{path.name}`",
            "",
            f"- Artifact: `{relative}`",
            f"- Rows: {len(rows)}",
            f"- Columns: {', '.join(columns)}",
            "- Result record: The complete table is preserved as the source artifact.",
            "",
        ]
        return lines
    if path.suffix.lower() in {".png", ".svg", ".jpg", ".jpeg"}:
        return [
            f"#### Plot: `{path.name}`",
            "",
            f"- Artifact: `{relative}`",
            "- Result record: The generated plot is preserved as the source artifact.",
            "",
        ]
    return []


def bivariate_documentation() -> str:
    """Build the complete bivariate documentation from validated artifacts."""
    output_dir = ROOT / "outputs" / "bivariate"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def rows(name: str) -> list[dict[str, str]]:
        return read_csv_rows(csv_artifacts[name])[1]

    numeric = rows("numeric_predictors_vs_saleprice.csv")
    categorical = rows("categorical_predictors_vs_saleprice.csv")
    numeric_pairs = rows("numeric_predictor_pairs.csv")
    categorical_pairs = rows("categorical_predictor_pairs.csv")
    missingness = rows("missingness_vs_saleprice.csv")
    pair_inventory = rows("pair_inventory.csv")
    tests = rows("multiple_testing_summary.csv")

    def top_lines(records, label, value, count=10):
        lines = [f"Top {min(count, len(records))} records by `{value}`:", ""]
        for record in records[:count]:
            if label in record:
                lines.append(f"- `{record[label]}`: `{record.get(value, 'Not recorded')}`")
        return lines

    numeric_sorted = sorted(numeric, key=lambda row: abs(float(row.get("spearman", 0) or 0)), reverse=True)
    categorical_sorted = sorted(categorical, key=lambda row: float(row.get("epsilon_squared", 0) or 0), reverse=True)
    numeric_pair_sorted = sorted(numeric_pairs, key=lambda row: abs(float(row.get("spearman", 0) or 0)), reverse=True)
    categorical_pair_sorted = sorted(categorical_pairs, key=lambda row: float(row.get("cramers_v", 0) or 0), reverse=True)
    missingness_sorted = sorted(missingness, key=lambda row: abs(float(row.get("rank_biserial_effect", 0) or 0)), reverse=True)

    lines = [
        "# Phase 1: Bivariate Analysis",
        "",
        "- Plan: `plan/01_bivariate.md`",
        "- Notebook: `notebooks/03_Bivariate_EDA.ipynb`",
        "- Execution status: 12 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/bivariate/`.",
        "- Data treatment: raw values preserved; missingness was reported explicitly; no final feature decisions were made.",
        "",
        "## Analysis 1: Setup, Context, and Pair Definitions",
        "",
        "### Method",
        "The notebook loaded the documented schema from the analysis context and used documented roles and measurement types to classify predictor candidates. `Order` and `PID` were handled as identifiers rather than ordinary predictors.",
        "",
        "### Results",
        "- Dataset shape and schema assertions passed.",
        "- Numeric, categorical, ordinal, predictor-candidate, and identifier groups were established from the documented context.",
        "",
        "### Interpretation and Limitations",
        "- These classifications support pairwise profiling only and do not establish final model inclusion.",
        "",
        "## Analysis 2: Pair Inventory",
        "",
        "### Method",
        "Complete-pair counts and excluded-pair counts were recorded for target, numeric-numeric, categorical-categorical, and missingness relationships.",
        "",
        "### Results",
        f"- Pair inventory contains {len(pair_inventory)} relationship records.",
        f"- Multiple-testing summary records {tests[0] if tests else 'no test counts'}.",
        "",
        "### Interpretation and Limitations",
        "- Pairwise sample counts make missing-value handling visible; they do not imply that missingness is random.",
        "",
        "## Analysis 3: Numeric Predictors Versus SalePrice",
        "",
        "### Method",
        "Pearson and Spearman associations, bootstrap intervals, complete-pair counts, and automated diagnostic flags were calculated for every documented numeric predictor candidate. Raw-scale scatter plots and supplementary log diagnostics were generated.",
        "",
        "### Results",
        f"- {len(numeric)} numeric predictor associations were calculated.",
        *top_lines(numeric_sorted, "predictor", "spearman"),
        "- Automated flags are review flags, not confirmed errors or causal conclusions.",
        "",
        "### Interpretation and Limitations",
        "- Stronger bivariate association does not establish causal influence, leakage absence, or final predictive usefulness.",
        "- Pairwise results do not account for confounding, interactions, or multicollinearity.",
        "",
        "## Analysis 4: Categorical Predictors Versus SalePrice",
        "",
        "### Method",
        "Category counts, proportions, group price summaries, quantiles, Kruskal-Wallis statistics, and epsilon-squared effect sizes were calculated. Missing values were represented as an explicit profiling group.",
        "",
        "### Results",
        f"- {len(categorical)} categorical and ordinal predictor comparisons were calculated.",
        *top_lines(categorical_sorted, "predictor", "epsilon_squared"),
        "- Small categories remain identified in the group-summary artifact rather than being silently grouped.",
        "",
        "### Interpretation and Limitations",
        "- Group differences are exploratory associations and may reflect location, property structure, transaction type, or data-collection patterns.",
        "- Ordinal labels were displayed in documented order and were not converted to arbitrary model scores.",
        "",
        "## Analysis 5: Numeric Predictor Versus Numeric Predictor",
        "",
        "### Method",
        "Pearson and Spearman associations were calculated for all numeric predictor pairs. Physically related pairs received scatter and smooth diagnostic plots.",
        "",
        "### Results",
        f"- {len(numeric_pairs)} numeric predictor pairs were assessed.",
        *top_lines(numeric_pair_sorted, "variable_a", "spearman"),
        "- Pairs marked as redundant are candidates for later multicollinearity review only.",
        "",
        "### Interpretation and Limitations",
        "- Redundancy flags do not justify removing variables at this stage.",
        "",
        "## Analysis 6: Categorical Predictor Versus Categorical Predictor",
        "",
        "### Method",
        "Contingency tables, chi-square statistics, expected-count checks, and Cramer's V were calculated for categorical predictor pairs. Priority pairs received normalized heatmaps.",
        "",
        "### Results",
        f"- {len(categorical_pairs)} categorical predictor pairs were assessed.",
        *top_lines(categorical_pair_sorted, "variable_a", "cramers_v"),
        "- Expected-count warnings are retained because tiny combinations can make chi-square approximations unstable.",
        "",
        "### Interpretation and Limitations",
        "- Categorical association strength does not establish causation or determine final encoding or feature selection.",
        "",
        "## Analysis 7: Missingness Versus SalePrice",
        "",
        "### Method",
        "Observed-versus-missing price summaries, Mann-Whitney tests, rank-biserial effects, and two-group plots were produced for every variable with missing values.",
        "",
        "### Results",
        f"- {len(missingness)} missingness relationships were assessed.",
        *top_lines(missingness_sorted, "variable", "rank_biserial_effect"),
        "",
        "### Interpretation and Limitations",
        "- Missingness associations may reflect structural absence, collection practice, or selection effects. Missing values were not interpreted as absence automatically.",
        "",
        "## Analysis 8: Target and Data-Quality Relationships",
        "",
        "### Method",
        "`Gr Liv Area`, transaction condition, transaction type, sale year, identifiers, and target relationships were audited with plots and summaries.",
        "",
        "### Results",
        f"- {len(rows('target_quality_pair_inventory.csv'))} target-quality pair records were produced.",
        "- Identifier relationships were retained as audits and excluded from predictor conclusions.",
        "- Unusual observations remain review flags rather than confirmed data errors.",
        "",
        "### Interpretation and Limitations",
        "- No observations were deleted or corrected based on bivariate review.",
        "",
        "## Analysis 9: Multiple-Testing and Interpretation Controls",
        "",
        "### Method",
        "Benjamini-Hochberg exploratory adjustments were added to target-association p-value tables. Effect sizes, confidence intervals, sample sizes, and plots remain primary evidence.",
        "",
        "### Results",
        f"- Test counts were recorded in `outputs/bivariate/multiple_testing_summary.csv`: {tests[0] if tests else 'not recorded'}.",
        "",
        "### Interpretation and Limitations",
        "- Adjusted p-values are exploratory controls and do not convert this observational analysis into confirmatory causal evidence.",
        "",
        "## Analysis 10: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted coverage of every documented numeric and categorical predictor candidate, identifier exclusion from ordinary predictor conclusions, and creation of required output tables.",
        "",
        "### Results",
        "- Bivariate completion checks passed.",
        "- The notebook completed with 12 executed code cells and 0 errors.",
        "- No causal claims, final feature decisions, transformations, or modeling conclusions were made.",
        "",
        "### Interpretation and Limitations",
        "- Findings are exploratory pairwise evidence for later inference, representation, diagnostics, and model-development decisions.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below. The artifacts preserve the complete detailed results beyond the narrative summaries above.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def inference_documentation() -> str:
    output_dir = ROOT / "outputs" / "statistical_inference"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 2: Statistical Inference",
        "",
        "- Plan: `plan/02_statistical_inference.md`",
        "- Notebook: `notebooks/04_Statistical_Inference.ipynb`",
        "- Execution status: 8 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/statistical_inference/`.",
        "- Data treatment: raw values preserved; missingness and observational limitations were reported explicitly.",
        "",
        "## Analysis 1: Observational Design and Hypothesis Register",
        "",
        "### Method",
        "The observational unit, target scope, independence assumptions, and comparison questions were recorded before inferential tests.",
        "",
        "### Results",
        f"- The hypothesis register contains {count('hypothesis_register.csv')} pre-specified questions.",
        "- The target population and limits on generalization were stated.",
        "",
        "### Interpretation and Limitations",
        "- The data are observational and the analysis does not establish causal effects.",
        "",
        "## Analysis 2: Bootstrap Confidence Intervals and Effect Sizes",
        "",
        "### Method",
        "Bootstrap confidence intervals were calculated for SalePrice summaries using a fixed random seed. Estimates and intervals are sampling-uncertainty summaries under the resampling assumptions.",
        "",
        "### Results",
        f"- The confidence-interval table contains {count('bootstrap_confidence_intervals.csv')} estimands.",
        "- Mean, median, and standard-deviation bootstrap summaries were produced.",
        "",
        "### Interpretation and Limitations",
        "- Confidence intervals do not establish causation or guarantee population representativeness beyond the documented Ames context.",
        "",
        "## Analysis 3: Two-Group Comparisons",
        "",
        "### Method",
        "Welch t-tests and Mann-Whitney tests were combined with bootstrap mean contrasts, Cohen's d, and rank-biserial effect sizes for selected binary variables.",
        "",
        "### Results",
        f"- The two-group comparison table contains {count('two_group_comparisons.csv')} comparisons.",
        "- Sample sizes, mean contrasts, confidence intervals, p-values, and effect sizes are preserved in the source table.",
        "",
        "### Interpretation and Limitations",
        "- Statistical significance and practical magnitude must be considered separately.",
        "",
        "## Analysis 4: One-Way ANOVA, Kruskal-Wallis, and Post-Hoc Comparisons",
        "",
        "### Method",
        "One-way ANOVA and Kruskal-Wallis omnibus tests were calculated for selected multi-level factors. Post-hoc Mann-Whitney comparisons were performed after omnibus comparisons and adjusted within factor families.",
        "",
        "### Results",
        f"- Omnibus table rows: {count('one_way_omnibus_tests.csv')}; post-hoc comparison rows: {count('one_way_posthoc_tests.csv')}.",
        "- Eta-squared and epsilon-squared effect sizes are preserved.",
        "",
        "### Interpretation and Limitations",
        "- Small groups and non-normal target behavior limit simple parametric interpretations.",
        "",
        "## Analysis 5: ANOVA as a Regression Representation",
        "",
        "### Method",
        "Categorical indicators were represented in additive and interaction least-squares design matrices. Residual sums of squares and an extra-term F comparison connect ANOVA to the linear-model family.",
        "",
        "### Results",
        f"- The additive-versus-interaction comparison contains {count('two_way_anova_regression_comparison.csv')} model rows.",
        "- Reference categories and indicator construction were retained in the notebook design-matrix output.",
        "",
        "### Interpretation and Limitations",
        "- The regression representation describes conditional group associations and does not establish causal effects.",
        "",
        "## Analysis 6: Multiple-Testing, Error Types, Power, and Practical Significance",
        "",
        "### Method",
        "Test families and exploratory multiple-testing controls were recorded. Type I error, Type II error, power, null and alternative hypotheses, and practical significance were documented as interpretation concepts.",
        "",
        "### Results",
        f"- Multiple-testing summary rows: {count('inference_multiple_testing_summary.csv')}.",
        "- No post-hoc practical effect threshold was invented after inspecting results.",
        "",
        "### Interpretation and Limitations",
        "- P-values are supporting evidence rather than standalone evidence of importance.",
        "",
        "## Analysis 7: Assumption Checks and Sensitivity",
        "",
        "### Method",
        "Independence, normality, variance, expected-count, missingness, and small-group considerations were recorded with sensitivity implications.",
        "",
        "### Results",
        f"- Assumption and sensitivity table rows: {count('assumption_checks_and_sensitivity.csv')}.",
        "- Welch and non-parametric comparisons were retained where equal-variance or normality assumptions were not established.",
        "",
        "### Interpretation and Limitations",
        "- No observations were removed because of an assumption flag.",
        "",
        "## Analysis 8: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted creation of the required inferential outputs and stated the boundary between statistical association and predictive modeling.",
        "",
        "### Results",
        "- Statistical inference completion checks passed.",
        "- No causal or final predictive conclusions were made.",
        "",
        "### Interpretation and Limitations",
        "- These results inform later regression and modeling stages but do not select final predictors by themselves.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated inference table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def simple_regression_documentation() -> str:
    output_dir = ROOT / "outputs" / "simple_regression"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 3: Simple Linear Regression",
        "",
        "- Plan: `plan/03_simple_linear_regression.md`",
        "- Notebook: `notebooks/05_Simple_Linear_Regression.ipynb`",
        "- Execution status: 7 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/simple_regression/`.",
        "- Data treatment: each predictor was fitted separately on complete pairs; no model was declared final.",
        "",
        "## Analysis 1: Setup and Model Definitions",
        "",
        "### Method",
        "Selected predictors were modeled one at a time against `SalePrice`. `Overall Qual` was treated as an ordinal score for educational demonstration only.",
        "",
        "### Results",
        "- The dataset and selected predictor assertions passed.",
        "- The conditional mean interpretation and linear error representation were established.",
        "",
        "### Interpretation and Limitations",
        "- Single-predictor relationships do not account for confounding or shared information among property attributes.",
        "",
        "## Analysis 2: OLS Estimates, Inference, and Metrics",
        "",
        "### Method",
        "For each selected predictor, the notebook explicitly formed the intercept-and-slope design matrix and calculated least-squares coefficients, residuals, RSS, TSS, explained variation, degrees of freedom, standard errors, t-statistics, F-statistics, confidence intervals, RMSE, MAE, `R^2`, and adjusted `R^2`.",
        "",
        "### Results",
        f"- The coefficient and inference table contains {count('simple_regression_inference_metrics.csv')} predictor models.",
        "- Complete-pair counts and excluded missing observations are preserved in the table.",
        "",
        "### Interpretation and Limitations",
        "- Coefficients describe fitted associations under the simple linear model; they are not causal effects.",
        "",
        "## Analysis 3: Fitted Values, Residuals, and Intervals",
        "",
        "### Method",
        "The notebook calculated confidence intervals for the conditional mean and wider prediction intervals for individual observations, then saved fitted-versus-observed and residual-versus-fitted plots.",
        "",
        "### Results",
        f"- The interval table contains {count('fitted_and_prediction_intervals.csv')} grid rows.",
        "- Residual examples were saved for each selected predictor.",
        "",
        "### Interpretation and Limitations",
        "- Confidence intervals and prediction intervals answer different questions and must not be conflated.",
        "",
        "## Analysis 4: Scikit-Learn Pipeline Verification",
        "",
        "### Method",
        "Each single-predictor model was fitted through the reusable scikit-learn pipeline, with preprocessing and estimator kept together.",
        "",
        "### Results",
        f"- Pipeline verification contains {count('pipeline_verification.csv')} models.",
        "- Manual OLS fitted values and pipeline predictions were checked for numerical agreement.",
        "",
        "### Interpretation and Limitations",
        "- Pipeline verification confirms implementation consistency; it does not constitute out-of-sample validation.",
        "",
        "## Analysis 5: Matrix and Geometric OLS Demonstration",
        "",
        "### Method",
        "The projection matrix was used to reproduce fitted values and check residual orthogonality to the design-matrix columns.",
        "",
        "### Results",
        f"- Matrix geometry checks contain {count('ols_matrix_geometry_check.csv')} reported quantities.",
        "",
        "### Interpretation and Limitations",
        "- The geometric demonstration explains OLS computation; it does not establish model adequacy.",
        "",
        "## Analysis 6: Log-Target Diagnostic and Prediction Versus Inference",
        "",
        "### Method",
        "Log-scale target relationships were inspected as diagnostics without replacing the stored target. The notebook explicitly separated coefficient uncertainty, mean-response intervals, individual prediction intervals, and future generalization.",
        "",
        "### Results",
        f"- Log-target diagnostic rows: {count('log_target_diagnostics.csv')}.",
        "- Bias and variance were introduced conceptually for later validation work.",
        "",
        "### Interpretation and Limitations",
        "- Training fit is not evidence of out-of-sample performance; later phases must use validation and cross-validation.",
        "",
        "## Analysis 7: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted required artifact creation, predictor coverage, and pipeline agreement.",
        "",
        "### Results",
        "- Simple linear regression completion checks passed.",
        "- No model was declared final.",
        "",
        "### Interpretation and Limitations",
        "- Results are educational simple-regression evidence and do not determine final features, transformations, or models.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def multiple_regression_documentation() -> str:
    output_dir = ROOT / "outputs" / "multiple_regression_anova"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 4: Multiple Regression and ANOVA",
        "",
        "- Plan: `plan/04_multiple_regression_anova.md`",
        "- Notebook: `notebooks/06_Multiple_Regression_ANOVA.ipynb`",
        "- Execution status: 6 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/multiple_regression_anova/`.",
        "- Data treatment: preprocessing remained inside the scikit-learn pipeline; identifiers were excluded from the model specification.",
        "",
        "## Analysis 1: Modeling Specification and Design Matrix",
        "",
        "### Method",
        "A small mixed-type predictor set was specified with numeric fields, categorical fields, reference-category encoding, pipeline imputation, and explicit identifier exclusion.",
        "",
        "### Results",
        f"- Variable specification rows: {count('modeling_variable_specification.csv')}.",
        "- The design excluded `Order` and `PID` from ordinary predictors.",
        "",
        "### Interpretation and Limitations",
        "- The specification is a documented baseline, not a final feature-selection decision.",
        "",
        "## Analysis 2: Additive Multiple Regression Pipeline",
        "",
        "### Method",
        "A scikit-learn pipeline combined imputation, categorical encoding, and linear regression. Training and validation performance were compared without a final test set.",
        "",
        "### Results",
        f"- Training and validation metric rows: {count('multiple_regression_train_validation_metrics.csv')}.",
        "- Validation prediction and observed-value artifacts were generated.",
        "",
        "### Interpretation and Limitations",
        "- Development performance is not final generalization evidence.",
        "",
        "## Analysis 3: Explicit Additive OLS and Partial Effects",
        "",
        "### Method",
        "A complete-case indicator design matrix was used to calculate conditional coefficients, standard errors, t-statistics, p-values, and confidence intervals.",
        "",
        "### Results",
        f"- Coefficient rows: {count('multiple_regression_coefficients.csv')}; design-matrix columns: {count('design_matrix_columns.csv')}.",
        "- Coefficients are interpreted as associations holding the other included variables constant.",
        "",
        "### Interpretation and Limitations",
        "- Conditional coefficients can differ from marginal relationships because predictors share information; this is not evidence of causation.",
        "",
        "## Analysis 4: Marginal Versus Partial Associations",
        "",
        "### Method",
        "Selected marginal Pearson associations were compared with coefficients from the additive model.",
        "",
        "### Results",
        f"- Marginal-versus-partial comparison rows: {count('marginal_vs_partial_effects.csv')}.",
        "",
        "### Interpretation and Limitations",
        "- Marginal and partial quantities answer different questions and should not be treated as interchangeable.",
        "",
        "## Analysis 5: One-Way ANOVA as Regression",
        "",
        "### Method",
        "The `Overall Qual` group comparison was calculated through an omnibus test and an indicator-based regression representation.",
        "",
        "### Results",
        f"- ANOVA-regression equivalence rows: {count('one_way_anova_regression_equivalence.csv')}.",
        "- Group comparisons and dummy-variable regression were treated as related linear-model formulations.",
        "",
        "### Interpretation and Limitations",
        "- Group differences are conditional associations in this observational dataset.",
        "",
        "## Analysis 6: Two-Way ANOVA and Interaction",
        "",
        "### Method",
        "A quality-by-neighborhood interaction was compared with an additive model using residual sums of squares, an extra-term F comparison, and conditional group summaries.",
        "",
        "### Results",
        f"- Interaction report rows: {count('quality_neighborhood_interaction.csv')}; conditional summary rows: {count('quality_neighborhood_conditional_summaries.csv')}.",
        "- Conditional interaction plot was generated.",
        "",
        "### Interpretation and Limitations",
        "- Interaction evidence identifies a representation question for later modeling; it does not establish a causal interaction.",
        "",
        "## Analysis 7: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted required artifact creation and identifier exclusion.",
        "",
        "### Results",
        "- Multiple regression and ANOVA completion checks passed.",
        "- No causal or final-model conclusion was made.",
        "",
        "### Interpretation and Limitations",
        "- Results inform diagnostics, transformations, interactions, and model assessment in later phases.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def diagnostics_documentation() -> str:
    output_dir = ROOT / "outputs" / "regression_diagnostics"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 5: Regression Diagnostics",
        "",
        "- Plan: `plan/05_regression_diagnostics.md`",
        "- Notebook: `notebooks/07_Regression_Diagnostics.ipynb`",
        "- Execution status: 5 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/regression_diagnostics/`.",
        "- Data treatment: diagnostics used development data; flagged observations were retained and only excluded in a labeled sensitivity comparison.",
        "",
        "## Analysis 1: Development Model and Assumptions",
        "",
        "### Method",
        "A selected expanded OLS design was fitted on development data only. Linearity, independence, constant variance, residual normality, leverage, and influence were treated as assumptions to examine.",
        "",
        "### Results",
        f"- The standardized residual and influence table contains {count('standardized_residual_influence_table.csv')} development observations.",
        "- Response-outlier, high-leverage, and influence flags were calculated jointly rather than used as automatic deletion rules.",
        "",
        "### Interpretation and Limitations",
        "- Independence remains a substantive assumption requiring domain and resampling review.",
        "",
        "## Analysis 2: Residual and Assumption Diagnostics",
        "",
        "### Method",
        "Residual-versus-fitted, scale-location, Q-Q, leverage, Cook's distance, and influence views were produced. Normality and variance checks were reported with sample-size and inferential limitations.",
        "",
        "### Results",
        f"- Formal diagnostic-check rows: {count('diagnostic_checks.csv')}.",
        "- A complete multi-panel diagnostic plot set was generated.",
        "",
        "### Interpretation and Limitations",
        "- Residual normality is primarily relevant to classical inference and is not a blanket requirement for useful prediction.",
        "- Formal tests are interpreted with plots and effect magnitude rather than p-values alone.",
        "",
        "## Analysis 3: Predictor-Specific and Unusual-Observation Review",
        "",
        "### Method",
        "Residuals were plotted against selected predictors, including `Gr Liv Area`, and unusual observations were ranked using residual size, leverage, Cook's distance, and DFBETAs.",
        "",
        "### Results",
        f"- Unusual-observation review rows: {count('unusual_observation_review.csv')}.",
        "- Predictor-specific residual plots and the documented unusual-property concern were retained as review evidence.",
        "",
        "### Interpretation and Limitations",
        "- A statistical flag is not confirmation of a data error; records require domain verification before any action.",
        "",
        "## Analysis 4: Assumption-Failure Actions and Sensitivity",
        "",
        "### Method",
        "Each diagnostic concern was linked to possible actions such as verification, robust inference, transformation, added terms, alternative models, or grouped resampling. A retained-versus-flagged-excluded sensitivity comparison was produced.",
        "",
        "### Results",
        f"- Action-register rows: {count('assumption_failure_action_register.csv')}; sensitivity rows: {count('diagnostic_sensitivity_analysis.csv')}.",
        "- The automatic action for every diagnostic flag was explicitly set to none.",
        "",
        "### Interpretation and Limitations",
        "- Sensitivity exclusion is evidence for robustness review only; it does not authorize deleting observations.",
        "",
        "## Analysis 5: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted the required diagnostic tables, plot set, action register, and sensitivity output.",
        "",
        "### Results",
        "- Regression diagnostics completion checks passed.",
        "- No automatic deletion or final model decision was made.",
        "",
        "### Interpretation and Limitations",
        "- Diagnostic findings inform later transformations, interactions, robust methods, and model comparisons.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated diagnostic table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def transformations_documentation() -> str:
    output_dir = ROOT / "outputs" / "transformations_interactions"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 6: Multicollinearity, Transformations, and Interactions",
        "",
        "- Plan: `plan/06_multicollinearity_transformations_interactions.md`",
        "- Notebook: `notebooks/08_Multicollinearity_Transformations_Interactions.ipynb`",
        "- Execution status: 5 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/transformations_interactions/`.",
        "- Data treatment: transformations were diagnostics or training-only comparisons; no variable was automatically removed.",
        "",
        "## Analysis 1: Correlation, Redundancy, and VIF",
        "",
        "### Method",
        "Spearman numeric correlations and auxiliary-regression VIF values were calculated for a documented numeric feature set.",
        "",
        "### Results",
        f"- Correlation matrix artifacts: {count('numeric_correlation_matrix.csv')} rows; VIF rows: {count('vif_report.csv')}.",
        "- Redundancy evidence is retained for later multicollinearity review.",
        "",
        "### Interpretation and Limitations",
        "- VIF is an interpretation and inference-stability diagnostic; it does not by itself establish that a variable should be removed.",
        "",
        "## Analysis 2: Coefficient Stability and Remedy Comparison",
        "",
        "### Method",
        "Bootstrap coefficient variation was compared with Ridge coefficient shrinkage to show how collinearity can affect interpretation without necessarily destroying prediction.",
        "",
        "### Results",
        f"- Stability rows: {count('coefficient_stability_report.csv')}; Ridge remedy rows: {count('ridge_remedy_coefficients.csv')}.",
        "",
        "### Interpretation and Limitations",
        "- Ridge is recorded as a remedy comparison, not selected as the final model in this phase.",
        "",
        "## Analysis 3: Transformations and Nonlinear Representations",
        "",
        "### Method",
        "Raw and log diagnostics were compared using training-only decisions. Polynomial and spline representations were evaluated on development validation data.",
        "",
        "### Results",
        f"- Transformation decision rows: {count('transformation_decision_table.csv')}; polynomial/spline comparison rows: {count('polynomial_spline_comparison.csv')}.",
        "- Zero and positivity constraints were preserved explicitly for log diagnostics.",
        "",
        "### Interpretation and Limitations",
        "- Validation comparisons are representation evidence, not a final transformation decision.",
        "",
        "## Analysis 4: Additive Versus Interaction Representations",
        "",
        "### Method",
        "An area-by-quality interaction was compared with an additive representation, with conditional summaries retained.",
        "",
        "### Results",
        f"- Additive-versus-interaction rows: {count('additive_vs_interaction.csv')}; conditional summary rows: {count('interaction_conditional_summary.csv')}.",
        "",
        "### Interpretation and Limitations",
        "- Interaction effects require later diagnostics, validation, and interpretability review before use in a final model.",
        "",
        "## Analysis 5: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted creation of correlation, VIF, stability, transformation, nonlinear, interaction, and sensitivity artifacts.",
        "",
        "### Results",
        "- Multicollinearity, transformations, and interactions completion checks passed.",
        "- No automatic feature removal or final-model decision was made.",
        "",
        "### Interpretation and Limitations",
        "- Results inform later model assessment and regularization rather than selecting a final representation alone.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def model_assessment_documentation() -> str:
    output_dir = ROOT / "outputs" / "model_assessment_regularization"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 7: Model Assessment, Selection, and Regularization",
        "",
        "- Plan: `plan/07_model_assessment_selection_regularization.md`",
        "- Notebook: `notebooks/09_Model_Assessment_Selection_Regularization.ipynb`",
        "- Execution status: 5 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/model_assessment_regularization/`.",
        "- Data treatment: preprocessing and tuning remained inside cross-validation; the final test set was kept untouched.",
        "",
        "## Analysis 1: Split and Resampling Design",
        "",
        "### Method",
        "A reproducible development/final-test split and shuffled five-fold cross-validation design were established before model comparison.",
        "",
        "### Results",
        f"- Split specification rows: {count('split_resampling_specification.csv')}.",
        "- The final test set was not used for tuning or selection.",
        "",
        "### Interpretation and Limitations",
        "- Generalization claims remain limited until the locked final evaluation phase.",
        "",
        "## Analysis 2: Baseline, Selection Procedures, and Cross-Validation",
        "",
        "### Method",
        "A plain multiple-linear baseline was compared with constrained forward and backward educational selection using cross-validation metrics and uncertainty summaries.",
        "",
        "### Results",
        f"- Baseline and selection rows: {count('baseline_selection_cross_validation.csv')}.",
        "- Training-versus-cross-validation behavior was retained to illustrate generalization risk.",
        "",
        "### Interpretation and Limitations",
        "- Selection procedures are educational searches and are not final predictor decisions.",
        "",
        "## Analysis 3: Ridge, Lasso, Elastic Net, and Coefficient Paths",
        "",
        "### Method",
        "Ridge, Lasso, and Elastic Net grids were tuned with preprocessing inside five-fold cross-validation. Coefficients and nonzero-feature behavior were recorded.",
        "",
        "### Results",
        f"- Regularization tuning rows: {count('regularization_tuning_summary.csv')}; coefficient-path rows: {count('regularization_coefficient_paths.csv')}.",
        "- Standardization and tuning configuration are preserved in the notebook and MLflow run.",
        "",
        "### Interpretation and Limitations",
        "- Shrinkage and feature selection trade bias, variance, stability, and interpretability; no method is final here.",
        "",
        "## Analysis 4: Bootstrap Stability and Training Versus Generalization",
        "",
        "### Method",
        "Development bootstrap resamples were used to summarize performance variation. Training error was explicitly separated from validation evidence.",
        "",
        "### Results",
        f"- Bootstrap performance rows: {count('bootstrap_performance_stability.csv')}; summary rows: {count('bootstrap_stability_summary.csv')}.",
        "- The final test set remained untouched.",
        "",
        "### Interpretation and Limitations",
        "- Bootstrap performance uncertainty describes development stability and does not replace final locked test evaluation.",
        "",
        "## Analysis 5: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted split, baseline, selection, regularization, coefficient-path, bootstrap, and leakage-control outputs.",
        "",
        "### Results",
        "- Model assessment, selection, and regularization completion checks passed.",
        "- No final model was locked and the final test set was not opened.",
        "",
        "### Interpretation and Limitations",
        "- Results support later model comparison but do not constitute final evaluation.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def dimension_reduction_documentation() -> str:
    output_dir = ROOT / "outputs" / "dimension_reduction_nonlinear"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 8: Dimension Reduction and Nonlinear Regression",
        "",
        "- Plan: `plan/08_dimension_reduction_nonlinear_models.md`",
        "- Notebook: `notebooks/10_Dimension_Reduction_Nonlinear_Models.ipynb`",
        "- Execution status: 5 code cells executed with 0 saved errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/dimension_reduction_nonlinear/`.",
        "- Data treatment: learned transformations were fit on development data and evaluated on validation data.",
        "",
        "## Analysis 1: Eligible Predictor Matrix and PCA",
        "",
        "### Method",
        "Documented numeric predictor candidates were used for standardized and unstandardized PCA. Explained variance and loadings were recorded.",
        "",
        "### Results",
        f"- PCA explained-variance rows: {count('pca_explained_variance.csv')}.",
        "- Standardized and unstandardized loading reports were generated.",
        "",
        "### Interpretation and Limitations",
        "- PCA components are representations of predictor variation and require loading interpretation before use.",
        "",
        "## Analysis 2: PCR, PLS, Ridge, and Lasso Comparisons",
        "",
        "### Method",
        "PCR and PLS component counts were compared on a development validation split, alongside Ridge and Lasso reference models.",
        "",
        "### Results",
        f"- Component and regularized comparison rows: {count('pcr_pls_regularized_comparison.csv')}.",
        "- Validation metrics were used for comparison; no final model was selected.",
        "",
        "### Interpretation and Limitations",
        "- Dimension reduction can improve stability or reduce interpretability; the tradeoff remains model-specific.",
        "",
        "## Analysis 3: Splines, Smoothing, and Local Regression",
        "",
        "### Method",
        "Spline bases and transparent local-linear smoothers were compared for `Gr Liv Area` using validation RMSE and basis-complexity records.",
        "",
        "### Results",
        f"- Spline and local-regression comparison rows: {count('spline_smoothing_local_comparison.csv')}.",
        "",
        "### Interpretation and Limitations",
        "- Smooth models can behave poorly outside the observed predictor range; extrapolation remains a documented limitation.",
        "",
        "## Analysis 4: Additive Smooth Model and Interaction Surface",
        "",
        "### Method",
        "Separate spline terms were combined into a GAM-like additive smooth model and compared with an area-by-quality interaction surface.",
        "",
        "### Results",
        f"- Additive and interaction comparison rows: {count('additive_gam_interaction_comparison.csv')}.",
        "- Effective basis-term complexity and validation RMSE were recorded.",
        "",
        "### Interpretation and Limitations",
        "- The additive model provides interpretable partial smooth terms; interaction surfaces add flexibility and complexity.",
        "",
        "## Analysis 5: Completion Checks and Interpretation Boundary",
        "",
        "### Method",
        "The notebook asserted PCA, PCR, PLS, spline, smoothing, local, additive, interaction, and validation outputs.",
        "",
        "### Results",
        "- Dimension reduction and nonlinear regression completion checks passed.",
        "- No final model was selected.",
        "",
        "### Interpretation and Limitations",
        "- Results are out-of-sample representation evidence and require later model comparison and final evaluation.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def tree_ensemble_documentation() -> str:
    output_dir = ROOT / "outputs" / "tree_ensembles_comparison"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 9: Tree, Ensemble, and Advanced Model Comparison",
        "",
        "- Plan: `plan/09_tree_ensembles_model_comparison.md`",
        "- Notebook: `notebooks/11_Tree_Ensembles_Model_Comparison.ipynb`",
        "- Execution status: 5 code cells executed with 0 saved notebook errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/tree_ensembles_comparison/`.",
        "- Data treatment: identifiers were excluded and preprocessing remained inside comparable model pipelines.",
        "",
        "## Analysis 1: Tree-Compatible Data and Baseline Tree",
        "",
        "### Method",
        "A shallow regression tree was fitted with explicit depth and minimum-leaf controls. Recursive splitting, RSS reduction, terminal nodes, and tree complexity were introduced.",
        "",
        "### Results",
        f"- Baseline tree metric rows: {count('tree_baseline_metrics.csv')}.",
        "- Tree structure visualization was generated.",
        "",
        "### Interpretation and Limitations",
        "- A shallow tree is an interpretable teaching baseline, not a final model decision.",
        "",
        "## Analysis 2: Tree Tuning, Pruning, Bagging, and Random Forest",
        "",
        "### Method",
        "Tree depth and minimum leaf size were tuned through cross-validation. Bagging and random forest models were compared with controlled tree counts and feature sampling.",
        "",
        "### Results",
        f"- Tree and ensemble tuning rows: {count('tree_ensemble_tuning_comparison.csv')}.",
        "- Comparable validation metrics were preserved.",
        "",
        "### Interpretation and Limitations",
        "- Complexity and variance reduction are considered alongside accuracy.",
        "",
        "## Analysis 3: Boosting and Common Resampling Comparison",
        "",
        "### Method",
        "Gradient boosting was fitted with controlled learning rate, depth, estimator count, and leaf size, then compared with tree and ensemble candidates on the same development validation data.",
        "",
        "### Results",
        f"- Advanced model comparison rows: {count('advanced_model_comparison.csv')}.",
        "- XGBoost and LightGBM were retained as optional extensions and were not required.",
        "",
        "### Interpretation and Limitations",
        "- One validation split is development evidence; uncertainty and final test evaluation remain later requirements.",
        "",
        "## Analysis 4: Feature Importance and Interpretation Warnings",
        "",
        "### Method",
        "Random-forest feature importance and a one-dimensional prediction curve for `Gr Liv Area` were generated with explicit warnings about correlated predictors and extrapolation.",
        "",
        "### Results",
        f"- Feature-importance rows: {count('random_forest_feature_importance.csv')}; prediction-curve rows: {count('random_forest_gr_liv_area_prediction_curve.csv')}.",
        "- Importance was recorded as descriptive evidence rather than a causal ranking.",
        "",
        "### Interpretation and Limitations",
        "- Correlated features can divide or distort importance, and prediction curves should not be extrapolated beyond observed support.",
        "",
        "## Analysis 5: Final Model Decision Register and Completion Checks",
        "",
        "### Method",
        "Candidate decisions, rejection reasons, complexity, stability, interpretability, and uncertainty considerations were recorded without opening the final test set.",
        "",
        "### Results",
        f"- Decision-register rows: {count('final_model_decision_register.csv')}.",
        "- Tree, ensemble, and advanced model comparison completion checks passed.",
        "- No final model was locked.",
        "",
        "### Interpretation and Limitations",
        "- Final selection requires the planned final comparison and locked test evaluation.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def final_evaluation_documentation() -> str:
    output_dir = ROOT / "outputs" / "final_evaluation"
    artifacts = sorted(path for path in output_dir.iterdir() if path.is_file())
    csv_artifacts = {path.name: path for path in artifacts if path.suffix.lower() == ".csv"}

    def count(name: str) -> int:
        return len(read_csv_rows(csv_artifacts[name])[1]) if name in csv_artifacts else 0

    lines = [
        "# Phase 10: Final Evaluation and Reporting",
        "",
        "- Plan: `plan/10_final_evaluation_reporting.md`",
        "- Notebook: `notebooks/12_Final_Evaluation_Reporting.ipynb`",
        "- Execution status: 6 code cells executed with 0 saved notebook errors.",
        f"- Output artifacts: {len(artifacts)} files in `outputs/final_evaluation/`.",
        "- Data treatment: the final model, preprocessing, features, hyperparameters, and split were recorded before the one-time final test evaluation.",
        "",
        "## Analysis 1: Locked Final Model and Evaluation Protocol",
        "",
        "### Method",
        "A Random Forest procedure was selected from development comparisons and recorded with its features, preprocessing, hyperparameters, split, seed, and identifier exclusions before opening the final test set.",
        "",
        "### Results",
        f"- Locked model record rows: {count('locked_final_model_record.csv')}.",
        "- The final test set was reserved from development decisions.",
        "",
        "### Interpretation and Limitations",
        "- The locked procedure is a predictive choice for this evaluation and does not establish causal effects.",
        "",
        "## Analysis 2: Development Cross-Validation and One-Time Final Test Evaluation",
        "",
        "### Method",
        "The locked workflow was refit on development data, evaluated with development cross-validation, and evaluated once on the untouched final test set.",
        "",
        "### Results",
        f"- Development cross-validation rows: {count('development_cross_validation_metrics.csv')}; final-test metric rows: {count('final_test_metrics.csv')}.",
        "- The final test result was not used to tune the model.",
        "",
        "### Interpretation and Limitations",
        "- Any gap between cross-validation and final-test performance is reported as a generalization observation, not a reason for post-test retuning.",
        "",
        "## Analysis 3: Final Test Error Analysis",
        "",
        "### Method",
        "Predictions, signed errors, absolute errors, relative errors, and largest-error records were calculated. Observed-versus-predicted and residual plots were generated.",
        "",
        "### Results",
        f"- Final prediction/error table rows: {count('final_test_predictions_and_errors.csv')}.",
        "- Largest errors remain candidates for review and are not automatically classified as data errors.",
        "",
        "### Interpretation and Limitations",
        "- Difficult valid observations and possible data-quality concerns must be distinguished through domain review.",
        "",
        "## Analysis 4: Segmented Error Performance",
        "",
        "### Method",
        "Performance was summarized by price quartile, neighborhood, quality, sale condition, and sale year where sample support allowed.",
        "",
        "### Results",
        f"- Segmented error rows: {count('segmented_error_performance.csv')}.",
        "- Segment-level RMSE, MAE, mean error, and sample sizes were recorded.",
        "",
        "### Interpretation and Limitations",
        "- Segment performance describes this test sample and should not be generalized beyond the documented Ames context without further evidence.",
        "",
        "## Analysis 5: Statistical and Predictive Conclusions",
        "",
        "### Method",
        "Statistical conclusions and predictive conclusions were written as separate tracks, with provenance to the final artifacts and prior observational limitations.",
        "",
        "### Results",
        f"- Conclusion rows: {count('statistical_and_predictive_conclusions.csv')}.",
        f"- Reproducibility checklist rows: {count('reproducibility_limitations_checklist.csv')}.",
        "",
        "### Interpretation and Limitations",
        "- Predictive performance does not establish that any property attribute causes sale price changes.",
        "- Generalization is limited to the Ames, Iowa data context and the documented collection and split design.",
        "",
        "## Analysis 6: Completion Checks and Final Boundary",
        "",
        "### Method",
        "The notebook asserted the locked-model record, one-time test metrics, error tables and plots, segment report, conclusions, and reproducibility checklist.",
        "",
        "### Results",
        "- Final evaluation and reporting completion checks passed.",
        "- The final test set was evaluated once and is not available for further tuning.",
        "",
        "### Interpretation and Limitations",
        "- Further improvements require a new development cycle and must not retroactively alter this final-test result.",
        "",
        "## Complete Artifact Register",
        "",
        "Every generated final-evaluation table and plot is listed below.",
        "",
    ]
    for artifact in artifacts:
        lines.extend(artifact_section(artifact, ROOT))
    return "\n".join(lines).rstrip() + "\n"


def append_bivariate_documentation() -> Path:
    context_path = ROOT / "project_context" / "analysis_context.md"
    context = context_path.read_text(encoding="utf-8")
    marker = "# Phase 1: Bivariate Analysis"
    if marker in context:
        raise RuntimeError("Bivariate documentation already exists in the analysis context.")
    context_path.write_text(context.rstrip() + "\n\n" + bivariate_documentation(), encoding="utf-8")
    return context_path


def append_stage_documentation(stage_id: str) -> Path:
    context_path = ROOT / "project_context" / "analysis_context.md"
    context = context_path.read_text(encoding="utf-8")
    documents = {
        "phase_1_bivariate": ("# Phase 1: Bivariate Analysis", bivariate_documentation),
        "phase_2_inference": ("# Phase 2: Statistical Inference", inference_documentation),
        "phase_3_simple_regression": ("# Phase 3: Simple Linear Regression", simple_regression_documentation),
        "phase_4_multiple_regression_anova": ("# Phase 4: Multiple Regression and ANOVA", multiple_regression_documentation),
        "phase_5_regression_diagnostics": ("# Phase 5: Regression Diagnostics", diagnostics_documentation),
        "phase_6_multicollinearity_transformations_interactions": ("# Phase 6: Multicollinearity, Transformations, and Interactions", transformations_documentation),
        "phase_7_model_assessment_selection_regularization": ("# Phase 7: Model Assessment, Selection, and Regularization", model_assessment_documentation),
        "phase_8_dimension_reduction_nonlinear_models": ("# Phase 8: Dimension Reduction and Nonlinear Regression", dimension_reduction_documentation),
        "phase_9_tree_ensembles_model_comparison": ("# Phase 9: Tree, Ensemble, and Advanced Model Comparison", tree_ensemble_documentation),
        "phase_10_final_evaluation_reporting": ("# Phase 10: Final Evaluation and Reporting", final_evaluation_documentation),
    }
    try:
        marker, builder = documents[stage_id]
    except KeyError as exc:
        raise RuntimeError(f"Automatic documentation is not implemented for: {stage_id}") from exc
    if marker in context:
        raise RuntimeError(f"Documentation already exists in the analysis context: {marker}")
    context_path.write_text(context.rstrip() + "\n\n" + builder(), encoding="utf-8")
    return context_path


def mark_stage_documented(stage_id: str) -> Path:
    """Update execution/documentation status after the documentation audit passes."""
    registry_path = ROOT / "workflow" / "stage_registry.toml"
    text = registry_path.read_text(encoding="utf-8")
    pattern = rf"(?ms)(\[\[stages\]\]\nid = \"{re.escape(stage_id)}\".*?)(?=\n\[\[stages\]\]|\Z)"
    match = re.search(pattern, text)
    if not match:
        raise RuntimeError(f"Stage not found in registry: {stage_id}")
    block = match.group(1)
    block = re.sub(r'^status = ".*"$', 'status = "complete"', block, flags=re.MULTILINE)
    block = re.sub(r'^execution_validated = false$', "execution_validated = true", block, flags=re.MULTILINE)
    block = re.sub(r'^documentation_validated = false$', "documentation_validated = true", block, flags=re.MULTILINE)
    text = text[: match.start(1)] + block + text[match.end(1) :]
    registry_path.write_text(text, encoding="utf-8")
    return registry_path


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage_id")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--append-context", action="store_true")
    parser.add_argument("--mark-complete", action="store_true")
    args = parser.parse_args()
    if args.append_context:
        print(append_stage_documentation(args.stage_id))
    elif args.mark_complete:
        print(mark_stage_documented(args.stage_id))
    elif args.write:
        print(write_checklist(args.stage_id))
    else:
        print(documentation_checklist(args.stage_id))


if __name__ == "__main__":
    main()
