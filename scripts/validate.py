#!/usr/bin/env python3
"""Validate basic Agent Skills structure and the starter JSONL evaluation set."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_frontmatter(path: Path) -> dict[str, str]:
    content = path.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = content.find("\n---\n", 4)
    if end < 0:
        raise ValueError("frontmatter is not closed")
    data: dict[str, str] = {}
    for line in content[4:end].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip("\"'")
    return data


def main() -> int:
    errors: list[str] = []
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("no skills/*/SKILL.md files found")

    for skill_file in skill_files:
        folder_name = skill_file.parent.name
        try:
            metadata = parse_frontmatter(skill_file)
            name = metadata.get("name", "")
            description = metadata.get("description", "")
            if not NAME_RE.fullmatch(name):
                errors.append(f"{skill_file}: invalid or missing name {name!r}")
            if name != folder_name:
                errors.append(f"{skill_file}: name must match directory {folder_name!r}")
            if not description or len(description) > 1024:
                errors.append(f"{skill_file}: description must be 1–1024 characters")
            for reference in re.findall(r"\breferences/([a-z0-9-]+\.md)\b", skill_file.read_text(encoding="utf-8")):
                if not (skill_file.parent / "references" / reference).is_file():
                    errors.append(f"{skill_file}: missing bundled reference {reference!r}")
        except Exception as exc:  # report all files in one run
            errors.append(f"{skill_file}: {exc}")

    eval_file = ROOT / "evals" / "test-cases.jsonl"
    if eval_file.exists():
        seen: set[str] = set()
        for line_number, line in enumerate(eval_file.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                item = json.loads(line)
                case_id = item.get("id")
                if not case_id or case_id in seen:
                    errors.append(f"{eval_file}:{line_number}: missing or duplicate id")
                seen.add(case_id)
                if not item.get("task") or not item.get("input"):
                    errors.append(f"{eval_file}:{line_number}: task and input are required")
            except Exception as exc:
                errors.append(f"{eval_file}:{line_number}: invalid JSON: {exc}")
    else:
        errors.append(f"missing {eval_file}")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(skill_files)} skills and evaluation cases successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
