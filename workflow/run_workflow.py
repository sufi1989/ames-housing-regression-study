"""Approval-gated command-line entry point for the project workflow."""

from __future__ import annotations

import argparse
import json
import re
import sys

from document_results import append_stage_documentation, documentation_checklist, mark_stage_documented
from inspect_project import ROOT, format_report, inspect_project, load_registry, next_stage
from validate_notebook import validate_stage


def get_stage(stage_id: str) -> dict:
    registry = load_registry()
    try:
        return next(stage for stage in registry["stages"] if stage["id"] == stage_id)
    except StopIteration as exc:
        raise SystemExit(f"Unknown stage: {stage_id}") from exc


def require_approval(approved: bool, action: str) -> None:
    if not approved:
        raise SystemExit(
            f"Approval required before {action}. Re-run with --approved after review."
        )


def execute_notebook(stage_id: str, approved: bool) -> None:
    require_approval(approved, "notebook execution")
    stage = get_stage(stage_id)
    notebook_path = ROOT / stage["notebook"]
    if not notebook_path.exists():
        raise SystemExit(f"Notebook does not exist: {stage['notebook']}")
    try:
        from nbclient import NotebookClient
        import nbformat
        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from src.tracking import stage_run
    except ImportError as exc:
        raise SystemExit(
            "Notebook execution requires nbclient, nbformat, scikit-learn, and mlflow."
        ) from exc

    with stage_run(stage_id, stage["name"]):
        notebook = nbformat.read(notebook_path, as_version=4)
        client = NotebookClient(notebook, timeout=1200, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}})
        executed = client.execute()
        nbformat.write(executed, notebook_path)
        import mlflow

        mlflow.log_artifact(str(notebook_path), artifact_path="notebook")
        artifact_dir = ROOT / stage.get("artifact_dir", "")
        if artifact_dir.is_dir():
            mlflow.log_artifacts(str(artifact_dir), artifact_path="outputs")
    print(f"Executed, tracked, and saved {stage['notebook']}")


def mark_complete(stage_id: str, approved: bool) -> None:
    require_approval(approved, "marking a stage complete")
    stage = get_stage(stage_id)
    validation = validate_stage(stage_id)
    if not validation["valid"]:
        raise SystemExit(json.dumps(validation, indent=2))
    if not stage.get("documentation_validated"):
        raise SystemExit("Documentation is not validated in the stage registry.")
    raise SystemExit(
        "Completion requires an approved registry update after the documentation audit. "
        "This command intentionally does not silently edit the registry."
    )


def run_all(autonomous: bool, review: bool) -> None:
    """Advance through stages until a real implementation blocker is found."""
    if autonomous == review:
        raise SystemExit("Choose exactly one mode: --autonomous or --review.")

    snapshot = inspect_project()
    upcoming = next_stage(snapshot)
    if not upcoming:
        print("All registered stages are complete.")
        return

    mode = "autonomous" if autonomous else "review"
    print(f"Workflow mode: {mode}")
    print(f"Next stage: {upcoming['id']} - {upcoming['name']}")

    plan_path = ROOT / upcoming["plan"] if upcoming.get("plan") else None
    notebook_path = ROOT / upcoming["notebook"] if upcoming.get("notebook") else None
    if plan_path and not plan_path.exists():
        raise SystemExit(f"BLOCKED: required plan is missing: {upcoming['plan']}")
    if notebook_path and not notebook_path.exists():
        raise SystemExit(f"BLOCKED: required notebook is missing: {upcoming['notebook']}")

    if review:
        print("Review mode stops before execution for user review.")
        return

    execute_notebook(upcoming["id"], approved=True)
    validation = validate_stage(upcoming["id"])
    print(json.dumps(validation, indent=2))
    if not validation["valid"]:
        raise SystemExit("BLOCKED: notebook validation failed.")
    if upcoming["id"] in {"phase_1_bivariate", "phase_2_inference", "phase_3_simple_regression", "phase_4_multiple_regression_anova", "phase_5_regression_diagnostics", "phase_6_multicollinearity_transformations_interactions", "phase_7_model_assessment_selection_regularization", "phase_8_dimension_reduction_nonlinear_models", "phase_9_tree_ensembles_model_comparison", "phase_10_final_evaluation_reporting"}:
        append_stage_documentation(upcoming["id"])
        mark_stage_documented(upcoming["id"])
        print(f"Documented and marked complete: {upcoming['id']}")
        return
    raise SystemExit("BLOCKED: automatic result documentation is not implemented for this stage yet.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("inspect", help="Read-only project inspection")
    subparsers.add_parser("next", help="Show the next incomplete stage")

    review = subparsers.add_parser("review", help="Print a stage plan and context review target")
    review.add_argument("stage_id")

    validate = subparsers.add_parser("validate", help="Validate saved notebook evidence without execution")
    validate.add_argument("stage_id")

    document = subparsers.add_parser("document", help="Print a documentation checklist")
    document.add_argument("stage_id")
    document.add_argument("--write", action="store_true")

    execute = subparsers.add_parser("execute", help="Execute one notebook after explicit approval")
    execute.add_argument("stage_id")
    execute.add_argument("--approved", action="store_true")

    complete = subparsers.add_parser("complete", help="Attempt completion audit after approval")
    complete.add_argument("stage_id")
    complete.add_argument("--approved", action="store_true")

    run_all_parser = subparsers.add_parser("run-all", help="Run sequentially until a blocker")
    run_all_parser.add_argument("--autonomous", action="store_true")
    run_all_parser.add_argument("--review", action="store_true")

    args = parser.parse_args()
    if args.command == "inspect":
        print(format_report(inspect_project()))
    elif args.command == "next":
        upcoming = next_stage(inspect_project())
        print(f"{upcoming['id']} - {upcoming['name']}" if upcoming else "No incomplete stages")
    elif args.command == "review":
        stage = get_stage(args.stage_id)
        plan_path = ROOT / stage["plan"] if stage.get("plan") else None
        context_path = ROOT / "project_context" / "analysis_context.md"
        print(f"Stage: {stage['name']}")
        print(f"Plan: {stage['plan'] or 'none'}")
        print(f"Plan exists: {bool(plan_path and plan_path.exists())}")
        if plan_path and plan_path.exists():
            headings = re.findall(r"^#{1,3} (.+)$", plan_path.read_text(encoding="utf-8"), re.MULTILINE)
            print("Plan headings:")
            for heading in headings:
                print(f"  - {heading}")
        print(f"Notebook: {stage['notebook']}")
        print(f"Context exists: {context_path.exists()}")
        print("Plan review is read-only; inspect the linked plan and context before approval.")
    elif args.command == "validate":
        result = validate_stage(args.stage_id)
        print(json.dumps(result, indent=2))
        raise SystemExit(0 if result["valid"] else 1)
    elif args.command == "document":
        if args.write:
            from document_results import write_checklist

            print(write_checklist(args.stage_id))
        else:
            print(documentation_checklist(args.stage_id))
    elif args.command == "execute":
        execute_notebook(args.stage_id, args.approved)
    elif args.command == "complete":
        mark_complete(args.stage_id, args.approved)
    elif args.command == "run-all":
        run_all(args.autonomous, args.review)


if __name__ == "__main__":
    main()
