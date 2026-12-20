"""Build web uploads and a local installer from one skill. Python 3.9+, stdlib."""

import io
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
NAME = "scientific-plots-guru"
SOURCE = ROOT / "skills" / NAME
OUT = ROOT / "packages"


def files():
    """Allow document types explicitly. Never package extra files from a profile."""
    paths = ["SKILL.md", "LICENSE.txt", "agents/openai.yaml"]
    paths += sorted(
        path.relative_to(SOURCE).as_posix()
        for path in (SOURCE / "references").glob("*.md")
    )
    for path in paths:
        item = SOURCE / path
        if item.is_symlink() or item.parent.is_symlink() or item.name.startswith("."):
            raise ValueError(f"Unexpected skill file: {item}")
    return {path: (SOURCE / path).read_bytes() for path in paths}


def archive(data, prefix="", *, root_files=()):
    stream = io.BytesIO()
    # Fixed ZIP metadata and uncompressed text give portable, reproducible bytes.
    with ZipFile(stream, "w") as bundle:

        def add(path, payload):
            info = ZipInfo(path)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, payload)

        for name in root_files:
            path = ROOT / name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f"Expected a regular file: {path}")
            add(name, path.read_bytes())
        for name, payload in data.items():
            add(prefix + name, payload)
    return stream.getvalue()


def handbook(data):
    """Flatten the markdown for chats without a skill loader."""
    parts = []
    for name, payload in data.items():
        if not name.endswith(".md"):
            continue
        md = payload.decode()
        if name == "SKILL.md":
            md = md.split("---\n", 2)[2].strip()
        else:
            md = f'<a id="{Path(name).stem}"></a>\n\n' + md
        md = re.sub(
            r"\((?:references/)?([\w-]+)\.md(?:#([\w-]+))?\)",
            lambda m: f"(#{m[2] or m[1]})",
            md,
        )
        parts.append(md.strip())
    parts.append("## License\n\n" + data["LICENSE.txt"].decode().strip())
    return ("\n\n".join(parts) + "\n").encode()


def outputs():
    data = files()
    return {
        f"{NAME}-claude.zip": archive(data, f"{NAME}/"),
        f"{NAME}-gemini.zip": archive(data),
        f"{NAME}-chatgpt.zip": archive(
            data, f"skills/{NAME}/", root_files=("plugin.json",)
        ),
        f"{NAME}-local.zip": archive(
            data, f"skills/{NAME}/", root_files=("install.py", "LICENSE")
        ),
        f"{NAME}.md": handbook(data),
    }


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for filename, content in outputs().items():
        (OUT / filename).write_bytes(content)
        print(f"packages/{filename} ({len(content)} bytes)")
