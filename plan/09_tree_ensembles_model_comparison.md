# Tree, Ensemble, and Advanced Model Comparison Plan

## Scope

Cover Phases 17 through 20: regression trees, bagging, random forests, boosting, optional XGBoost or LightGBM, advanced model comparison, and final model selection.

## Work Plan

1. Establish a tree-compatible preprocessing policy and ensure identifiers are excluded.
2. Fit a shallow regression tree and explain recursive binary splitting, RSS reduction, terminal nodes, depth, and minimum samples.
3. Tune tree depth and pruning through cross-validation; compare the pruned and unpruned tree.
4. Fit bagging and random forest models, tuning the number of trees, feature sampling, depth, and minimum leaf size.
5. Fit boosting with controlled learning rate, tree depth, number of estimators, and early-stopping or validation rules.
6. Treat XGBoost or LightGBM as optional practical extensions, not required curriculum milestones.
7. Compare linear, regularized, spline/GAM, tree, and ensemble candidates on the same resampling design.
8. Report feature importance carefully and use partial-dependence or comparable interpretation only with warnings about correlation and extrapolation.
9. Select the final model using cross-validated performance, uncertainty, interpretability, complexity, stability, and diagnostic behavior.

## Required Outputs

- Tree growth and pruning report
- Ensemble tuning tables
- Model comparison table with uncertainty
- Feature-importance and interpretation report
- Final model decision register with rejected alternatives and reasons

## Completion Criteria

- All candidates use comparable evaluation data and leakage-safe preprocessing.
- The final choice is not based on one metric or one resample.
- Accuracy, uncertainty, interpretability, computational complexity, and stability are considered together.
