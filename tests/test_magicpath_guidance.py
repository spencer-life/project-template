"""Keep the design routes consistent about MagicPath and its boundaries."""

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MagicPathGuidanceTests(unittest.TestCase):
    def test_routes_point_to_early_use(self):
        router = (ROOT / "docs/design.md").read_text()
        resources = (ROOT / "docs/design/resources.md").read_text()
        workflow = (ROOT / "docs/design/workflow.md").read_text()
        self.assertIn("design/workflow.md#use-magicpath-early", router)
        self.assertIn("workflow.md#use-magicpath-early", resources)
        self.assertIn("use the MagicPath plugin early", workflow)
        self.assertIn("before committing to implementation", workflow)
        self.assertNotIn("MagicPath are options", router)
        self.assertNotIn("They are not implementation gates", resources)

    def test_execution_and_exception_boundaries_are_explicit(self):
        text = (ROOT / "docs/design/workflow.md").read_text()
        section = text.split("### Use MagicPath early", 1)[1].split("\n### ", 1)[0]
        section = " ".join(section.split())
        for phrase in (
            "does not prove plugin access",
            "identity, tokens, required",
            "do not create duplicate projects",
            "already approved relevant concept",
            "is not plugin execution",
            "the plugin is unavailable, access was denied",
            "nonvisual or minor correction",
            '"Optional" alone is not a reason',
            "Do not require paid purchases, new credentials, public",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, section)


if __name__ == "__main__":
    unittest.main()
