# Multicollinearity, Transformations, and Interactions Plan

## Scope

Cover Phases 7 through 9: multicollinearity, nonlinear representation, response and predictor transformations, polynomial terms, and interactions.

## Work Plan

1. Establish a numeric and encoded-predictor correlation view, while preserving the documented measurement types.
2. Calculate VIF and related diagnostics for clearly specified linear models. Explain `X_j` as predictable from the remaining predictors.
3. Demonstrate how collinearity changes coefficient standard errors, signs, and stability without necessarily harming prediction.
4. Compare remedies: remove or combine redundant measurements only with justification, use domain-derived totals cautiously, and introduce Ridge later as a shrinkage remedy.
5. Use EDA and diagnostics to identify positive skew, nonlinear trends, and changing variance.
6. Compare raw, log, and other defensible transformations using training-only decisions. Preserve zero and missing-value handling explicitly.
7. Fit polynomial terms and regression-spline bases for selected predictors; center or scale where required and document interpretability consequences.
8. Fit pre-specified continuous, categorical, and nonlinear interactions. Plot conditional effects and compare against additive models.
9. Compare models by cross-validated performance and diagnostic quality, not by training error alone.

## Required Outputs

- Correlation and redundancy report
- VIF and coefficient-stability report
- Transformation decision table
- Polynomial and spline comparison plots
- Additive-versus-interaction comparison
- Inference and predictive sensitivity summary

## Completion Criteria

- Multicollinearity is explained as an inference and interpretation problem as well as a prediction consideration.
- Every transformation is fit inside the training workflow and justified by observed behavior.
- Polynomial, spline, and interaction terms are interpreted with plots and not isolated coefficients.
