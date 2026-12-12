# Standard Phase Workflow

## Purpose

Every analytical phase in the Ames Housing project follows the same controlled workflow. The introductory notebooks established this process; future phases must use it consistently.

The workflow separates planning, execution, validation, and documentation. A phase is not complete merely because its notebook runs successfully.

## Workflow

### 0. Review the Workflow

Before every test, dry run, or analytical execution:

- Read this workflow document.
- Confirm that the current project process still follows these rules.
- Confirm that the requested operation is allowed at the current workflow stage.
- Identify whether the operation is read-only, planning-only, execution, validation, or documentation.
- Stop and request clarification if the requested action conflicts with this workflow.

The workflow itself must be reviewed before the model inspects the next phase or performs any project action.

### 1. Identify the Next Phase

- Read the overall analytical roadmap.
- List the individual phases in their intended order.
- Inspect existing plans, notebooks, metadata, and documented results.
- Determine the last fully completed phase.
- Select the next incomplete phase.

Completion requires both successful execution and complete documentation.

### 2. Review the Phase Plan

- Read the relevant Markdown plan.
- Identify required analyses, variables, plots, statistics, interpretations, and deliverables.
- Compare the plan with previous findings, decisions, and limitations.
- Identify missing, outdated, or conflicting requirements.

### 3. Approve or Update the Plan

- Update the plan when the audit identifies a genuine requirement or dependency.
- All plans remain reviewable. Update the plan when existing findings, dependencies, or quality checks show that the planned work needs to change.
- In autonomous mode, confirm the final scope automatically when the plan is clear and compatible with documented history.
- In review mode, pause after plan review for user confirmation.
- Do not execute analysis against an ambiguous plan.

### 4. Design the Notebook

- Create or update the notebook for the approved phase.
- Follow the plan in a traceable order.
- Use the established metadata, variable names, data-loading rules, and analysis conventions.
- Add checks for every planned deliverable.
- Preserve the distinction between observations, quality flags, hypotheses, and conclusions.

### 5. Execute and Validate the Notebook

- Execute the notebook only after the plan is approved.
- Confirm that all cells run without errors.
- Verify tables, plots, statistics, sample sizes, and missing-value handling.
- Check that no variables or planned analyses were silently omitted.
- Check for unintended transformations, leakage, unsupported assumptions, or silent data changes.
- Confirm that outputs are complete and not truncated.

In autonomous mode, notebook execution follows automatically after the plan and notebook design checks pass. In review mode, execution pauses for user confirmation.

### 6. Document the Results

- Record the phase execution status in `project_context/analysis_context.md`.
- Create one top-level heading for the phase.
- Create a separate subsection for every planned analysis, plot, table, statistical result, validation check, and printed result.
- Use descriptive subsection names that identify the analysis or output, not generic names such as `Result 1`.
- Document the method, variables, sample size, missing-value handling, and relevant settings under the corresponding subsection.
- Document every result under the corresponding subsection, including numerical results, plots, distributions, comparisons, and validation outcomes.
- Explicitly document null results, non-significant results, empty groups, failed checks, and analyses that produced no meaningful pattern.
- State the interpretation, limitations, quality flags, and unresolved questions for each analysis where applicable.
- Distinguish observed results from interpretations, hypotheses, and decisions.
- Maintain key findings separately from raw analytical outputs.
- Link the documentation to the source notebook and approved plan.
- Preserve provenance for important results and decisions.

The documentation structure must follow this pattern:

```markdown
# Phase N: Phase Name

## Analysis 1: Descriptive Name

### Method
...

### Results
...

### Interpretation and Limitations
...

## Analysis 2: Plot or Statistical Result

### Method
...

### Results
...

### Interpretation and Limitations
...
```

Every analysis or output performed in the notebook must have a corresponding documented subsection. No result may exist only in notebook output.

### 7. Audit Phase Completeness

- Compare the executed notebook with the approved plan line by line.
- Confirm that every required deliverable is present.
- Confirm that every planned and executed analysis, plot, table, statistical result, validation check, and printed result has its own documentation subsection.
- Confirm that each subsection contains the result itself, not only a reference to the notebook.
- Confirm that null, negative, non-significant, empty, and failed results are documented explicitly.
- Confirm that the notebook, plan, and `project_context/analysis_context.md` agree.
- Confirm that the completion checks passed.
- Mark the phase complete only when execution and documentation are both complete.

In autonomous mode, completion follows automatically after the completeness audit. In review mode, completion pauses for user confirmation.

### 8. Continue to the Next Phase

- Preserve the completed phase as historical evidence.
- Use its findings, limitations, and open questions to inform the next phase plan.
- Repeat this workflow from Step 1.

## Phase Statuses

Use the following status vocabulary when tracking progress:

- `planned`: scope exists but work has not started
- `in_progress`: planning or implementation is underway
- `executed_unvalidated`: notebook ran, but outputs have not been fully checked
- `executed_validated`: notebook ran and outputs passed technical validation
- `documented`: results were recorded, but final completeness audit is pending
- `complete`: execution and documentation both passed the phase audit
- `blocked`: work cannot proceed because of a documented dependency or issue

## Read-Only Dry Runs

Inspection, testing, and dry-run operations are read-only unless explicitly stated otherwise.

During a read-only dry run, the model or automation may:

- Read the workflow, plans, notebooks, context, and stage registry.
- Check file existence, references, execution evidence, and documentation evidence.
- Compare plans with documented history.
- Report the current phase state and proposed next action.

During a read-only dry run, it must not:

- Execute notebooks or analytical code.
- Modify plans, notebooks, or `project_context/analysis_context.md`.
- Modify the stage registry.
- Mark a phase complete.
- Create analytical results or interpretations.

## Execution Modes

### Autonomous Mode

Autonomous mode is the normal end-to-end mode. One user authorization permits the workflow to process phases sequentially.

In autonomous mode, the system automatically reviews the workflow, inspects the project, reviews plans, executes approved work, validates outputs, documents results, and advances to the next phase.

### Review Mode

Review mode pauses after workflow review, project inspection, plan review, notebook design, execution, documentation, and completion audit.

Review mode is intended for debugging or when the user wants to inspect each intermediate artifact.

## Automatic Stop Conditions

Autonomous mode must stop and report a blocker when:

- A proposed plan change conflicts with the project objective, documented history, or workflow rules and requires a decision.
- A required plan, notebook, data source, or dependency is missing.
- A plan is ambiguous or conflicts with documented history.
- Notebook execution fails or produces errors.
- Planned outputs are missing, truncated, or inconsistent.
- Documentation cannot represent every executed result.
- A result contradicts established context and requires a decision.
- A final irreversible test evaluation requires a separate explicit lock.

## Project Source Responsibilities

Each project area has one primary responsibility:

- `plan/`: defines what the phase should investigate and produce.
- `notebooks/`: contains the executable implementation and its execution evidence.
- `project_context/analysis_context.md`: contains the complete documented project knowledge, including methods, results, findings, negative findings, interpretations, limitations, decisions, open questions, and provenance.
- `workflow/`: defines the process, controls, statuses, and approval rules.
- `data/`: contains the project data and source documentation; it must not be altered by the analytical workflow unless explicitly approved.

The workflow must not treat a notebook as a substitute for documented context, or documented context as proof that a notebook executed successfully.

## Technical Execution Standards

- Every executed phase is tracked automatically in MLflow by the workflow runner.
- MLflow runs record the phase identity, notebook, parameters, metrics, and generated artifacts when available.
- Modeling phases must use leakage-safe scikit-learn `Pipeline` and `ColumnTransformer` objects for preprocessing and estimators where scikit-learn is appropriate.
- Preprocessing, transformations, feature selection, and dimensionality reduction must be fitted inside the relevant training or cross-validation workflow.
- Descriptive EDA and statistical-inference phases should use methods appropriate to their questions and must not force a predictive pipeline where it does not fit.
- Any exception to these standards must be documented with its reason and implications.

## Completion Rule

A phase may be marked `complete` only when all of the following are true:

- The approved plan exists.
- The phase notebook exists or the phase-specific execution artifact is documented.
- Execution completed without errors.
- All planned analyses and deliverables were validated.
- `project_context/analysis_context.md` contains the methods, results, interpretations, limitations, and provenance.
- Every phase analysis and output has a dedicated documentation heading and complete result record.
- No result, including a null or negative result, exists only in notebook output.
- The analysis-context completion check passed.
- No unresolved blocker prevents the next phase from relying on the results.

## Operating Principle

```text
Review Workflow -> Discover -> Review Plan -> Approve -> Implement -> Approve Execution -> Execute -> Validate -> Document -> Approve Completion -> Complete
```

No analytical execution should occur until the workflow, project state, and relevant phase plan have passed their review checks. In autonomous mode, one authorization permits those checks to proceed automatically; automatic stop conditions still apply.
