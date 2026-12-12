# Final Evaluation and Reporting Plan

## Scope

Cover Phases 21 and 22: one-time final test evaluation, error analysis, interpretation, limitations, and reproducible reporting.

## Work Plan

1. Lock the final model, preprocessing, hyperparameters, feature definitions, and evaluation protocol before opening the test set.
2. Refit the locked workflow on the permitted development data only.
3. Evaluate once on the untouched final test set using RMSE, MAE, `R^2`, and any pre-specified supplementary metrics.
4. Report uncertainty using the planned resampling or interval method without repeatedly tuning against the test results.
5. Analyze residuals by price range, neighborhood, quality, sale condition, year sold, missingness pattern, and other pre-specified segments.
6. Inspect the largest absolute and relative errors and distinguish data quality concerns from difficult but valid observations.
7. Compare final test performance with cross-validation expectations and explain any material gap.
8. Produce separate statistical conclusions and predictive conclusions.
9. Document data provenance, schema assumptions, leakage controls, missingness treatment, transformations, limitations, and reproducibility instructions.

## Required Outputs

- Locked-final-model record
- One-time final test metrics and uncertainty summary
- Error-analysis table and plots
- Segment-performance report
- Cross-validation versus test comparison
- Statistical interpretation report
- Predictive interpretation report
- Reproducibility and limitations checklist

## Completion Criteria

- The final test set was not used for feature selection, tuning, or repeated decisions.
- Metrics are reported with definitions and context.
- Error patterns and limitations are stated without overclaiming generalization beyond Ames, Iowa, and the documented data collection context.
- The project tells the full story from question and EDA through inference, modeling, diagnosis, selection, locked evaluation, and reporting.
