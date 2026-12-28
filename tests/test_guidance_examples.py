from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tests.project_fixture import NON_UI, SOURCE


def python_recipe(document: str, marker: str) -> str:
    text = (SOURCE / document).read_text()
    block = text.split(marker, 1)[1]
    return block.split("\n", 1)[1].split("\nPY\n", 1)[0] + "\n"


class GuidanceRecipeTests(unittest.TestCase):
    def test_impeccable_context_uses_project_local_pinned_cache(self):
        if NON_UI and not (SOURCE / "docs/design/setup.md").exists():
            self.assertFalse((SOURCE / "docs/design.md").exists())
            return
        document = (SOURCE / "docs/design/setup.md").read_text()
        recipe = document.split("```sh\n", 1)[1].split("\n```", 1)[0]
        source_scripts = SOURCE / ".agents/skills/impeccable/scripts"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            scripts = root / ".agents/skills/impeccable/scripts"
            scripts.mkdir(parents=True)
            shutil.copy2(source_scripts / "impeccable", scripts / "impeccable")
            shutil.copy2(source_scripts / "VERSION", scripts / "VERSION")
            version = (scripts / "VERSION").read_text().strip()
            binary = root / ".repo-state/impeccable/bin" / version / "impeccable"
            binary.parent.mkdir(parents=True)
            binary.write_text('#!/bin/sh\nprintf "cached-engine:%s\\n" "$1"\n')
            binary.chmod(0o755)
            env = {"HOME": str(root / "unavailable-home"), "PATH": os.defpath}
            result = subprocess.run(
                ["sh", "-c", recipe], cwd=root, env=env, text=True, capture_output=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "cached-engine:context")
            self.assertFalse((root / "unavailable-home/.impeccable").exists())

    def test_impeccable_context_populates_project_cache_after_verified_download(self):
        if NON_UI and not (SOURCE / "docs/design/setup.md").exists():
            self.assertFalse((SOURCE / "docs/design.md").exists())
            return
        document = (SOURCE / "docs/design/setup.md").read_text()
        recipe = document.split("```sh\n", 1)[1].split("\n```", 1)[0]
        source_scripts = SOURCE / ".agents/skills/impeccable/scripts"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            scripts = root / ".agents/skills/impeccable/scripts"
            scripts.mkdir(parents=True)
            for name in ("impeccable", "VERSION"):
                shutil.copy2(source_scripts / name, scripts / name)
            release = root / "release"
            release.write_text('#!/bin/sh\nprintf "downloaded-engine:%s\\n" "$1"\n')
            (root / "release.sha256").write_text(
                hashlib.sha256(release.read_bytes()).hexdigest() + "  release\n"
            )
            fake_bin = root / "fake-bin"
            fake_bin.mkdir()
            curl = fake_bin / "curl"
            curl.write_text(
                "#!/bin/sh\n"
                'while [ "$1" != "-o" ]; do shift; done\n'
                "out=$2; url=$3\n"
                'case "$url" in *.sha256) cp "$MOCK_RELEASE.sha256" "$out" ;; '
                '*) cp "$MOCK_RELEASE" "$out" ;; esac\n'
            )
            curl.chmod(0o755)
            env = {
                "HOME": str(root / "unavailable-home"),
                "PATH": str(fake_bin) + os.pathsep + os.defpath,
                "MOCK_RELEASE": str(release),
            }
            result = subprocess.run(
                ["sh", "-c", recipe], cwd=root, env=env, text=True, capture_output=True
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "downloaded-engine:context")
            version = (scripts / "VERSION").read_text().strip()
            cached = root / ".repo-state/impeccable/bin" / version / "impeccable"
            self.assertEqual(cached.read_bytes(), release.read_bytes())
            self.assertFalse((root / "unavailable-home/.impeccable").exists())
            cached.unlink()
            (root / "release.sha256").write_text("0" * 64 + "  release\n")
            refused = subprocess.run(
                ["sh", "-c", recipe], cwd=root, env=env, text=True, capture_output=True
            )
            self.assertNotEqual(refused.returncode, 0)
            self.assertIn("checksum mismatch", refused.stderr)
            self.assertNotIn("downloaded-engine:context", refused.stdout)
            self.assertFalse(cached.exists())

    def test_skill_path_recipe_refuses_missing_or_escaping_bodies(self):
        code = python_recipe(
            "docs/skills.md", "mise exec -- python - \"$SKILL_DIR\" <<'PY'"
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            skill = root / ".agents/skills/emil-design-eng"
            skill.mkdir(parents=True)
            command = [sys.executable, "-", str(skill)]
            missing = subprocess.run(
                command, input=code, cwd=root, text=True, capture_output=True
            )
            self.assertNotEqual(missing.returncode, 0)
            (skill / "SKILL.md").write_text("# Skill\n")
            local = subprocess.run(
                command, input=code, cwd=root, text=True, capture_output=True
            )
            self.assertEqual(local.returncode, 0)
            outside = Path(directory) / "global"
            outside.mkdir()
            (outside / "SKILL.md").write_text("# Global\n")
            (skill / "agents").symlink_to(outside, target_is_directory=True)
            escaped = subprocess.run(
                command, input=code, cwd=root, text=True, capture_output=True
            )
            self.assertNotEqual(escaped.returncode, 0)
            self.assertIn("escapes project", escaped.stderr)

    def test_checksum_recipe_requires_uninitialized_source_and_actual_bytes(self):
        code = python_recipe(
            "docs/template-maintenance.md", "mise exec -- python - <<'PY'"
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".template").mkdir()
            metadata = root / ".template/metadata.json"
            metadata.write_text(
                json.dumps(
                    {"initialized": False, "managed_files": {"README.md": "old"}}
                )
            )
            (root / "README.md").write_bytes(b"changed\n")
            result = subprocess.run(
                [sys.executable, "-"],
                input=code,
                cwd=root,
                text=True,
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0)
            data = json.loads(metadata.read_text())
            self.assertEqual(
                data["managed_files"]["README.md"],
                hashlib.sha256(b"changed\n").hexdigest(),
            )
            data["initialized"] = True
            metadata.write_text(json.dumps(data))
            before = metadata.read_bytes()
            result = subprocess.run(
                [sys.executable, "-"],
                input=code,
                cwd=root,
                text=True,
                capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(metadata.read_bytes(), before)
