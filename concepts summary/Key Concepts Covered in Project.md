# Key Concepts Covered in Project

## Housing Prices Study (Ames Regression)

## Project Summary

This project is an end-to-end supervised regression study using the Ames Housing Dataset. The objective is to understand and prepare documented residential-property attributes for predicting continuous `SalePrice` while maintaining two parallel tracks:

- **Statistical inference:** understand associations, uncertainty, assumptions, effect sizes, and sensitivity.
- **Predictive modeling:** compare out-of-sample performance, generalization, stability, complexity, and interpretability.

The project progresses from problem definition and experimental design through data loading, univariate and bivariate EDA, statistical inference, simple and multiple regression, ANOVA, diagnostics, multicollinearity, transformations, interactions, regularization, dimension reduction, nonlinear models, tree ensembles, and one-time final test evaluation.

Every phase is executed through the documented workflow, tracked with MLflow, validated against its plan, and recorded in `project_context/analysis_context.md`. The final test set is reserved for one locked evaluation and is not used for tuning.

| Area | Key concepts covered | Project application or outcome |
|---|---|---|
| Problem framing | Supervised regression, response and predictors, prediction versus inference, signal versus noise | Predict Ames `SalePrice` while maintaining separate statistical-inference and predictive-modeling tracks. |
| Experimental design | Train/validation/test separation, leakage prevention, evaluation planning, reproducibility | Establishes an untouched final test set and prevents test results from influencing model decisions. |
| Data understanding and EDA | Variable types, distributions, missingness, categorical levels, transformations, relationships, visualization | Builds a defensible understanding of the Ames data before imputation or modeling decisions. |
| Statistical foundations | Conditional mean, linear model, error terms, OLS, least-squares objective, design matrix, fitted values, residuals | Makes the mechanics of regression explicit rather than treating linear regression as a black box. |
| Inference | Sampling distributions, standard errors, degrees of freedom, t-statistics, F-statistics, confidence intervals, p-values, power | Tests coefficient and group-difference hypotheses and distinguishes statistical from practical significance. |
| ANOVA and categorical predictors | One-way and two-way ANOVA, factors, reference groups, dummy variables, post-hoc comparisons, interactions | Shows that ANOVA and regression are connected representations of the same linear-model framework. |
| Multiple linear regression | Partial effects, holding other variables constant, model matrices, confounding, correlation versus causation | Extends simple regression to several predictors while preserving careful coefficient interpretation. |
| Diagnostics | Linearity, independence, constant variance, residual normality, Q-Q plots, residual plots, leverage, influence, Cook's distance, DFBETAs | Identifies assumption failures and clarifies what corrective action is appropriate. |
| Multicollinearity | Correlation matrices, VIF, coefficient instability, inflated standard errors, redundancy, Ridge as a remedy | Separates problems with inference from problems with prediction and evaluates practical remedies. |
| Nonlinearity and interactions | Log and predictor transformations, polynomial regression, interaction terms, nonlinear interactions | Progressively improves the representation of relationships instead of assuming a purely linear effect. |
| Model selection and validation | Adjusted R2, subset-style search, forward/backward selection, development/validation separation, k-fold CV, bootstrap stability | Compares educational selection methods with modern out-of-sample evaluation and uncertainty estimation. |
| Regularization and dimension reduction | Ridge, Lasso, Elastic Net, shrinkage, tuning alpha/lambda, PCA, PCR, PLS, loadings, explained variance | Studies bias-variance trade-offs and whether reduced or constrained representations improve regression. |
| Flexible and ensemble models | Regression splines, smoothing splines, local regression, additive smooth/GAM-like terms, regression trees, pruning, bagging, random forests, boosting | Compares interpretable linear/nonlinear models with tree ensembles in a model tournament. |
| Final evaluation and reporting | RMSE, MAE, R2, residual/error analysis, model complexity, stability, limitations, reproducibility | Locks a final model, performs one-time test evaluation, and reports both statistical and predictive conclusions. |

## Additional Concepts Explicitly Covered

### Data and EDA

- Dataset provenance and authoritative data dictionaries
- Schema reconciliation and conceptual versus storage data types
- Identifier handling for `Order` and `PID`
- Predictor-candidate roles and target definition
- Cardinality and category-frequency analysis
- Missingness as information versus structural absence
- Pair inventories and pairwise complete-case counts
- Rare-category and small-support warnings
- Data-quality flags versus confirmed data errors
- Time-related and transaction-related variables
- Exploratory log-scale diagnostics without changing stored values

### Statistical Reasoning

- Sampling uncertainty and bootstrap confidence intervals
- Estimands, null hypotheses, alternative hypotheses, test statistics, and p-values
- Welch tests, Mann-Whitney tests, Kruskal-Wallis tests, and one-way/two-way ANOVA
- Effect sizes including Cohen's d, rank-biserial effects, eta-squared, epsilon-squared, and Cramer's V
- Benjamini-Hochberg exploratory multiple-testing control
- Type I error, Type II error, power, and practical significance
- Confidence intervals versus prediction intervals
- ANOVA as a special case of the linear model

### Regression Mechanics

- Projection matrices and geometric OLS interpretation
- Residual orthogonality to the design matrix
- RSS, TSS, explained variation, RMSE, MAE, R2, and adjusted R2
- Reference categories and indicator-variable design matrices
- Marginal effects versus partial effects
- Conditional interpretation and the phrase "holding other variables constant"
- Confounding, correlation, association, and causation

### Diagnostics and Model Risk

- Standardized and studentized residuals
- Response outliers, predictor outliers, residual outliers, leverage, and influence
- Cook's distance and DFBETAs
- Scale-location and residual-versus-predictor diagnostics
- Formal normality and variance checks with sample-size limitations
- Assumption-failure action registers
- Retained-versus-flagged sensitivity analysis
- Training error versus validation/generalization error
- Correlated-feature effects on coefficient stability and feature importance
- Extrapolation limits for splines, smoothers, and prediction curves

### Reproducibility and Automation

- Leakage-safe scikit-learn `Pipeline` and `ColumnTransformer` design
- Fold-contained imputation, encoding, scaling, transformations, and feature selection
- MLflow experiment, run, parameter, metric, notebook, and artifact tracking
- Stage registries and execution/documentation status tracking
- Autonomous workflow execution with automatic stop conditions
- Plan, notebook, output, context, and provenance separation
- Phase-level completion checks and artifact registers
- One-time final-test protection

## Coverage Notes

The following topics are included in the roadmap as educational or optional extensions but were not all implemented as standalone completed analyses:

- LOOCV was planned conceptually but the completed workflow used shuffled k-fold cross-validation.
- AIC, BIC, and Mallows' Cp were included in the selection plan but were not used as final selection criteria.
- The nonlinear phase used an interpretable additive smooth/GAM-like construction rather than a dedicated external GAM package.
- XGBoost and LightGBM remain optional extensions and were not required for completion.
- The final Random Forest evaluation is a locked predictive result, not a causal conclusion.
