# Dimension Reduction and Nonlinear Regression Plan

## Scope

Cover Phases 14 through 16: PCA, PCR, PLS, regression splines, smoothing splines, local regression, and generalized additive models.

## Work Plan

1. Define which predictor matrix is eligible for dimension reduction and how categorical features are encoded.
2. Compare standardized and unstandardized PCA; report explained variance, loadings, and interpretability.
3. Fit PCR and PLS with component counts selected by nested or training-only cross-validation.
4. Compare PCR and PLS with Ridge and Lasso, including predictive performance, stability, and interpretability.
5. Fit polynomial and regression-spline models for selected nonlinear predictors.
6. Fit smoothing splines and local regression with tuning controlled by validation or cross-validation.
7. Fit a GAM with interpretable smooth terms and record effective degrees of freedom and smoothing parameters.
8. Compare additive GAM structure with selected interaction surfaces.
9. Inspect partial-effect plots, residual diagnostics, extrapolation behavior, and out-of-sample metrics.

## Required Outputs

- PCA scree, explained-variance, and loading report
- PCR/PLS component-selection and performance table
- Spline and smoothing comparison
- GAM term and effective-degrees-of-freedom report
- Additive-versus-interaction visualization
- Interpretability and extrapolation limitations

## Completion Criteria

- Dimension reduction is used because it answers a modeling question, not merely because it is available.
- All learned transformations are fit within training folds.
- Nonlinear models are compared on out-of-sample performance and diagnostics, not visual fit alone.
