from __future__ import annotations

import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.agent_map import adapt, validate
from scripts.project_adapt import plan
from scripts.project_init import apply_changes, build_plan

SOURCE = Path(__file__).resolve().parents[1]


class AgentMapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "project"
        shutil.copytree(
            SOURCE,
            self.root,
            ignore=shutil.ignore_patterns(
                ".git", "__pycache__", ".ruff_cache", ".repo-state"
            ),
        )
        self.data = json.loads((self.root / "docs/agent-map.json").read_text())

    def tearDown(self):
        self.temp.cleanup()

    def write(self, data):
        (self.root / "docs/agent-map.json").write_text(json.dumps(data))

    def test_repository_map_valid(self):
        self.assertEqual(validate(self.root), [])

    def test_schema_and_references(self):
        cases = [
            ("schema", lambda d: d.update(version=True)),
            ("duplicate", lambda d: d["routes"].append(copy.deepcopy(d["routes"][0]))),
            (
                "missing doc",
                lambda d: d["routes"][0]["reads"].append({"doc": "docs/missing.md"}),
            ),
            (
                "missing anchor",
                lambda d: d["routes"][0]["reads"].append({"doc": "AGENTS.md#missing"}),
            ),
            ("missing task", lambda d: d["routes"][0]["tasks"].append("missing")),
            (
                "unknown route",
                lambda d: d["routes"][0]["reads"].append({"route": "missing"}),
            ),
            (
                "cyclic",
                lambda d: d["routes"][0]["reads"].append(
                    {"route": "setup", "when": "Even conditional cycles are invalid"}
                ),
            ),
            (
                "invalid path",
                lambda d: d["routes"][0]["reads"].append({"doc": "../escape.md"}),
            ),
            (
                "invalid read/condition",
                lambda d: d["routes"][0]["reads"].append(
                    {"doc": "AGENTS.md", "when": ""}
                ),
            ),
            (
                "invalid read/condition",
                lambda d: d["routes"][0]["reads"].append(
                    {"doc": "AGENTS.md", "when": False}
                ),
            ),
            (
                "invalid read/condition",
                lambda d: d["routes"][0]["reads"].append(
                    {"doc": "AGENTS.md", "required": False}
                ),
            ),
            (
                "invalid read/condition",
                lambda d: d["routes"][0]["reads"].append(
                    {"doc": "AGENTS.md", "route": "skills"}
                ),
            ),
        ]
        for expected, change in cases:
            with self.subTest(expected=expected):
                data = copy.deepcopy(self.data)
                change(data)
                self.write(data)
                self.assertTrue(any(expected in e for e in validate(self.root)))

    def test_unsafe_paths_and_symlink(self):
        outside = Path(self.temp.name) / "outside.md"
        outside.write_text("# Outside")
        (self.root / "docs/escape.md").symlink_to(outside)
        for path in (
            "/tmp/doc.md",
            "https://example.com/a.md",
            "docs/escape.md",
            "docs\\a.md",
        ):
            with self.subTest(path=path):
                data = copy.deepcopy(self.data)
                data["routes"][0]["reads"].append({"doc": path})
                self.write(data)
                self.assertTrue(any("invalid path" in e for e in validate(self.root)))

    def test_required_and_conditional_reads_preserve_order(self):
        data = adapt(self.data, "ui")
        motion = next(r for r in data["routes"] if r["id"] == "motion")
        self.assertEqual(
            motion["reads"], [{"doc": "docs/design/emil-skills.md"}, {"route": "ui"}]
        )
        self.write(data)
        self.assertEqual(validate(self.root), [])
        data["routes"][0]["reads"].append(
            {"doc": "missing.md", "when": "Not currently applicable"}
        )
        self.write(data)
        self.assertTrue(any("missing doc" in e for e in validate(self.root)))

    def test_generated_adaptation_scopes_and_repeat(self):
        changes, _ = build_plan(
            self.root, "example", "private", "https://github.com/example/example.git"
        )
        apply_changes(self.root, changes)
        for scope in ("undecided", "ui", "established-non-ui"):
            with self.subTest(scope=scope):
                self.write(self.data)
                changes = plan(self.root, scope)
                for relative, content in changes.items():
                    (self.root / relative).write_text(content)
                data = json.loads(changes["docs/agent-map.json"])
                ids = {r["id"] for r in data["routes"]}
                self.assertFalse({"create", "maintenance"} & ids)
                self.assertTrue({"environments", "skills", "work", "delivery"} <= ids)
                self.assertEqual("motion" in ids, scope != "established-non-ui")
                self.assertEqual(validate(self.root), [])
                self.assertIn("(docs/agent-map.json)", changes["AGENTS.md"])
                self.assertIn("docs/environments.md", changes["AGENTS.md"])
                self.assertIn("docs/skills.md", changes["AGENTS.md"])
                self.assertIn("Use direct tools when sufficient.", changes["AGENTS.md"])
                self.assertIn("executor-owned validation", changes["AGENTS.md"])
                self.assertIn(
                    "Muse covers execution or coverage gaps", changes["AGENTS.md"]
                )
                self.assertIn("specific user", changes["AGENTS.md"])
                self.assertIn("merge approval", changes["AGENTS.md"])
                self.assertNotIn("docs/new-project.md", changes["AGENTS.md"])
                self.assertEqual(plan(self.root, scope), changes)
        shutil.rmtree(self.root / "docs/design")
        (self.root / "docs/design.md").unlink()
        self.assertEqual(validate(self.root), [])
        for path in (self.root / "docs/work").glob("000*.md"):
            self.assertIn("Template history:", path.read_text())
            self.assertNotIn("Status: open", path.read_text())

    def test_source_cannot_be_adapted(self):
        with self.assertRaisesRegex(ValueError, "initialize"):
            plan(self.root, "ui")

    def test_missing_root_discovery_fails(self):
        (self.root / "AGENTS.md").write_text("# No map")
        self.assertTrue(any("must link" in e for e in validate(self.root)))
