# Statistical Inference Plan

## Scope

Cover Phase 2 of the study roadmap: sampling uncertainty, confidence intervals, hypothesis tests, two-group comparisons, one-way ANOVA, two-way ANOVA, effect sizes, and multiple comparisons. Use `SalePrice` as the continuous response and the documented predictor roles and measurement types in `project_context/analysis_context.md`.

This stage is inferential, not a final model-selection exercise. The question is whether the observed data provide evidence of associations and how uncertain those summaries are.

## Guardrails

- Preserve the raw dataset and original column names.
- Do not use `Order` or `PID` as ordinary predictors.
- State that the data are observational and avoid causal claims.
- Report sample sizes, missingness handling, estimates, confidence intervals, effect sizes, and assumptions together.
- Treat p-values as supporting evidence, not as a measure of practical importance.
- Define the comparison questions before running large families of tests.
- Control or clearly label exploratory multiple comparisons.

## Work Plan

1. Define the observational unit, target population represented by the Ames records, and limits on generalization.
2. Record the sampling and independence assumptions that are plausible, uncertain, or unsupported.
3. Estimate means, medians, proportions, and relevant contrasts with bootstrap confidence intervals where distributional assumptions are weak.
4. Compare `SalePrice` across important binary and multi-level categorical predictors using t-tests or Welch tests, Mann-Whitney tests, ANOVA, or Kruskal-Wallis as justified by diagnostics.
5. Connect two-group comparisons to a regression with a binary indicator and connect one-way ANOVA to a categorical-predictor regression.
6. Use post-hoc comparisons only after an omnibus test and adjust their multiplicity.
7. Study two-way ANOVA for selected pairs such as quality by neighborhood, including main effects and interaction terms.
8. Demonstrate null and alternative hypotheses, test statistics, p-values, significance level, Type I and Type II errors, power, and practical significance with project examples.

## Required Outputs

- Pre-registered-style question and hypothesis table
- Confidence-interval and effect-size table
- Two-group comparison report
- One-way ANOVA and post-hoc report
- Two-way ANOVA interaction report
- Multiple-testing adjustment summary
- Assumption checks and sensitivity analysis
- Interpretation separating statistical evidence, practical magnitude, and unresolved limitations

## Completion Criteria

- Every reported test has a stated estimand, null hypothesis, alternative, sample size, and effect size.
- ANOVA and regression representations are shown as the same linear-model family.
- Missingness and small groups are disclosed.
- Conclusions distinguish association from causation and statistical from practical significance.
