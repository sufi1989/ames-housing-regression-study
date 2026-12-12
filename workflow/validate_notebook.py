"""Static notebook validation. This module never executes notebook cells."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from inspect_project import ROOT, inspect_notebook, load_registry


def validate_notebook(path: Path) -> dict[str, Any]:
    """Validate JSON structure, saved execution evidence, and saved errors."""
    try:
        result = inspect_notebook(path)
    except json.JSONDecodeError as exc:
        return {
            "exists": path.exists(),
            "path": str(path.relative_to(ROOT)),
            "valid": False,
            "issues": [f"Invalid notebook JSON: {exc}"],
        }
    if not result["exists"]:
        result["valid"] = False
        result["issues"] = ["Notebook file does not exist"]
        return result

    issues: list[str] = []
    try:
        notebook = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        result["valid"] = False
        result["issues"] = [f"Invalid notebook JSON: {exc}"]
        return result

    if "cells" not in notebook:
        issues.append("Notebook has no cells array")
    if result["errors"]:
        issues.append(f"Notebook contains {result['errors']} saved error output(s)")
    if result["code_cells"] and result["executed_code_cells"] != result["code_cells"]:
        issues.append("Not all code cells have saved execution counts")

    result["valid"] = not issues
    result["issues"] = issues
    return result


def validate_stage(stage_id: str) -> dict[str, Any]:
    registry = load_registry()
    try:
        stage = next(stage for stage in registry["stages"] if stage["id"] == stage_id)
    except StopIteration as exc:
        raise ValueError(f"Unknown stage: {stage_id}") from exc
    return validate_notebook(ROOT / stage["notebook"])


def main() -> None:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage_id")
    args = parser.parse_args()
    result = validate_stage(args.stage_id)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["valid"] else 1)


if __name__ == "__main__":
    main()
