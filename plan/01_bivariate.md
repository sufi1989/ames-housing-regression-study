# Bivariate Analysis Plan

## Purpose

Examine pairwise relationships in the Ames Housing data through the finalized supervised-regression lens: understand how documented property attributes relate to the continuous `SalePrice` target and to one another before feature engineering and modeling.

Dataset context from `project_context/analysis_context.md`:

- Observations: 2,930
- Variables: 82
- Target: continuous `SalePrice`
- Predictor scope: variables documented as `predictor_candidate`
- Identifier scope: `Order` and `PID`; exclude from ordinary predictor relationships
- Missingness: preserve and analyze explicitly
- Full-row duplicate count from loading: 0

All variable meanings, roles, measurement classes, and ordinal orders must come from the authoritative data dictionary recorded in `project_context/analysis_context.md`. Do not replace documented meanings with name-based assumptions.

## Analysis Rules

- Use the original column names exactly.
- Do not modify, impute, remove, cap, encode, or transform the analysis dataset during profiling.
- Keep raw-scale relationships as the primary view.
- Use log-scale views only as additional diagnostics for strongly skewed positive variables or `SalePrice`.
- Report pairwise sample counts so missing-value handling is visible.
- Distinguish association from causation.
- Do not select final predictors solely from univariate or bivariate strength.
- Do not use `Order` or `PID` as ordinary predictors.
- Preserve rare categories and disclose any grouping used only for visualization.
- Treat unusual observations as review flags, not confirmed errors.

## 1. Pair Inventory

Create a pair-inventory table containing:

- Variable A
- Variable B
- Documented role of each variable
- Documented measurement type of each variable
- Pair type: numeric-numeric, numeric-categorical, categorical-categorical, or missingness-variable
- Number of complete pairs
- Number of excluded pairs caused by missingness
- Planned statistic and visualization

Confirm that every predictor-candidate variable is considered against `SalePrice` and that identifier fields are handled separately.

## 2. Numeric Predictors Versus SalePrice

For every documented numeric predictor candidate, including continuous and discrete fields:

- Calculate complete-pair count.
- Calculate Pearson correlation as a linear-association summary.
- Calculate Spearman correlation as a rank-based monotonic-association summary.
- Report confidence intervals or bootstrap intervals where practical.
- Plot a scatter plot with a transparent point layer.
- Add a simple smooth trend line for visual interpretation only.
- Compare the raw-scale relationship with a log-`SalePrice` diagnostic where appropriate.
- Inspect whether spread changes across the target range.
- Flag nonlinear, threshold-like, clustered, or heteroscedastic patterns for later work.

Priority numeric predictors include:

- `Lot Frontage`
- `Lot Area`
- `Mas Vnr Area`
- `BsmtFin SF 1`
- `BsmtFin SF 2`
- `Bsmt Unf SF`
- `Total Bsmt SF`
- `1st Flr SF`
- `2nd Flr SF`
- `Low Qual Fin SF`
- `Gr Liv Area`
- `Bsmt Full Bath`
- `Bsmt Half Bath`
- `Full Bath`
- `Half Bath`
- `Bedroom AbvGr`
- `Kitchen AbvGr`
- `TotRms AbvGrd`
- `Fireplaces`
- `Garage Yr Blt`
- `Garage Cars`
- `Garage Area`
- `Wood Deck SF`
- `Open Porch SF`
- `Enclosed Porch`
- `3Ssn Porch`
- `Screen Porch`
- `Pool Area`
- `Misc Val`
- `Year Built`
- `Year Remod/Add`
- `Mo Sold`
- `Yr Sold`

Do not interpret a large correlation as proof of predictive usefulness, causal influence, or absence of leakage.

## 3. Categorical Predictors Versus SalePrice

For every documented nominal or ordinal predictor candidate:

- Calculate complete-pair count and missing-pair count.
- Produce category counts and proportions used in the comparison.
- Report group mean, median, standard deviation, IQR, minimum, and maximum of `SalePrice`.
- Report within-category price quantiles where sample size is sufficient.
- Display box plots or violin plots with sample counts.
- Use the documented ordinal order for ordinal predictors.
- Keep missingness as a separate group for profiling and label it explicitly.
- Flag categories with small sample sizes before interpreting price differences.
- Use an omnibus group-comparison statistic where appropriate, such as Kruskal-Wallis for non-normal price distributions.
- Report an effect-size measure, not only a p-value.

Priority categorical predictors include:

- `MS SubClass`
- `MS Zoning`
- `Street`
- `Alley`
- `Lot Shape`
- `Land Contour`
- `Utilities`
- `Lot Config`
- `Land Slope`
- `Neighborhood`
- `Condition 1`
- `Condition 2`
- `Bldg Type`
- `House Style`
- `Overall Qual`
- `Overall Cond`
- `Roof Style`
- `Roof Matl`
- `Exterior 1st`
- `Exterior 2nd`
- `Mas Vnr Type`
- `Exter Qual`
- `Exter Cond`
- `Foundation`
- `Bsmt Qual`
- `Bsmt Cond`
- `Bsmt Exposure`
- `BsmtFin Type 1`
- `BsmtFin Type 2`
- `Heating`
- `Heating QC`
- `Central Air`
- `Electrical`
- `Kitchen Qual`
- `Functional`
- `Fireplace Qu`
- `Garage Type`
- `Garage Finish`
- `Garage Qual`
- `Garage Cond`
- `Paved Drive`
- `Pool QC`
- `Fence`
- `Misc Feature`
- `Sale Type`
- `Sale Condition`

For ordinal variables:

- Plot price summaries in documented order.
- Check whether price summaries generally increase or decrease with the documented order.
- Report violations of a monotonic pattern without forcing a trend.
- Do not convert ordinal labels to arbitrary numeric scores for modeling during this stage.

## 4. Numeric Predictor Versus Numeric Predictor

Assess pairwise relationships among documented numeric predictor candidates:

- Calculate Pearson and Spearman pairwise associations.
- Report complete-pair counts for each pair.
- Create a pairwise association table with the strongest positive and negative pairs.
- Visualize high-priority pairs with scatter plots and smooth trend lines.
- Prioritize physically related pairs such as:
  - `1st Flr SF` and `Gr Liv Area`
  - `Total Bsmt SF` and basement finished-area fields
  - `Garage Cars` and `Garage Area`
  - `Year Built` and `Year Remod/Add`
  - `Overall Qual` and other documented quality measures
- Flag redundant or near-duplicate measurements for later feature-selection review.
- Do not remove variables or make final feature decisions from pairwise association alone.

## 5. Categorical Predictor Versus Categorical Predictor

Assess pairwise relationships among documented categorical predictor candidates:

- Create contingency tables with counts.
- Create row-normalized and column-normalized proportions.
- Calculate chi-square association summaries where expected counts are adequate.
- Calculate Cramer's V or another appropriate effect-size measure.
- Display heatmaps for selected contingency tables.
- Identify category combinations with very small support.
- Preserve missing values as an explicit profiling level.
- Use documented ordinal order when an ordinal variable appears in a table.

Prioritize related fields such as:

- `MS Zoning` and `Neighborhood`
- `Bldg Type` and `House Style`
- `Garage Type` and `Garage Finish`
- `Garage Qual` and `Garage Cond`
- `Bsmt Qual` and `Bsmt Cond`
- `Exter Qual` and `Exter Cond`
- `Sale Type` and `Sale Condition`
- `Pool QC` and `Pool Area` availability patterns

## 6. Missingness Versus SalePrice

For every variable with meaningful missingness:

- Create a missingness indicator for profiling only.
- Compare `SalePrice` distributions for observed versus missing records.
- Report group counts, medians, IQRs, and effect sizes.
- Use a two-group plot for numeric variables and missing-versus-present price plots for categorical variables.
- Prioritize `Pool QC`, `Misc Feature`, `Alley`, `Fence`, `Mas Vnr Type`, `Fireplace Qu`, `Lot Frontage`, garage fields, and basement fields.
- Do not conclude that missingness means absence without using the documented domain meaning.
- Treat a relationship between missingness and `SalePrice` as an association that may reflect property structure, collection practice, or selection effects.

## 7. Target and Data-Quality Relationships

Use pairwise analysis to investigate potential quality concerns:

- `Gr Liv Area` versus `SalePrice`, including the five unusual observations noted by the authoritative data documentation.
- `Sale Condition` versus `SalePrice` for unusual or non-standard transactions.
- `Sale Type` versus `SalePrice` for transaction-specific patterns.
- `Yr Sold` versus `SalePrice` for time-period differences.
- Identifier-like fields versus `SalePrice` only as an audit, never as predictor evidence.
- Missingness indicators versus `SalePrice` for possible collection or structural effects.

Report observations and flags separately from decisions about removal or transformation.

## 8. Multiple-Testing and Interpretation Controls

- Report the number of pairwise tests performed.
- Distinguish exploratory p-values from confirmatory evidence.
- Apply a multiple-testing control when ranking many pairwise associations.
- Prefer effect sizes, confidence intervals, sample sizes, and plots over p-values alone.
- Flag results driven by tiny categories or extreme observations.
- Avoid causal language.
- Do not use the bivariate results as a final model-selection rule.

## 9. Deliverables

Produce:

- Pair inventory table
- Numeric-versus-`SalePrice` association table and plots
- Categorical-versus-`SalePrice` group summaries and plots
- Numeric-predictor pairwise association table
- Categorical-predictor contingency and association tables
- Missingness-versus-`SalePrice` summaries
- Target-focused quality investigation plots
- Pairwise sample-size and missingness report
- Effect-size and multiple-testing summary
- Interpretation report separating observations, quality flags, and unresolved questions

## Completion Criteria

The bivariate stage is complete when:

- Every documented predictor candidate has been examined against `SalePrice`.
- Numeric, categorical, ordinal, and missingness pair types have been covered.
- Identifier fields have been audited but excluded from predictor conclusions.
- Pairwise sample sizes and missingness are reported.
- Associations are reported with effect sizes and visual evidence.
- Potential nonlinearity, heteroscedasticity, redundancy, rare-category effects, and unusual transactions are documented.
- No causal claims, final feature decisions, transformations, or modeling conclusions are made.
