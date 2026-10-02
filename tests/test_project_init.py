from __future__ import annotations

import hashlib
import json
import os
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.project_init import (
    Change,
    InitError,
    apply_changes,
    build_plan,
    github_repository,
)


def make_template(root: Path) -> None:
    files = {
        "README.md": (
            b"# Project template\n\n<!-- template:project-name -->\n\n"
            b"Project instructions.\n"
        ),
        ".github/workflows/ci.yml": b"name: private-ci\n",
        "renovate.json": b'{"extends":["private/default"]}\n',
        ".template/ci.public.yml": b"name: public-ci\n",
        ".template/renovate.public.json": b'{"extends":["config:best-practices"]}\n',
    }
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    metadata = {
        "template": "spencer-life/project-template",
        "version": 1,
        "initialized": False,
        "project": None,
        "visibility": None,
        "managed_files": {
            path: hashlib.sha256((root / path).read_bytes()).hexdigest()
            for path in ("README.md", ".github/workflows/ci.yml", "renovate.json")
        },
    }
    (root / ".template/metadata.json").write_text(
        json.dumps(metadata), encoding="utf-8"
    )


class GithubRemoteTests(unittest.TestCase):
    def test_parses_supported_https_and_ssh_forms(self) -> None:
        for remote in (
            "https://github.com/acme/widget.git",
            "https://github.com/acme/widget",
            "git@github.com:acme/widget.git",
            "ssh://git@github.com/acme/widget.git",
        ):
            with self.subTest(remote=remote):
                self.assertEqual(github_repository(remote), "acme/widget")

    def test_rejects_non_github_and_unsupported_remote_forms(self) -> None:
        for remote in (
            "https://example.com/acme/widget.git",
            "git@gitlab.com:acme/widget.git",
            "./widget",
        ):
            with self.subTest(remote=remote), self.assertRaises(InitError):
                github_repository(remote)


class ProjectInitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        make_template(self.root)
        self.remote = "git@github.com:acme/widget.git"

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_public_plan_switches_only_allowlisted_files(self) -> None:
        changes, _ = build_plan(self.root, "widget", "public", self.remote)
        plan = {change.path: change.content for change in changes}
        self.assertEqual(
            set(plan),
            {
                "README.md",
                ".github/workflows/ci.yml",
                "renovate.json",
                ".template/metadata.json",
            },
        )
        self.assertIn(b"# widget", plan["README.md"])
        self.assertNotIn(b"<!-- template:project-name -->", plan["README.md"])
        self.assertEqual(plan["README.md"], b"# widget\n\nProject instructions.\n")
        self.assertNotIn(b"\n\n\n", plan["README.md"])
        self.assertEqual(plan[".github/workflows/ci.yml"], b"name: public-ci\n")
        self.assertEqual(
            plan["renovate.json"], b'{"extends":["config:best-practices"]}\n'
        )

    def test_private_plan_keeps_private_config(self) -> None:
        changes, _ = build_plan(self.root, "widget", "private", self.remote)
        plan = {change.path: change.content for change in changes}
        self.assertNotIn(".github/workflows/ci.yml", plan)
        self.assertNotIn("renovate.json", plan)

    def test_template_source_origin_is_rejected(self) -> None:
        with self.assertRaisesRegex(InitError, "template source"):
            build_plan(
                self.root,
                "project-template",
                "private",
                "https://github.com/spencer-life/project-template.git",
            )

    def test_remote_name_must_match_requested_name(self) -> None:
        with self.assertRaisesRegex(InitError, "does not match origin"):
            build_plan(self.root, "other", "private", self.remote)

    def test_modified_managed_file_refuses_without_partial_writes(self) -> None:
        readme_path = self.root / "README.md"
        readme_path.write_text("# Someone's edit\n", encoding="utf-8")
        before_metadata = (self.root / ".template/metadata.json").read_bytes()
        with self.assertRaisesRegex(InitError, "differs from the packaged template"):
            build_plan(self.root, "widget", "public", self.remote)
        self.assertEqual(readme_path.read_text(encoding="utf-8"), "# Someone's edit\n")
        self.assertEqual(
            (self.root / ".template/metadata.json").read_bytes(), before_metadata
        )

    def test_apply_is_idempotent_for_same_project(self) -> None:
        changes, _ = build_plan(self.root, "widget", "public", self.remote)
        apply_changes(self.root, changes)
        self.assertEqual(build_plan(self.root, "widget", "public", self.remote)[0], [])
        with self.assertRaisesRegex(InitError, "different project or visibility"):
            build_plan(self.root, "widget", "private", self.remote)

    def test_local_mode_deletes_hosted_config_and_is_idempotent(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        changes, metadata = build_plan(self.root, "offline-widget", "local")
        plan = {change.path: change.content for change in changes}
        self.assertEqual(plan[".github/workflows/ci.yml"], None)
        self.assertEqual(plan["renovate.json"], None)
        self.assertEqual(metadata["project"], "local:offline-widget")
        self.assertEqual(metadata["visibility"], "local")

        apply_changes(self.root, changes)
        self.assertFalse((self.root / ".github/workflows/ci.yml").exists())
        self.assertFalse((self.root / "renovate.json").exists())
        self.assertTrue((self.root / ".template/ci.public.yml").is_file())
        self.assertTrue((self.root / ".template/renovate.public.json").is_file())
        self.assertEqual(build_plan(self.root, "offline-widget", "local")[0], [])

    def test_local_mode_requires_git_root_without_any_remote(self) -> None:
        with self.assertRaisesRegex(
            InitError, "requires this checkout to be a Git repository"
        ):
            build_plan(self.root, "offline-widget", "local")

        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(
            [
                "git",
                "remote",
                "add",
                "origin",
                "https://github.com/spencer-life/project-template.git",
            ],
            cwd=self.root,
            check=True,
        )
        with self.assertRaisesRegex(InitError, "no remotes"):
            build_plan(self.root, "offline-widget", "local")
        subprocess.run(["git", "remote", "remove", "origin"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "remote", "add", "backup", "https://example.invalid/repo.git"],
            cwd=self.root,
            check=True,
        )
        with self.assertRaisesRegex(InitError, "backup"):
            build_plan(self.root, "offline-widget", "local")

    def test_local_mode_rejects_a_nested_git_root(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        nested = self.root / "nested"
        make_template(nested)
        with self.assertRaisesRegex(InitError, "Git repository root"):
            build_plan(nested, "offline-widget", "local")

    def test_apply_rolls_back_when_a_replace_fails(self) -> None:
        before = {
            relative: (self.root / relative).read_bytes()
            for relative in (
                "README.md",
                ".github/workflows/ci.yml",
                "renovate.json",
                ".template/metadata.json",
            )
        }
        changes, _ = build_plan(self.root, "widget", "public", self.remote)
        real_replace = __import__("os").replace
        calls = 0

        def fail_second_replace(source: str | Path, destination: str | Path) -> None:
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("injected replace failure")
            real_replace(source, destination)

        with patch("scripts.project_init.os.replace", side_effect=fail_second_replace):
            with self.assertRaisesRegex(OSError, "injected replace failure"):
                apply_changes(self.root, changes)
        for relative, content in before.items():
            self.assertEqual((self.root / relative).read_bytes(), content)

    def test_local_apply_rolls_back_deletions_when_a_write_fails(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        changes, _ = build_plan(self.root, "offline-widget", "local")
        before = {
            change.path: (self.root / change.path).read_bytes() for change in changes
        }
        real_replace = os.replace
        calls = 0

        def fail_first_write(source: str | Path, destination: str | Path) -> None:
            nonlocal calls
            calls += 1
            if calls == 1:
                raise OSError("injected write failure")
            real_replace(source, destination)

        with patch("scripts.project_init.os.replace", side_effect=fail_first_write):
            with self.assertRaisesRegex(OSError, "injected write failure"):
                apply_changes(self.root, changes)
        for relative, content in before.items():
            self.assertEqual((self.root / relative).read_bytes(), content)

    def test_apply_preserves_file_permissions(self) -> None:
        readme = self.root / "README.md"
        readme.chmod(0o640)
        changes, _ = build_plan(self.root, "widget", "public", self.remote)
        apply_changes(self.root, changes)
        self.assertEqual(stat.S_IMODE(os.stat(readme).st_mode), 0o640)

    def test_apply_rejects_file_and_parent_symlinks(self) -> None:
        outside = self.root.parent / f"{self.root.name}-outside"
        outside.write_text("outside", encoding="utf-8")
        try:
            (self.root / "README.md").unlink()
            (self.root / "README.md").symlink_to(outside)
            with self.assertRaisesRegex(InitError, "symlink"):
                apply_changes(self.root, [Change("README.md", b"changed")])
            (self.root / "README.md").unlink()
            (self.root / "README.md").write_bytes(b"safe")

            github = self.root / ".github"
            moved = self.root.parent / f"{self.root.name}-github"
            github.rename(moved)
            github.symlink_to(moved, target_is_directory=True)
            with self.assertRaisesRegex(InitError, "symlink"):
                apply_changes(
                    self.root, [Change(".github/workflows/ci.yml", b"changed")]
                )
        finally:
            outside.unlink(missing_ok=True)
            moved = self.root.parent / f"{self.root.name}-github"
            if moved.exists():
                github = self.root / ".github"
                if github.is_symlink():
                    github.unlink()
                moved.rename(github)


if __name__ == "__main__":
    unittest.main()
