# Ames Housing Regression Study

An end-to-end statistical learning study of the Ames Housing Dataset, progressing from experimental design and exploratory analysis through inference, regression, diagnostics, regularization, nonlinear models, ensembles, and final evaluation.

## Project Structure

- `data/`: source dataset and dataset description
- `plan/`: analytical plans for each phase
- `notebooks/`: executed analysis notebooks
- `outputs/`: generated tables, plots, metrics, and reports
- `project_context/`: complete documented analytical context
- `workflow/`: autonomous stage workflow, registry, validation, documentation, and MLflow integration
- `src/`: reusable loading, preprocessing, modeling, evaluation, and tracking code
- `report/`: editable report source and final report assets

## Reproducibility

The workflow is controlled by `workflow/standard_phase_workflow.md` and tracked in `workflow/stage_registry.toml`. MLflow execution records are kept locally and are excluded from the public repository by default.

The canonical detailed project record is `project_context/analysis_context.md`.

## Data

The project uses the Ames Housing Dataset. Review the source description and applicable usage terms before publishing the raw CSV to a public repository.
