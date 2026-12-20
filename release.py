"""Prepare a stable GitHub release offline, using the same builder as the checkout."""

import argparse
import hashlib
import json
import re
from pathlib import Path

import build

SITE = "https://github.com/volpatto/scientific-plots-guru-skill"
NUMBER = r"(?:0|[1-9][0-9]*)"
TAG = re.compile(rf"v{NUMBER}\.{NUMBER}\.{NUMBER}")


def release_notes(tag, manifest, skill, changelog):
    if not TAG.fullmatch(tag) or tag != "v" + manifest["version"]:
        raise ValueError("Expected the stable tag vX.Y.Z matching plugin.json")
    header = skill.split("---\n", 2)[1]
    if re.findall(r'^  version: "([^"]+)"$', header, re.M) != [tag[1:]]:
        raise ValueError("SKILL.md metadata.version must match the tag")
    sections = re.split(r"^## +([^\n]+)\n", changelog, flags=re.M)
    if len(sections) < 3 or sections[1] != tag or not sections[2].strip():
        raise ValueError(f"Start CHANGELOG.md with a nonempty '## {tag}' section")
    base = f"{SITE}/releases/download/{tag}"
    return f"""{sections[2].strip()}

## Install

Upload the ZIP for your web client without extracting it.

[ChatGPT]({base}/{build.NAME}-chatgpt.zip) · [Claude]({base}/{build.NAME}-claude.zip) · [Gemini]({base}/{build.NAME}-gemini.zip)

For Codex, Claude Code, Antigravity or Gemini CLI, extract the [local installer]({base}/{build.NAME}-local.zip). In that directory run `python3 install.py codex` or select your client in the [installation guide]({SITE}/tree/{tag}#install).

[Markdown guide]({base}/{build.NAME}.md) · [SHA-256 checksums]({base}/SHA256SUMS) · [Project website]({SITE})
"""


def prepare(tag, output):
    manifest = json.loads((build.ROOT / "plugin.json").read_bytes())
    notes = release_notes(
        tag,
        manifest,
        (build.SOURCE / "SKILL.md").read_text(encoding="utf-8"),
        (build.ROOT / "CHANGELOG.md").read_text(encoding="utf-8"),
    )
    # Build from the tagged sources. Never include other files from packages/.
    files = build.outputs()
    checksums = "".join(
        f"{hashlib.sha256(data).hexdigest()}  {name}\n"
        for name, data in sorted(files.items())
    )
    output.mkdir(parents=True, exist_ok=False)
    assets = output / "assets"
    assets.mkdir()
    for name, data in files.items():
        (assets / name).write_bytes(data)
    (assets / "SHA256SUMS").write_bytes(checksums.encode("ascii"))
    (output / "NOTES.md").write_bytes(notes.encode("utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tag", help="Stable release tag, e.g. v1.0.0")
    parser.add_argument("--out", type=Path, default=Path("dist"), help="New directory")
    args = parser.parse_args()
    try:
        prepare(args.tag, args.out)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Prepared {args.tag} in {args.out} (offline)")
