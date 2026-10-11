from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = (
    ROOT / ".github/workflows/ci.yml",
    ROOT / ".template/ci.public.yml",
)


class WorkflowCredentialTests(unittest.TestCase):
    def test_security_mise_tasks_receive_no_github_token(self):
        for workflow in WORKFLOWS:
            with self.subTest(workflow=workflow.name):
                content = workflow.read_text()
                self.assertIn("run: mise run security:secrets", content)
                self.assertIn("run: mise run security:workflows", content)
                self.assertNotIn("MISE_GITHUB_TOKEN", content)
                self.assertNotIn("github.token", content)
