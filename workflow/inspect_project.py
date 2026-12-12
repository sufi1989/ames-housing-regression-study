"""Read-only project inspection utilities."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]


def load_registry(path: Path | None = None) -> dict[str, Any]:
    """Load the TOML registry using Python 3.11+'s standard-library parser."""
    import tomllib

    registry_path = path or ROOT / "workflow" / "stage_registry.toml"
    with registry_path.open("rb") as handle:
        return tomllib.load(handle)


def inspect_notebook(path: Path) -> dict[str, Any]:
    """Inspect notebook metadata and saved outputs without executing it."""
    if not path.exists():
        return {"exists": False, "path": str(path.relative_to(ROOT))}

    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]
    executed = [cell for cell in code_cells if cell.get("execution_count") is not None]
    errors = [
        output
        for cell in code_cells
        for output in cell.get("outputs", [])
        if output.get("output_type") == "error"
    ]
    markdown = "\n".join(
        "".join(cell.get("source", []))
        for cell in cells
        if cell.get("cell_type") == "markdown"
    )
    return {
        "exists": True,
        "path": str(path.relative_to(ROOT)),
        "cells": len(cells),
        "code_cells": len(code_cells),
        "executed_code_cells": len(executed),
        "errors": len(errors),
        "has_completion_text": bool(re.search(r"completion|complete", markdown, re.I)),
    }


def inspect_context(path: Path | None = None) -> dict[str, Any]:
    """Inspect documented top-level Markdown sections without changing the file."""
    context_path = path or ROOT / "project_context" / "analysis_context.md"
    if not context_path.exists():
        return {"exists": False, "sections": [], "path": str(context_path.relative_to(ROOT))}
    text = context_path.read_text(encoding="utf-8")
    sections = re.findall(r"^## (.+)$", text, re.MULTILINE)
    return {
        "exists": True,
        "path": str(context_path.relative_to(ROOT)),
        "sections": sections,
        "has_bivariate": bool(
            re.search(r"^# Phase 1:\s+Bivariate Analysis\s*$", text, re.MULTILINE)
            or any(section.strip().lower() == "bivariate_analysis" for section in sections)
        ),
    }


def inspect_project() -> dict[str, Any]:
    """Return a complete read-only project state snapshot."""
    registry = load_registry()
    stages = []
    for stage in sorted(registry.get("stages", []), key=lambda item: item["order"]):
        plan = ROOT / stage["plan"] if stage.get("plan") else None
        notebook = ROOT / stage["notebook"] if stage.get("notebook") else None
        stages.append(
            {
                **stage,
                "plan_exists": bool(plan and plan.exists()),
                "notebook_inspection": inspect_notebook(notebook) if notebook else None,
            }
        )
    return {
        "registry": registry,
        "stages": stages,
        "context": inspect_context(),
    }


def next_stage(snapshot: dict[str, Any]) -> dict[str, Any] | None:
    """Return the first non-complete stage in roadmap order."""
    return next(
        (stage for stage in snapshot["stages"] if stage.get("status") != "complete"),
        None,
    )


def format_report(snapshot: dict[str, Any]) -> str:
    """Format a human-readable read-only inspection report."""
    lines = ["Ames Housing Project Inspection", "=" * 32, ""]
    for stage in snapshot["stages"]:
        notebook = stage["notebook_inspection"] or {}
        lines.append(f"[{stage['status']}] {stage['id']} - {stage['name']}")
        lines.append(f"  Plan: {'yes' if stage['plan_exists'] else 'no'}")
        lines.append(f"  Notebook: {'yes' if notebook.get('exists') else 'no'}")
        if notebook.get("exists"):
            lines.append(
                "  Saved execution: "
                f"{notebook.get('executed_code_cells', 0)}/{notebook.get('code_cells', 0)} code cells; "
                f"errors={notebook.get('errors', 0)}"
            )
        lines.append(
            "  Registry evidence: "
            f"execution_validated={stage.get('execution_validated', False)}, "
            f"documentation_validated={stage.get('documentation_validated', False)}"
        )
        lines.append("")

    context = snapshot["context"]
    lines.append(f"Context file: {'present' if context['exists'] else 'missing'}")
    lines.append(f"Context sections: {', '.join(context['sections'])}")
    lines.append(f"Bivariate context documented: {'yes' if context['has_bivariate'] else 'no'}")
    upcoming = next_stage(snapshot)
    if upcoming:
        lines.extend(["", f"Next stage: {upcoming['id']} - {upcoming['name']}"])
    else:
        lines.extend(["", "Next stage: none; all registry stages are complete"])
    return "\n".join(lines)


def main() -> None:
    print(format_report(inspect_project()))


if __name__ == "__main__":
    main()
