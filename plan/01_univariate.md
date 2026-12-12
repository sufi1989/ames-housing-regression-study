# Univariate Analysis Plan

## Purpose

Build a complete one-variable-at-a-time understanding of the Ames Housing dataset before any later analysis stage. The analysis will use the metadata and preserve the raw dataset.

Dataset context from metadata:

- Observations: 2,930
- Variables: 82
- DataFrame: `df`
- Documented response variable: `SalePrice`
- Existing duplicate full-row count: 0
- Existing loading rule: literal `NA` is parsed as missing

Variable descriptions, roles, measurement classes, and documented ordinal orders come from the authoritative De Cock Ames Housing data dictionary recorded in the metadata. Observed values and distributions must still be checked against the loaded dataset.

## Analysis Rules

- Use the original column names exactly.
- Keep numeric, categorical, and missing values in their original form during profiling.
- Do not impute, remove, cap, encode, or transform values during this stage.
- Report missing values explicitly instead of silently dropping them.
- Use raw-scale plots first; use a log-scale view only as an additional diagnostic for strongly right-skewed positive variables.
- Distinguish observed facts, quality flags, and hypotheses.
- Do not treat a suspicious value as an error without domain evidence.
- Do not treat missing values as zero or as a meaningful category without verification.

## 1. Dataset Inventory

Create an inventory table containing one row for every column with:

- Column name
- Documented description from the authoritative data dictionary
- Storage dtype
- Documented role: identifier, predictor candidate, or target
- Non-null count
- Missing count
- Missing percentage
- Unique-value count, including missing values as in the loading notebook
- Analysis treatment: identifier-like, numeric, discrete, nominal, ordinal, continuous, or target

Confirm that the inventory contains exactly 82 columns and that no column is silently omitted.

## 2. Identifier-Like Fields

Profile `Order` and `PID` separately from property measurements.

For each field:

- Confirm missingness and uniqueness.
- Calculate minimum and maximum.
- Check whether values are sequential or monotonic.
- Check whether the values correspond to row order.
- Display a simple value-frequency summary.
- Flag them as identifier-like only, not as ordinary property measurements.
- Do not remove them until their use is decided and documented.

## 3. Numeric Variables

For every numeric field, calculate:

- Non-null count and missing percentage
- Number of unique values
- Minimum and maximum
- Mean and median
- Standard deviation
- 1st, 5th, 25th, 50th, 75th, 95th, and 99th percentiles
- Interquartile range
- Number and percentage of zero values
- Number and percentage of negative values
- Skewness

Create for each numeric field:

- Histogram
- Box plot
- Optional empirical cumulative distribution plot for high-cardinality variables
- Log-scale diagnostic view for strongly right-skewed positive values

Numeric variables to profile include:

- `Lot Frontage`
- `Lot Area`
- `Mas Vnr Area`
- `BsmtFin SF 1`
- `BsmtFin SF 2`
- `Bsmt Unf SF`
- `Total Bsmt SF`
- `1st Flr SF`
- `2nd Flr SF`
- `Low Qual Fin SF`
- `Gr Liv Area`
- `Bsmt Full Bath`
- `Bsmt Half Bath`
- `Full Bath`
- `Half Bath`
- `Bedroom AbvGr`
- `Kitchen AbvGr`
- `TotRms AbvGrd`
- `Fireplaces`
- `Garage Yr Blt`
- `Garage Cars`
- `Garage Area`
- `Wood Deck SF`
- `Open Porch SF`
- `Enclosed Porch`
- `3Ssn Porch`
- `Screen Porch`
- `Pool Area`
- `Misc Val`
- `Year Built`
- `Year Remod/Add`
- `Mo Sold`
- `Yr Sold`

## 4. Discrete Numeric and Code-Like Variables

Profile these fields using exact-value frequency tables as well as numeric summaries:

- `MS SubClass`
- `Overall Qual`
- `Overall Cond`
- `Bsmt Full Bath`
- `Bsmt Half Bath`
- `Full Bath`
- `Half Bath`
- `Bedroom AbvGr`
- `Kitchen AbvGr`
- `TotRms AbvGrd`
- `Fireplaces`
- `Garage Cars`
- `Mo Sold`
- `Yr Sold`

For each:

- List every observed value, count, and percentage.
- Identify gaps in the observed sequence.
- Check whether the field behaves like a count, year, rating, or code.
- Do not assume that an integer field is continuous.
- Do not assign an ordinal order to coded categories without documentation.

## 5. Categorical Variables

For every string-stored field, calculate:

- Non-null count
- Missing count and percentage
- Number of observed categories
- Count and percentage of every category
- Most frequent category
- Least frequent category
- Number of rare categories
- Number of blank or whitespace-only values
- Whether category labels differ only by capitalization or whitespace

Create:

- Frequency table sorted by count
- Proportion table
- Bar plot for every manageable-cardinality field
- Full category table even when a plot groups small categories for readability

Categorical variables to profile include:

- `MS Zoning`
- `Street`
- `Alley`
- `Lot Shape`
- `Land Contour`
- `Utilities`
- `Lot Config`
- `Land Slope`
- `Neighborhood`
- `Condition 1`
- `Condition 2`
- `Bldg Type`
- `House Style`
- `Roof Style`
- `Roof Matl`
- `Exterior 1st`
- `Exterior 2nd`
- `Mas Vnr Type`
- `Exter Qual`
- `Exter Cond`
- `Foundation`
- `Bsmt Qual`
- `Bsmt Cond`
- `Bsmt Exposure`
- `BsmtFin Type 1`
- `BsmtFin Type 2`
- `Heating`
- `Heating QC`
- `Central Air`
- `Electrical`
- `Kitchen Qual`
- `Functional`
- `Fireplace Qu`
- `Garage Type`
- `Garage Finish`
- `Garage Qual`
- `Garage Cond`
- `Paved Drive`
- `Pool QC`
- `Fence`
- `Misc Feature`
- `Sale Type`
- `Sale Condition`

## 6. Rating-Like Fields

The following names suggest ratings or ordered categories, but their order must be verified before use:

- `Overall Qual`
- `Overall Cond`
- `Lot Shape`
- `Land Slope`
- `Exter Qual`
- `Exter Cond`
- `Bsmt Qual`
- `Bsmt Cond`
- `Bsmt Exposure`
- `Heating QC`
- `Kitchen Qual`
- `Functional`
- `Fireplace Qu`
- `Garage Finish`
- `Garage Qual`
- `Garage Cond`
- `Pool QC`
- `Paved Drive`

For each:

- First report categories as observed labels without imposing an order.
- Record the frequency and proportion of every category.
- Identify missing or rare levels.
- Verify the category order using an authoritative data dictionary.
- Only after verification, produce an ordered display.

## 7. Missingness Profile

Use the metadata missingness results to prioritize:

- `Pool QC`
- `Misc Feature`
- `Alley`
- `Fence`
- `Mas Vnr Type`
- `Fireplace Qu`
- `Lot Frontage`
- Garage fields
- Basement fields

For every variable:

- Report missing count and percentage.
- Show the observed-value distribution separately from missing values.
- Preserve missing as missing in the primary analysis.
- Check for blank strings and alternative missing tokens.
- For categorical fields, display a separate missing label only for profiling.
- For numeric fields, state how many observations were excluded from each statistic.
- Do not interpret missing as absence until the data dictionary confirms that meaning.

## 8. SalePrice Target Profile

Analyze `SalePrice` as the documented continuous response:

- Confirm its dtype, completeness, and unique count.
- Calculate mean, median, standard deviation, minimum, maximum, quantiles, and IQR.
- Calculate skewness.
- Count repeated price values.
- Create raw-scale histogram and box plot.
- Create a log-scale diagnostic view without changing the stored target.
- Inspect the most extreme low and high observations.
- Flag unusual observations for later review.
- Do not delete or alter observations based only on a statistical flag.
- Do not create classification fields or positive-class statistics.

## 9. Value and Format Quality Flags

Generate a review table for:

- Negative area, count, or price values
- Invalid-looking months outside 1 through 12
- Suspicious year values
- Unexpected blanks or whitespace
- Inconsistent text capitalization
- Rare categories
- Numeric fields with very few distinct values
- High-cardinality fields that may be codes or identifiers
- Zero-heavy area fields
- Variables with extremely high missingness
- Values that exceed the central distribution by a large robust distance

These are review flags only. No correction, deletion, or imputation should occur in the univariate stage.

## 10. Deliverables

Produce the following outputs:

- Complete 82-variable inventory table
- Numeric summary table
- Discrete-value frequency tables
- Categorical frequency and proportion tables
- Missingness summary table
- Identifier audit for `Order` and `PID`
- `SalePrice` target report
- Numeric distribution plots
- Categorical frequency plots
- Value and format quality-flag table
- Concise interpretation report separating observations, flags, and unresolved questions

## Completion Criteria

The univariate stage is complete when:

- Every one of the 82 columns has been profiled.
- Numeric variables have summary statistics and distribution plots.
- Categorical variables have complete frequency and proportion tables.
- Missingness is reported for every variable.
- `SalePrice` has a dedicated continuous-value profile.
- `Order` and `PID` have been audited separately.
- No values were silently altered or removed.
- Every quality flag has been labeled as an observation requiring review rather than a confirmed data error.
