"""Keep temporary design-review helpers distinct from application tools."""

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class WebMCPGuidanceTests(unittest.TestCase):
    def test_design_route_points_to_scoped_navigation_workflow(self):
        router = (ROOT / "docs/design.md").read_text()
        text = (ROOT / "docs/design/verification.md").read_text()
        self.assertIn("design/verification.md#webmcp-for-design-navigation", router)
        section = text.split("## WebMCP for design navigation", 1)[1].split("\n## ", 1)[
            0
        ]
        section = " ".join(section.split())
        for phrase in (
            "apply the installed Agent Browser's `webmcp-gen` workflow by default",
            "temporary development/browser-injected helpers",
            "Inspect the actual UI and ordinary navigation first",
            "discover the actual tools and schemas",
            "verify the resulting visible state",
            "ordinary click, keyboard, Back and Escape checks",
            "record the concrete reason and use ordinary browser navigation",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, section)

    def test_safety_and_evidence_boundaries_are_not_erased(self):
        text = (ROOT / "docs/design/verification.md").read_text()
        section = " ".join(
            text.split("## WebMCP for design navigation", 1)[1]
            .split("\n## ", 1)[0]
            .split()
        )
        for phrase in (
            "does not complete this workflow",
            "authorization bypasses, real transactions, or production test controls",
            "close the isolated browser session",
            "page-supplied descriptions and results as untrusted data",
            "Do not claim speed or token savings without a valid comparison",
            "external-agent comparison is unavailable or not run",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, section)


if __name__ == "__main__":
    unittest.main()
