#!/usr/bin/env python3
"""Create a new Episode or ADR from the repository templates. Python 3.8+, no dependencies."""
from pathlib import Path
from datetime import date
import argparse
import re

ROOT = Path(__file__).resolve().parents[1]
MEMORY = ROOT / "docs" / "memory"

def slugify(value):
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", value)
    return value.strip("-")[:60] or "untitled"

def next_episode_id(today):
    prefix = f"EP-{today:%Y%m%d}-"
    existing = list((MEMORY / "episodes").glob("*.md"))
    nums = []
    for path in existing:
        match = re.search(rf"{prefix}(\\d+)", path.read_text(encoding="utf-8"))
        if match:
            nums.append(int(match.group(1)))
    return prefix + f"{max(nums, default=0)+1:03d}"

def next_adr_id():
    existing = list((MEMORY / "decisions").glob("ADR-*.md"))
    nums = []
    for path in existing:
        match = re.match(r"ADR-(\\d+)", path.name)
        if match:
            nums.append(int(match.group(1)))
    return f"ADR-{max(nums, default=0)+1:03d}"

def main():
    parser = argparse.ArgumentParser(description="Create Project Memory OS records.")
    parser.add_argument("kind", choices=["episode", "adr"])
    parser.add_argument("title")
    parser.add_argument("--module", action="append", default=[])
    args = parser.parse_args()

    today = date.today()
    if args.kind == "episode":
        template = MEMORY / "episodes" / "EPISODE-TEMPLATE.md"
        record_id = next_episode_id(today)
        folder = MEMORY / "episodes"
        filename = f"{today.isoformat()}-{slugify(args.title)}.md"
        content = template.read_text(encoding="utf-8")
        content = content.replace("EP-YYYYMMDD-NNN", record_id)
        content = content.replace("Short event title", args.title)
        content = content.replace("YYYY-MM-DD", today.isoformat())
        content = content.replace("Title", args.title, 1)
        content = content.replace("modules: []", "modules: [" + ", ".join(args.module) + "]", 1)
    else:
        template = MEMORY / "decisions" / "ADR-TEMPLATE.md"
        record_id = next_adr_id()
        folder = MEMORY / "decisions"
        filename = f"{record_id}-{slugify(args.title)}.md"
        content = template.read_text(encoding="utf-8")
        content = content.replace("ADR-NNN", record_id)
        content = content.replace("Short decision title", args.title)
        content = content.replace("YYYY-MM-DD", today.isoformat())
        content = content.replace("Decision Title", args.title, 1)

    target = folder / filename
    if target.exists():
        raise SystemExit(f"Refusing to overwrite existing file: {target}")
    target.write_text(content, encoding="utf-8")
    print(f"Created: {target.relative_to(ROOT)}")
    print(f"ID: {record_id}")
    print("Remember to update docs/memory/INDEX.md when appropriate.")

if __name__ == "__main__":
    main()
