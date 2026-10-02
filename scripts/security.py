#!/usr/bin/env python3
"""Run the pinned workflow and secret audits for the current repository."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PUBLIC_WORKFLOW = ".template/ci.public.yml"


def workflow_files(root: Path) -> list[str]:
    """Return all workflow YAML files plus the portable public caller."""
    directory = root / ".github/workflows"
    files = sorted(
        path.relative_to(root).as_posix()
        for path in directory.rglob("*")
        if path.is_file() and path.suffix.lower() in {".yml", ".yaml"}
    )
    public = root / PUBLIC_WORKFLOW
    if not public.is_file():
        raise FileNotFoundError(
            f"required public workflow is missing: {PUBLIC_WORKFLOW}"
        )
    return [*files, PUBLIC_WORKFLOW]


def run_security(root: Path) -> None:
    files = workflow_files(root)
    commands = (
        ["actionlint", *files],
        ["zizmor", "--offline", "--no-progress", *files],
        ["gitleaks", "git", "--redact", "--no-banner", "."],
    )
    for command in commands:
        subprocess.run(command, cwd=root, check=True)


def main() -> int:
    try:
        run_security(Path.cwd())
    except subprocess.CalledProcessError as exc:
        print(
            f"security check failed: {exc.cmd[0]} exited with {exc.returncode}",
            file=sys.stderr,
        )
        return exc.returncode or 1
    except (FileNotFoundError, OSError) as exc:
        print(f"security check failed: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
