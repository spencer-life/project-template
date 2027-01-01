"""Test shell profile selection without a network or a Blood installation."""

import platform
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "prepare-blood.sh"


@unittest.skipUnless(
    platform.system() == "Linux" and platform.machine() == "x86_64",
    "Blood preparation targets Linux x86-64",
)
class BloodProfileTests(unittest.TestCase):
    def test_prepare_keeps_profile_through_activation_and_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            shutil.copyfile(SCRIPT, home / SCRIPT.name)
            (home / "blood-suite.sh").write_text(
                """set -eu
mkdir -p "$HOME/.local/share/setup-blood"
printf '%s\\n' "$*" >> "$HOME/commands"
if [ "$1" = env ]; then echo 'export BLOOD_TEST_ACTIVE=1'; fi
if [ "$1" = doctor ] || [ "$1" = verify ]; then
    test "$BLOOD_TEST_ACTIVE" = 1
fi
"""
            )
            for option in ([], ["--profile", "ready"], ["--profile=tools"]):
                with self.subTest(option=option):
                    log = home / "commands"
                    log.write_text("")
                    subprocess.run(
                        ["bash", SCRIPT.name, *option, "--github"],
                        cwd=home,
                        env={"HOME": tmp, "PATH": "/usr/bin:/bin"},
                        capture_output=True,
                        check=True,
                    )
                    self.assertEqual(
                        log.read_text().splitlines(),
                        [
                            " ".join(["setup", *option, "--github"]),
                            *[
                                " ".join([cmd, *option])
                                for cmd in ("env", "doctor", "verify")
                            ],
                        ],
                    )
