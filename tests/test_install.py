"""End-to-end installer checks. No client installation or real profile is needed."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
NAME = "scientific-plots-guru"


def files(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class InstallerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.home = base / "mock home"
        self.home.mkdir()
        self.project = base / "project α"
        self.project.mkdir()
        self.script = base / "install.py"
        shutil.copyfile(REPO / "install.py", self.script)
        self.source = base / "skills" / NAME
        for filename in (
            "SKILL.md",
            "LICENSE.txt",
            "agents/openai.yaml",
            "references/plot.md",
        ):
            path = self.source / filename
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"v1")
        self.shared = self.home / ".agents/skills" / NAME
        self.claude = self.home / ".claude/skills" / NAME
        self.google = self.home / ".gemini/config/skills" / NAME
        self.marker = self.shared.with_name(f".{NAME}.sha256")

    def cli(self, *args, ok=True):
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        result = subprocess.run(
            [sys.executable, "-I", str(self.script), *args],
            cwd=self.project,
            check=False,
            env=env,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_user_lifecycle(self):
        self.cli("all", "--check", ok=False)
        self.cli("all", "--dry-run")
        self.assertEqual(list(self.home.iterdir()), [])
        self.assertEqual(len(self.cli("all").splitlines()), 3)
        for path in (self.shared, self.claude, self.google):
            self.assertEqual(files(path), files(self.source))
        mtime = self.marker.stat().st_mtime_ns
        self.cli("codex", "gemini", "claude", "antigravity")
        self.cli("all", "--check")
        self.assertEqual(self.marker.stat().st_mtime_ns, mtime)
        (self.source / "SKILL.md").write_bytes(b"v2")
        (self.source / "references/plot.md").unlink()
        self.cli("all", "--check", ok=False)
        self.cli("all", ok=False)
        self.cli("all", "--update", "--dry-run")
        self.assertEqual((self.shared / "SKILL.md").read_bytes(), b"v1")
        self.cli("all", "--update")
        self.cli("all", "--check")
        self.assertEqual(files(self.shared), files(self.source))
        self.cli("all", "--uninstall", "--dry-run")
        self.assertTrue(self.shared.is_dir())
        self.cli("all", "--uninstall")
        self.cli("all", "--uninstall")
        self.assertEqual(files(self.home), {})
        self.assertFalse(self.shared.exists())

    def test_project_and_shared_paths(self):
        self.cli("codex", "--project", "nonexistent", ok=False)
        self.cli("all", "--project", str(self.source), ok=False)
        self.assertFalse((self.source / ".agents").exists())
        self.assertEqual(list(self.project.iterdir()), [])
        project = ["--project", str(self.project)]
        self.assertEqual(len(self.cli("all", *project).splitlines()), 2)
        self.assertTrue((self.project / ".claude/skills" / NAME).is_dir())
        self.assertTrue((self.project / ".agents/skills" / NAME).is_dir())
        self.cli("antigravity", "gemini", "codex", *project, "--check")
        self.assertEqual(list(self.home.iterdir()), [])

    def test_conflict_preflight(self):
        self.google.mkdir(parents=True)
        (self.google / "mine").write_bytes(b"private")
        before = files(self.home)
        for args in ([], ["--update"], ["--uninstall"]):
            self.cli("all", *args, ok=False)
            self.assertEqual(files(self.home), before)
            self.assertFalse(self.shared.exists())

    def test_edits_and_damaged_receipt(self):
        self.cli("gemini")
        for name in ("new.txt", "SKILL.md", None):
            path = self.shared / name if name else self.marker
            data = path.read_bytes() if path.exists() else None
            path.write_bytes(b"edited")
            before = files(self.home)
            for flag in ("--update", "--uninstall", "--check"):
                self.cli("codex", flag, ok=False)
                self.assertEqual(files(self.home), before)
            if data is None:
                path.unlink()
            else:
                path.write_bytes(data)
        (self.shared / "extra").mkdir()
        self.cli("codex", "--uninstall", ok=False)

    def test_links(self):
        external = self.project / "external"
        external.mkdir()
        parent = self.home / ".agents"
        try:
            parent.symlink_to(external, target_is_directory=True)
        except (OSError, NotImplementedError) as error:
            self.skipTest(f"Cannot create symlink: {error}")
        self.cli("codex", ok=False)
        self.assertEqual(list(external.iterdir()), [])
        parent.unlink()
        self.cli("codex")
        for path in (self.shared / "SKILL.md", self.marker):
            saved = path.read_bytes()
            path.unlink()
            path.symlink_to(external / "missing")
            self.cli("codex", "--uninstall", ok=False)
            self.assertTrue(path.is_symlink())
            path.unlink()
            path.write_bytes(saved)
        (self.source / "link").symlink_to(self.marker)
        self.cli("all", "--update", ok=False)
        self.assertFalse(self.claude.exists())

    def test_incomplete_source(self):
        (self.source / "SKILL.md").unlink()
        self.cli("all", ok=False)
        self.assertEqual(list(self.home.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
