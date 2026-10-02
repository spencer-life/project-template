from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import call, patch

from scripts.security import run_security


class SecurityRunnerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / ".github/workflows/nested").mkdir(parents=True)
        (self.root / ".github/workflows/z.yml").write_text("name: z\n")
        (self.root / ".github/workflows/nested/a.yaml").write_text("name: a\n")
        (self.root / ".github/workflows/ignored.txt").write_text("not yaml\n")
        public = self.root / ".template/ci.public.yml"
        public.parent.mkdir()
        public.write_text("name: portable\n")

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_audits_every_workflow_and_the_portable_workflow(self) -> None:
        with patch("scripts.security.subprocess.run") as runner:
            run_security(self.root)

        files = [
            ".github/workflows/nested/a.yaml",
            ".github/workflows/z.yml",
            ".template/ci.public.yml",
        ]
        self.assertEqual(
            runner.call_args_list,
            [
                call(["actionlint", *files], cwd=self.root, check=True),
                call(
                    ["zizmor", "--offline", "--no-progress", *files],
                    cwd=self.root,
                    check=True,
                ),
                call(
                    ["gitleaks", "git", "--redact", "--no-banner", "."],
                    cwd=self.root,
                    check=True,
                ),
            ],
        )

    def test_tool_failure_stops_and_propagates(self) -> None:
        failure = subprocess.CalledProcessError(9, ["zizmor"])
        with patch(
            "scripts.security.subprocess.run",
            side_effect=[None, failure],
        ) as runner:
            with self.assertRaises(subprocess.CalledProcessError) as caught:
                run_security(self.root)
        self.assertIs(caught.exception, failure)
        self.assertEqual(runner.call_count, 2)


if __name__ == "__main__":
    unittest.main()
