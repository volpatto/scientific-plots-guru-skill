"""Check the web downloads, Markdown guide and extracted local installer."""

import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

import build

NAME = "scientific-plots-guru"
FIGURE_GUIDES = {
    "computational",
    "delivery",
    "graphical-abstracts",
    "plot-selection",
    "sources",
    "uncertainty",
}


def skill_files(root):
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file() and p.name != ".DS_Store"
    }


class PackageTests(unittest.TestCase):
    def test_skill_inventory(self):
        # Check against the intended contents independently of the builder's glob.
        expected = {"SKILL.md", "LICENSE.txt", "agents/openai.yaml"}
        expected.update(f"references/{name}.md" for name in FIGURE_GUIDES)
        self.assertEqual(set(skill_files(build.SOURCE)), expected)

    def test_distribution_matches_source(self):
        for name, contents in build.outputs().items():
            with self.subTest(name=name):
                self.assertEqual(
                    (build.OUT / name).read_bytes(), contents, "Run python build.py"
                )

    def test_zip_layout_and_contents(self):
        expected = skill_files(build.SOURCE)
        self.assertEqual(expected["LICENSE.txt"], (build.ROOT / "LICENSE").read_bytes())
        for client, prefix in (
            ("gemini", ""),
            ("claude", NAME + "/"),
            ("chatgpt", f"skills/{NAME}/"),
            ("local", f"skills/{NAME}/"),
        ):
            with (
                self.subTest(client=client),
                ZipFile(build.OUT / f"{NAME}-{client}.zip") as archive,
            ):
                self.assertIsNone(archive.testzip())
                names = archive.namelist()
                self.assertEqual(len(names), len(set(names)))
                if client == "local":
                    for file in ("install.py", "LICENSE"):
                        self.assertEqual(
                            archive.read(file), (build.ROOT / file).read_bytes()
                        )
                        names.remove(file)
                if client == "chatgpt":
                    self.assertEqual(
                        archive.read("plugin.json"),
                        (build.ROOT / "plugin.json").read_bytes(),
                    )
                    manifest = json.loads(archive.read("plugin.json"))
                    self.assertEqual(manifest["name"], NAME)
                    self.assertIn(
                        f'version: "{manifest["version"]}"',
                        expected["SKILL.md"].decode(),
                    )
                    names.remove("plugin.json")
                self.assertIn(prefix + "SKILL.md", names)
                self.assertEqual(set(names), {prefix + p for p in expected})
                for member in names:
                    self.assertIn(Path(member).suffix, (".md", ".yaml", ".txt"))
                    self.assertEqual(
                        archive.read(member), expected[member[len(prefix) :]]
                    )
                    archive.read(member).decode("utf-8")

    def test_extracted_local_installer(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp) / "unpacked installer"
            project = Path(temp) / "test project"
            project.mkdir()
            with ZipFile(build.OUT / f"{NAME}-local.zip") as archive:
                archive.extractall(folder)
            cmd = [
                sys.executable,
                "-I",
                "install.py",
                "codex",
                "--project",
                str(project),
            ]
            for flags in ([], ["--check"]):
                subprocess.run(cmd + flags, cwd=folder, check=True, capture_output=True)
            self.assertEqual(
                skill_files(project / ".agents" / "skills" / NAME),
                skill_files(build.SOURCE),
            )

    def test_document_links(self):
        sources = list(build.SOURCE.rglob("*.md"))
        for root in (build.ROOT, build.ROOT / "examples"):
            sources += list(root.glob("*.md"))
        sources += list(build.OUT.glob("*.md"))
        for path in sources:
            md = path.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)]+)\)", md):
                if link.startswith("https://"):
                    continue
                name, _, fragment = link.partition("#")
                target = (path.parent / name).resolve() if name else path
                self.assertTrue(target.is_relative_to(build.ROOT), link)
                self.assertTrue(target.exists(), (path, link))
                if fragment:
                    text = target.read_text(encoding="utf-8")
                    titles = re.findall("^#+ (.+)$", text, re.MULTILINE)
                    anchors = [
                        re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-")
                        for t in titles
                    ]
                    anchors += re.findall(r'<a id="([^"]+)">', text)
                    self.assertIn(fragment, anchors, link)

    def test_references_travel_with_skill(self):
        main = (build.SOURCE / "SKILL.md").read_text(encoding="utf-8")
        for ref in (build.SOURCE / "references").glob("*.md"):
            self.assertIn(f"(references/{ref.name})", main)
        combined = (build.OUT / f"{NAME}.md").read_text(encoding="utf-8")
        self.assertNotRegex(combined, r"\]\((?:references/)?[\w-]+\.md")
        self.assertNotIn("/Users/", combined)
        self.assertLess(len(main.encode("utf-8")), 24_000)

    def test_handbook_matches_the_complete_skill(self):
        # Reconcile each section with its source, allowing only local link rewrites.
        source = skill_files(build.SOURCE)
        guide = (build.OUT / f"{NAME}.md").read_text(encoding="utf-8")
        body, heading, license_text = guide.rpartition("\n## License\n")
        self.assertTrue(heading)
        self.assertEqual(license_text.strip(), source["LICENSE.txt"].decode().strip())
        sections = re.split(r'^<a id="([^"]+)"></a>$', body, flags=re.MULTILINE)
        self.assertCountEqual(sections[1::2], FIGURE_GUIDES)
        documents = {"SKILL.md": sections[0]}
        for name, text in zip(sections[1::2], sections[2::2]):
            documents[f"references/{name}.md"] = text
        for path, text in documents.items():
            with self.subTest(path=path):
                original = source[path].decode()
                for name in FIGURE_GUIDES:
                    for prefix in ("", "references/"):
                        link = f"]({prefix}{name}.md"
                        original = original.replace(link + ")", f"](#{name})")
                        original = original.replace(link + "#", "](#")
                self.assertEqual(text.strip(), original.strip())
