#!/usr/bin/env python3
"""Lightweight Project Memory OS structure and metadata validator. Python 3.8+, no dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MEMORY = ROOT / "docs" / "memory"

REQUIRED_FILES = [
    "INDEX.md", "PROJECT.md", "CURRENT_STATE.md", "ARCHITECTURE.md",
    "KNOWLEDGE.md", "CONVENTIONS.md", "SYSTEM.md"
]
REQUIRED_FRONTMATTER = {
    "episodes": ["id", "title", "type", "status", "created_at", "scope", "confidence"],
    "decisions": ["id", "title", "type", "status", "created_at", "scope", "confidence"],
    "knowledge": ["id", "title", "type", "status", "created_at", "scope", "confidence"],
    "modules": ["id", "title", "type", "status", "created_at", "scope", "confidence"],
    "procedures": ["id", "title", "type", "status", "created_at", "scope", "confidence"],
}

def frontmatter(text):
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    return parts[1] if len(parts) >= 3 else None

def main():
    errors, warnings = [], []
    for rel in REQUIRED_FILES:
        if not (MEMORY / rel).is_file():
            errors.append(f"Missing required file: docs/memory/{rel}")

    for folder, keys in REQUIRED_FRONTMATTER.items():
        path = MEMORY / folder
        if not path.exists():
            warnings.append(f"Missing directory: docs/memory/{folder}")
            continue
        for file in path.glob("*.md"):
            if file.name in {"README.md"} or "TEMPLATE" in file.name:
                continue
            fm = frontmatter(file.read_text(encoding="utf-8"))
            if fm is None:
                errors.append(f"{file.relative_to(ROOT)}: missing YAML front matter")
                continue
            for key in keys:
                if not re.search(rf"(?m)^{re.escape(key)}\s*:", fm):
                    errors.append(f"{file.relative_to(ROOT)}: missing metadata field '{key}'")

    # Check Markdown links in the memory index for obvious missing local targets.
    index = MEMORY / "INDEX.md"
    if index.exists():
        text = index.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#]+\.md)\)", text):
            resolved = (index.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"INDEX.md: broken local link: {target}")

    print("Project Memory OS validation")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for item in errors:
        print(f"ERROR: {item}")
    for item in warnings:
        print(f"WARNING: {item}")
    if not errors:
        print("OK: required structure and basic metadata checks passed.")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
