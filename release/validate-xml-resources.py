#!/usr/bin/env python3

import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


SKIP_DIRS = {".git", ".gradle", "build", "build-cache", ".cxx"}


def validate_xml(path: Path) -> str | None:
    try:
        ET.parse(path)
        return None
    except ET.ParseError as exc:
        return f"{path}: XML parse error: {exc}"
    except OSError as exc:
        return f"{path}: cannot read XML file: {exc}"


def validate_worktree(root: Path) -> list[str]:
    errors = []
    for path in root.rglob("*.xml"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        error = validate_xml(path)
        if error:
            errors.append(error)
    return errors


def validate_patch(patch_path: Path) -> list[str]:
    errors = []
    current_xml = None
    added_lines = []
    new_file = False

    def finish_current() -> None:
        nonlocal current_xml, added_lines, new_file
        if new_file and current_xml is not None and added_lines:
            content = "\n".join(added_lines) + "\n"
            try:
                ET.fromstring(content)
            except ET.ParseError as exc:
                errors.append(
                    f"{patch_path}: malformed XML in {current_xml}: {exc}"
                )
        current_xml = None
        added_lines = []
        new_file = False

    for line in patch_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("diff --git "):
            finish_current()
            parts = line.split()
            if len(parts) >= 4:
                path = parts[3]
                if path.startswith("b/") and path.endswith(".xml"):
                    current_xml = path[2:]
                else:
                    current_xml = None
        elif line.startswith("new file mode ") and current_xml is not None:
            new_file = True
        elif line.startswith("+++ ") and current_xml is not None:
            continue
        elif line.startswith("@@") and current_xml is not None:
            continue
        elif line.startswith("+") and new_file:
            added_lines.append(line[1:])
        elif line.startswith(("index ", "new file ", "deleted file ", "--- ", "-")):
            continue
        elif line.startswith(" ") or line == "":
            continue
        else:
            finish_current()

    finish_current()
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path)
    parser.add_argument("--patch", action="append", type=Path, default=[])
    parser.add_argument("--patch-dir", action="append", type=Path, default=[])
    args = parser.parse_args()

    errors = []
    if args.root:
        errors.extend(validate_worktree(args.root))
    patches = list(args.patch)
    for patch_dir in args.patch_dir:
        if not patch_dir.is_dir():
            errors.append(f"{patch_dir}: patch directory not found")
        else:
            patches.extend(sorted(patch_dir.rglob("*.patch")))

    for patch in patches:
        if not patch.is_file():
            errors.append(f"{patch}: patch file not found")
        else:
            errors.extend(validate_patch(patch))

    if errors:
        print("::error::XML resource validation failed", file=sys.stderr)
        for error in errors:
            print(f"::error::{error}", file=sys.stderr)
        return 1

    print("XML resource validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
