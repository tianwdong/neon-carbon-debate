#!/usr/bin/env python3
"""Validate neon-carbon-debate repository structure, SKILL.md contract, and privacy hygiene."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = ROOT / "skills" / "neon-carbon-debate" / "SKILL.md"

REQUIRED_SKILL_MARKERS = [
    "gemini-4-neon",
    "gemini-4-carbon",
    "thought_level",
    "high",
    "CONVERGED",
    "SHIFTED",
    "MAINTAINING_DISSENT",
    "Steelman",
    "Pre-Mortem",
    "Double Crux",
    "双盲独立",
    "既定双案攻防",
    "动态张力双轴",
    "Step 0",
    "Step 1",
    "Step 2",
    "Step 3",
    "事实纠偏闸门",
]

PRIVACY_PATTERNS = [
    ("absolute_home_path", re.compile(r"(?:/Users/|/home/|C:\\Users\\)[A-Za-z0-9._-]+")),
    ("personal_email", re.compile(r"[A-Za-z0-9._%+-]+@(?:gmail|qq|163|126|outlook|icloud)\.com\b", re.IGNORECASE)),
    ("private_ipv4", re.compile(r"\b(?:192\.168\.\d+\.\d+|10\.\d+\.\d+\.\d+|127\.0\.0\.1)\b")),
    ("token_prefix", re.compile(r"\b(?:ghp_|gho_|github_pat_|sk-[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_-]{20,})")),
]


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n([\s\S]+?)\n---\n", text)
    if not match:
        raise AssertionError("SKILL.md must begin with valid YAML frontmatter delimited by ---")
    raw = match.group(1)
    fields: dict[str, str] = {}
    current_key: str | None = None
    buffer: list[str] = []
    for line in raw.splitlines():
        if re.match(r"^[A-Za-z0-9_-]+\s*:", line):
            if current_key is not None:
                fields[current_key] = " ".join(buffer).strip()
            key, rest = line.split(":", 1)
            current_key = key.strip()
            val = rest.strip()
            buffer = [] if val in {">", ">-", "|", "|-"} else [val]
        elif current_key is not None and (line.startswith(" ") or line.startswith("\t")):
            buffer.append(line.strip())
    if current_key is not None:
        fields[current_key] = " ".join(buffer).strip()
    return fields


def validate_skill() -> None:
    if not SKILL_PATH.is_file():
        raise AssertionError(f"Missing skill definition: {SKILL_PATH}")
    content = SKILL_PATH.read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(content)
    if frontmatter.get("name") != "neon-carbon-debate":
        raise AssertionError(f"Expected name 'neon-carbon-debate', got {frontmatter.get('name')!r}")
    if len(frontmatter.get("description", "")) < 40:
        raise AssertionError("Frontmatter description is missing or too short")
    missing = [marker for marker in REQUIRED_SKILL_MARKERS if marker not in content]
    if missing:
        raise AssertionError(f"SKILL.md is missing required protocol markers: {missing}")


def validate_repo_files() -> None:
    readme_en = ROOT / "README.md"
    readme_zh = ROOT / "README.zh-CN.md"
    license_file = ROOT / "LICENSE"
    workflow_file = ROOT / ".github" / "workflows" / "validate.yml"
    for path in (readme_en, readme_zh, license_file, workflow_file):
        if not path.is_file():
            raise AssertionError(f"Missing required repository file: {path.relative_to(ROOT)}")
    if "README.zh-CN.md" not in readme_en.read_text(encoding="utf-8"):
        raise AssertionError("README.md must link to README.zh-CN.md")
    if "README.md" not in readme_zh.read_text(encoding="utf-8"):
        raise AssertionError("README.zh-CN.md must link to README.md")
    if "MIT License" not in license_file.read_text(encoding="utf-8"):
        raise AssertionError("LICENSE must contain MIT License text")


def validate_privacy() -> None:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8")
        for label, pattern in PRIVACY_PATTERNS:
            match = pattern.search(text)
            if match:
                raise AssertionError(f"Privacy/hygiene violation ({label}) in {path.relative_to(ROOT)}: {match.group(0)!r}")


def main() -> int:
    validate_skill()
    validate_repo_files()
    validate_privacy()
    print("validate_skill: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
