"""Verify the inherited policy does not restore blanket KETA approval."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class MergePolicyTests(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_default_and_high_risk_gates(self):
        workflow = self.read("docs/git-workflow.md")
        self.assertIn("## Risk-based merge policy", workflow)
        self.assertIn("Low risk (auto-merge by default)", workflow)
        self.assertIn(
            "Moderate risk (auto-merge after appropriate verification)", workflow
        )
        self.assertIn(
            "High risk (hold for independent review and specific user approval)",
            workflow,
        )
        self.assertIn("KETA is **optional**", workflow)
        self.assertIn("source of\nrequired checks", workflow)
        self.assertIn("per-PR auto-merge", workflow)
        self.assertNotIn("Merge only after KETA review", workflow)

    def test_route_links_and_boundaries(self):
        for path in (
            "AGENTS.md",
            "docs/pr-disposition.md",
            "docs/environments.md",
            "docs/repository-setup.md",
            "docs/template-maintenance.md",
        ):
            with self.subTest(path=path):
                content = self.read(path).lower()
                self.assertIn("risk-based", content)
                self.assertNotIn("#keta-merge-approval", content)
        self.assertIn("per-PR auto-merge", self.read("docs/repository-setup.md"))
        self.assertIn("Muse never merges", self.read("docs/environments.md"))
        self.assertIn(
            "High-risk changes still need independent review", self.read("AGENTS.md")
        )


if __name__ == "__main__":
    unittest.main()
