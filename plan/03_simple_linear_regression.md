# Simple Linear Regression Plan

## Scope

Cover Phase 3 using selected numeric predictor candidates and `SalePrice`. The objective is to understand what a single-predictor regression estimates before introducing multiple predictors.

## Concepts To Demonstrate

- Conditional mean `E[SalePrice | X]`
- Linear model and error term
- Least-squares objective and residual sum of squares
- Intercept, slope, fitted values, and residuals
- Design matrix and geometric interpretation of OLS
- Degrees of freedom, standard errors, t-statistics, F-statistics, and confidence intervals
- Prediction intervals versus confidence intervals for the mean response
- Total sum of squares, explained variation, `R^2`, and adjusted `R^2`
- Bias and variance as concepts, without treating training fit as generalization

## Work Plan

1. Select a small set of interpretable predictors from the EDA, such as `Gr Liv Area`, `Overall Qual`, `Year Built`, `Total Bsmt SF`, and `Garage Area`.
2. Fit one raw-scale OLS model per predictor and document complete-case counts.
3. Show the fitted line, confidence band, prediction band, residuals, and influential observations.
4. Calculate coefficients, standard errors, degrees of freedom, t-tests, F-tests, RSS, TSS, `R^2`, adjusted `R^2`, RMSE, and MAE.
5. Compare raw `SalePrice` and a log-target diagnostic as a learning exercise; do not replace the target without documenting a later modeling decision.
6. Verify calculations with a small matrix-based or manually derived example.
7. Explain coefficient interpretation and why association does not establish causation.

## Required Outputs

- Simple-regression coefficient and inference table
- Fitted-line and interval plots
- Residual and fitted-value table for selected examples
- Metrics decomposition report
- Short mathematical explanation of OLS and the model matrix
- Prediction-versus-inference interpretation notes

## Completion Criteria

- The slope, fitted value, residual, interval, and `R^2` definitions are demonstrated on Ames data.
- Confidence intervals and prediction intervals are not conflated.
- Each model records its sample and missing-value handling.
- No model is declared final from simple-regression results.
