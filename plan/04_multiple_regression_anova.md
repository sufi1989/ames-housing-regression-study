# Multiple Regression and ANOVA Plan

## Scope

Cover Phases 4 and 5: multiple linear regression, categorical predictors, model matrices, partial effects, confounding, one-way and two-way ANOVA, and interactions.

## Guardrails

- Use only predictor candidates justified by the metadata and prior EDA.
- Exclude `Order` and `PID` from the ordinary design matrix.
- Freeze the modeling dataset definition before comparing models.
- Keep a separate inference track and predictive track.
- Do not interpret an adjusted coefficient as causal.

## Work Plan

1. Define a baseline multiple-regression specification using a small, documented feature set.
2. Build a reproducible design matrix for numeric, nominal, and ordinal fields. Record reference categories, missing-value handling, and all generated columns.
3. Fit an additive OLS model and interpret coefficients as conditional associations, explicitly explaining "holding other variables constant."
4. Compare marginal bivariate associations with partial effects to demonstrate confounding and shared information.
5. Fit one-way ANOVA as regression with a categorical factor and compare reference-group and omnibus interpretations.
6. Fit selected two-way ANOVA models with pre-specified interactions, including quality-by-neighborhood and transaction-condition examples where supported by sample sizes.
7. Test interaction terms using effect sizes and intervals, then plot conditional predictions rather than relying on a single coefficient.
8. Compare training and validation performance without using the final test set.

## Required Outputs

- Modeling-variable and design-matrix specification
- Baseline multiple-regression coefficient table
- Reference-category and contrast documentation
- Partial-effect and interaction plots
- ANOVA-as-regression demonstration
- Marginal-versus-partial association report
- Initial inference and predictive performance summary

## Completion Criteria

- Numeric, nominal, and ordinal predictors are represented transparently.
- Reference levels and interaction interpretations are documented.
- ANOVA and regression are shown as related linear-model formulations.
- Confounding, correlation, and causation are explicitly distinguished.
