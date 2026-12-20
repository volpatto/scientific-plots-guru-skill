#!/usr/bin/env python3
"""Manage local copies of Scientific Plots Guru using only Python 3.9+."""

import argparse
import hashlib
import json
import shutil
import stat
import sys
import tempfile
from pathlib import Path

NAME = "scientific-plots-guru"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
SHARED = ".agents/skills"
CLIENTS = {
    "codex": SHARED,
    "claude": ".claude/skills",
    "antigravity": ".gemini/config/skills",
    "gemini": SHARED,
}


def mode(path):
    """Do not follow symlinks, including broken links and Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return 0
    attrs = getattr(info, "st_file_attributes", 0)
    if stat.S_ISLNK(info.st_mode) or attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Refusing linked path: {path}")
    return info.st_mode


def require_directory(path):
    if not stat.S_ISDIR(mode(path)):
        raise ValueError(f"Expected an existing directory: {path}")


def fingerprint(root):
    """Hash names, empty directories and file contents, independent of timestamps."""
    entries = {}

    def visit(folder):
        for path in folder.iterdir():
            key = path.relative_to(root).as_posix()
            kind = mode(path)
            if stat.S_ISDIR(kind):
                entries[key] = None
                visit(path)
            elif stat.S_ISREG(kind):
                entries[key] = hashlib.sha256(path.read_bytes()).hexdigest()
            else:
                raise ValueError(f"Unexpected file type: {path}")

    require_directory(root)
    visit(root)
    encoded = json.dumps(entries, sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest().encode() + b"\n"


def receipt(target):
    return target.with_name(f".{NAME}.sha256")


def plan(root, folder, wanted, args):
    parent = root
    for part in Path(folder).parts:
        parent /= part
        kind = mode(parent)
        if kind and not stat.S_ISDIR(kind):
            raise ValueError(f"Expected directory: {parent}")
    target = parent / NAME
    marker = receipt(target)
    installed, recorded = mode(target), mode(marker)
    if not installed and not recorded:
        if args.check:
            return target, "missing"
        return target, "absent" if args.uninstall else "install"
    if not stat.S_ISREG(recorded) or not installed:
        raise ValueError(f"Unmanaged copy or orphan receipt at {target}")
    current = fingerprint(target)
    if marker.read_bytes() != current:
        raise ValueError(
            f"Local changes or invalid receipt at {target}. Preserve and resolve manually."
        )
    if args.uninstall:
        return target, "uninstall"
    if current == wanted:
        return target, "current"
    if args.update:
        return target, "update"
    raise ValueError(f"Outdated copy at {target}. Run again with --update.")


def apply(target, action, wanted):
    if action not in {"install", "update", "uninstall"}:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    marker = receipt(target)
    # Keep the original intact until a verified replacement is ready.
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        new, digest = Path(temp) / "new", Path(temp) / "digest"
        if action != "uninstall":
            shutil.copytree(SOURCE, new, symlinks=True)
            if fingerprint(new) != wanted:
                raise ValueError(
                    "Source changed while copying. Retry with a stable source."
                )
            digest.write_bytes(wanted)
        backup = Path(temp) / "old"
        if action != "install":
            target.rename(backup)
        try:
            if action == "uninstall":
                marker.unlink()
            else:
                new.rename(target)
                try:
                    digest.replace(marker)
                except OSError:
                    target.rename(new)
                    raise
        except OSError:
            if action != "install":
                backup.rename(target)
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clients", nargs="+", choices=[*CLIENTS, "all"])
    parser.add_argument(
        "--project",
        type=Path,
        help="Install in this existing project instead of your home.",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Preview without writing files."
    )
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument(
        "--check",
        action="store_true",
        help="Verify installed copies match this version.",
    )
    actions.add_argument(
        "--update", action="store_true", help="Install or replace clean managed copies."
    )
    actions.add_argument(
        "--uninstall", action="store_true", help="Remove only clean managed copies."
    )
    args = parser.parse_args()
    root = args.project.expanduser().absolute() if args.project else Path.home()
    require_directory(root)
    wanted = None
    if root.resolve().is_relative_to(SOURCE.resolve()):
        raise ValueError("Choose a destination outside the source skill.")
    if not args.uninstall:
        require_directory(SOURCE.parent)
        wanted = fingerprint(SOURCE)
        for item in ("SKILL.md", "LICENSE.txt", "agents/openai.yaml"):
            if not (SOURCE / item).is_file():
                raise ValueError(f"Incomplete source: missing {item}")
        require_directory(SOURCE / "references")
    clients = CLIENTS if "all" in args.clients else args.clients
    folders = dict.fromkeys(
        SHARED if args.project and c == "antigravity" else CLIENTS[c] for c in clients
    )
    # Check every destination for conflicts before changing any.
    plans = [plan(root, folder, wanted, args) for folder in folders]
    for target, action in plans:
        if not args.dry_run:
            apply(target, action, wanted)
        print(f"{'[dry run] ' if args.dry_run else ''}{action}: {target}")
    return int(any(action == "missing" for _, action in plans))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(f"Installation error: {error}")
