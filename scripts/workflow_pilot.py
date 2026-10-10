#!/usr/bin/env python3
"""Check actual workflows with the optional pinned jactionlint pilot."""

from __future__ import annotations

import subprocess
from pathlib import Path


def main() -> int:
    root = Path.cwd()
    directory = root / ".github/workflows"
    files = sorted(
        path.relative_to(root).as_posix()
        for path in directory.glob("*")
        if path.is_file() and path.suffix.lower() in {".yml", ".yaml"}
    )
    if not files:
        print("Intentionally inapplicable: no active GitHub workflow YAML files.")
        return 0
    try:
        result = subprocess.run(
            [
                "jactionlint",
                "--profile",
                "correctness",
                "--no-online",
                "--no-baseline",
                "--",
                *files,
            ],
            cwd=root,
            check=False,
        )
    except OSError as error:
        print(f"Workflow pilot unavailable: {error}")
        return 2
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
