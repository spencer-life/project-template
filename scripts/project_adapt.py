#!/usr/bin/env python3
"""Prune generated-project navigation, leaving personalization for human review."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

try:
    from scripts.agent_map import adapt, validate
except ModuleNotFoundError:
    from agent_map import adapt, validate


def plan(root: Path, scope: str) -> dict[str, str]:
    if scope not in {"ui", "undecided", "established-non-ui"}:
        raise ValueError("choose the whole project's scope, not the current task")
    metadata = json.loads((root / ".template/metadata.json").read_text())
    if metadata.get("initialized") is not True:
        raise ValueError("initialize the generated project first")
    errors = validate(root)
    if errors:
        raise ValueError("; ".join(errors))
    data = adapt(json.loads((root / "docs/agent-map.json").read_text()), scope)
    agents = (root / "AGENTS.md").read_text()
    start = agents.find("- For new projects, follow")
    end = agents.find("- Use or reuse an issue", start)
    if start >= 0 and end > start:
        agents = (
            agents[:start]
            + (
                "- Adapt project guidance to the actual stack and workflow using\n"
                "  [Project adaptation](docs/project-adaptation.md).\n"
            )
            + agents[end:]
        )
    if scope == "established-non-ui":
        agents = agents.replace(
            "Select all relevant routes, including `motion`\nfor every motion task.",
            "Select all relevant project routes.",
        )
    return {
        "docs/agent-map.json": json.dumps(data, indent=2) + "\n",
        "AGENTS.md": agents,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scope", required=True, choices=("ui", "undecided", "established-non-ui")
    )
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = Path.cwd()
    changes = plan(root, args.scope)
    for relative in changes:
        path = root / relative
        if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"unsafe output path: {relative}")
    for relative, content in changes.items():
        if args.apply:
            (root / relative).write_text(content)
        print(relative)
    print("Navigation only; review and personalize guidance before setup is complete.")


if __name__ == "__main__":
    main()
