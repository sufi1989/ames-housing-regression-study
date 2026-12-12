# Model Assessment, Selection, and Regularization Plan

## Scope

Cover Phases 10 through 13: model assessment, validation, bootstrap, variable selection, Ridge, Lasso, and optional Elastic Net.

## Evaluation Design

- Define train, validation or cross-validation, and locked final-test roles before tuning.
- Keep the final test set untouched until the final evaluation plan is complete.
- Fit preprocessing, imputation, encoding, transformations, and feature selection inside each training fold.
- Use RMSE, MAE, and `R^2`; explain what each metric rewards and misses.
- Report uncertainty across folds or bootstrap resamples.

## Work Plan

1. Establish a reproducible split or resampling protocol with a recorded random seed and target-distribution checks.
2. Create a plain multiple-linear baseline.
3. Compare adjusted `R^2`, AIC, BIC, and Mallows' `C_p` where assumptions and implementation make them appropriate.
4. Demonstrate best subset, forward selection, and backward selection as educational methods, documenting search size and overfitting risk.
5. Compare the selected models using validation or cross-validation, never the final test set.
6. Standardize predictors inside the fold and fit Ridge across a regularization grid.
7. Fit Lasso across a regularization grid and inspect coefficient paths, selected variables, and instability with correlated predictors.
8. Add Elastic Net only as a practical extension if Ridge/Lasso behavior makes it useful.
9. Use bootstrap resamples to study coefficient and performance uncertainty.

## Required Outputs

- Split and resampling specification
- Baseline and selection-method comparison
- Cross-validation performance table with uncertainty
- Ridge and Lasso coefficient paths
- Regularization tuning and standardization record
- Stability report for selected features
- Explanation of training error versus generalization error

## Completion Criteria

- No information from validation or test data leaks into preprocessing or tuning.
- Classical selection criteria and predictive validation are compared rather than conflated.
- Shrinkage, bias-variance tradeoff, correlated predictors, and feature-selection instability are documented.
