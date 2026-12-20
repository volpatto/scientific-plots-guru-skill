"""Exercise release preparation without network access, credentials or Git tags."""

import hashlib
import json
import re
import tempfile
import unittest
from pathlib import Path

import build
import release


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((build.ROOT / "plugin.json").read_bytes())
        self.tag = "v" + self.manifest["version"]
        self.skill = (build.SOURCE / "SKILL.md").read_text(encoding="utf-8")

    def test_website(self):
        for key in ("homepage", "repository"):
            self.assertEqual(self.manifest[key], release.SITE)
            self.assertIn(f'  {key}: "{release.SITE}"', self.skill.split("---\n", 2)[1])
        interface = self.manifest["extensions"]["com.openai"]["interface"]
        self.assertEqual(interface["websiteURL"], release.SITE)
        guide = build.outputs()[f"{build.NAME}.md"].decode("utf-8")
        for document in (self.skill, guide):
            _, metadata, instructions = document.split("---\n", 2)
            self.assertIn(release.SITE, metadata)
            self.assertNotIn(release.SITE, instructions)

    def test_staged_assets_and_links(self):
        with tempfile.TemporaryDirectory() as folder:
            out = Path(folder) / "release"
            release.prepare(self.tag, out)
            with self.assertRaises(FileExistsError):
                release.prepare(self.tag, out)
            assets = out / "assets"
            generated = build.outputs()
            names = set(generated) | {"SHA256SUMS"}
            self.assertEqual({p.name for p in assets.iterdir()}, names)
            sums = (assets / "SHA256SUMS").read_text().splitlines()
            self.assertEqual(len(sums), len(generated))
            for name, data in generated.items():
                self.assertEqual((assets / name).read_bytes(), data)
                self.assertIn(f"{hashlib.sha256(data).hexdigest()}  {name}", sums)
            for file, suffix in [
                (build.ROOT / "README.md", "latest/download"),
                (out / "NOTES.md", "download/" + self.tag),
            ]:
                prefix = re.escape(f"{release.SITE}/releases/{suffix}/")
                links = re.findall(prefix + r"([^)\s]+)\)", file.read_text("utf-8"))
                self.assertEqual(set(links), names)

    def test_only_current_notes_and_matching_stable_tags(self):
        manifest = {"version": "1.2.3"}
        skill = '---\nmetadata:\n  version: "1.2.3"\n---\n'
        log = "# Changes\n## v1.2.3\nLatest fixes\n## v1.2.2\nEarlier fixes\n"
        notes = release.release_notes("v1.2.3", manifest, skill, log)
        self.assertIn("Latest fixes", notes)
        self.assertNotIn("Earlier fixes", notes)
        for tag in ("v1.2.4", "1.2.3", "v01.2.3", "v1.2.3-rc.1", "v1.2.3/foo"):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                release.release_notes(tag, manifest, skill, log)
        with self.assertRaises(ValueError):
            release.release_notes("v1.2.3", manifest, skill.replace("3", "4"), log)
        with self.assertRaises(ValueError):
            release.release_notes("v1.2.3", manifest, skill, "## v1.2.2\nOld\n")
