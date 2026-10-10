from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.workflow_pilot import main


class WorkflowPilotTests(unittest.TestCase):
    def test_local_project_does_not_audit_the_inactive_public_asset(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".template").mkdir()
            (root / ".template/ci.public.yml").write_text("name: starter\n")
            with patch("scripts.workflow_pilot.Path.cwd", return_value=root):
                with patch("scripts.workflow_pilot.subprocess.run") as run:
                    self.assertEqual(main(), 0)
            run.assert_not_called()

    def test_only_active_yaml_is_checked_and_failure_is_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            workflows = root / ".github/workflows"
            workflows.mkdir(parents=True)
            (workflows / "workflow space.yaml").write_text("name: active\n")
            (workflows / "notes.txt").write_text("not a workflow\n")
            with patch("scripts.workflow_pilot.Path.cwd", return_value=root):
                with patch(
                    "scripts.workflow_pilot.subprocess.run",
                    return_value=subprocess.CompletedProcess([], 1),
                ) as run:
                    self.assertEqual(main(), 1)
            command = run.call_args.args[0]
            self.assertEqual(
                command[-2:], ["--", ".github/workflows/workflow space.yaml"]
            )
            self.assertIn("--no-online", command)
            self.assertIn("--no-baseline", command)


if __name__ == "__main__":
    unittest.main()
