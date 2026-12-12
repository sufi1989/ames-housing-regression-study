# Regression Diagnostics Plan

## Scope

Cover Phase 6 and establish the diagnostic workflow for every later linear-model candidate.

## Assumptions and Diagnostics

- Linearity of the conditional mean
- Independence of observations and errors
- Constant error variance
- Residual normality for classical inference, not as a blanket prediction requirement
- Absence of harmful outliers, leverage points, and influential observations

## Work Plan

1. Fit the documented baseline and selected expanded OLS models using the training data only.
2. Produce residual-versus-fitted, residual-versus-predictor, Q-Q, scale-location, leverage, and influence plots.
3. Calculate standardized and studentized residuals, leverage, Cook's distance, and DFBETAs.
4. Distinguish response outliers, predictor outliers, residual outliers, high leverage, and influential observations.
5. Investigate unusual `Gr Liv Area` and `SalePrice` records and the five unusual observations documented by the data source.
6. Check heteroskedasticity and nonlinearity with plots and suitable tests, reporting limitations of formal tests at this sample size.
7. For every failed diagnostic, document possible actions: verify data, retain with explanation, transform, add terms, use robust methods, or compare an alternative model.
8. Repeat key conclusions with and without flagged observations as a sensitivity analysis; never silently delete them.

## Required Outputs

- Diagnostic checklist per model
- Standardized residual and influence table
- Full diagnostic plot set
- Assumption-failure and proposed-action register
- Sensitivity analysis report

## Completion Criteria

- Diagnostics are tied to concrete modeling decisions rather than used as a mechanical deletion rule.
- Influence is assessed jointly through residual size, leverage, Cook's distance, and coefficient sensitivity.
- Inference limitations and prediction implications are separated.
