from __future__ import annotations

import tempfile
import tomllib
import unittest
from pathlib import Path

from scripts.mise_project import environment


class MiseProjectTests(unittest.TestCase):
    def test_isolates_tools_and_tasks_without_mutating_inherited_config(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            original = root / "global"
            original.mkdir()
            file = original / "config.toml"
            file.write_text('[tools]\nnode = "latest"\n')
            inherited = {
                "MISE_CONFIG_DIR": str(original),
                "HTTPS_PROXY": "proxy",
                "MISE_GITHUB_TOKEN": "test-placeholder",
                "PATH": "/bin",
            }
            env = environment(root, inherited)
            self.assertEqual(file.read_text(), '[tools]\nnode = "latest"\n')
            self.assertNotEqual(env["MISE_CONFIG_DIR"], str(original))
            config = tomllib.loads(Path(env["MISE_GLOBAL_CONFIG_FILE"]).read_text())
            self.assertNotIn("tools", config)
            self.assertEqual(config["task_config"]["includes"], [])
            self.assertEqual(
                config["settings"]["task"]["disable_paths"], [str(original / "tasks")]
            )
            self.assertEqual(env["HTTPS_PROXY"], inherited["HTTPS_PROXY"])
            self.assertEqual(env["MISE_GITHUB_TOKEN"], inherited["MISE_GITHUB_TOKEN"])
