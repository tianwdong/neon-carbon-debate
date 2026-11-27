#!/usr/bin/env python3
"""Validate neon-carbon-debate repository structure, SKILL.md contract, and privacy hygiene."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "neon-carbon-debate"
SKILL_PATH = SKILL_DIR / "SKILL.md"
REFERENCE_PATH = SKILL_DIR / "references" / "models-and-hosts.md"

MAX_SKILL_LINES = 90

FORBIDDEN_SKILL_PATTERNS = [
    ("hardcoded_gemini_neon", re.compile(r"gemini-4-neon", re.IGNORECASE)),
    ("hardcoded_gemini_carbon", re.compile(r"gemini-4-carbon", re.IGNORECASE)),
    ("hardcoded_gemini_flash", re.compile(r"gemini-3\.8-flash", re.IGNORECASE)),
    ("hardcoded_gpt_model", re.compile(r"\bgpt-\d", re.IGNORECASE)),
    ("hardcoded_claude_model", re.compile(r"\bclaude-(?:opus|sonnet|haiku|fable)\b", re.IGNORECASE)),
    ("hardcoded_qwen_model", re.compile(r"\bqwen\d", re.IGNORECASE)),
    ("t3_delegate_task", re.compile(r"\bdelegate_task\b")),
    ("t3_thread_send", re.compile(r"\bt3_thread_send\b")),
    ("t3_orchestrator_capabilities", re.compile(r"\borchestrator_capabilities\b")),
]

REQUIRED_SKILL_MARKERS = [
    "references/models-and-hosts.md",
    "辩手 A",
    "辩手 B",
    "模式：同旗舰双隔离",
    "硬阻断",
    "有状态宿主",
    "无状态宿主",
    "CONVERGED",
    "SHIFTED",
    "MAINTAINING_DISSENT",
    "Steelman",
    "Pre-Mortem",
    "Double Crux",
    "双盲独立",
    "既定双案攻防",
    "正反权衡双视角",
    "Step 0",
    "Step 1",
    "Step 2",
    "Step 3",
    "事实纠偏闸门",
    "全程说人话",
    "需要你拍板的事",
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
    line_count = len(content.splitlines())
    if line_count > MAX_SKILL_LINES:
        raise AssertionError(f"SKILL.md exceeds {MAX_SKILL_LINES} lines ({line_count} lines)")

    frontmatter = parse_frontmatter(content)
    if frontmatter.get("name") != "neon-carbon-debate":
        raise AssertionError(f"Expected name 'neon-carbon-debate', got {frontmatter.get('name')!r}")
    description = frontmatter.get("description", "")
    if len(description) < 40:
        raise AssertionError("Frontmatter description is missing or too short")
    if "gemini" in description.lower():
        raise AssertionError("Frontmatter description must stay model-agnostic and not mention Gemini")

    for label, pattern in FORBIDDEN_SKILL_PATTERNS:
        match = pattern.search(content)
        if match:
            raise AssertionError(f"SKILL.md must stay model/host-agnostic ({label}): found {match.group(0)!r}")

    missing = [marker for marker in REQUIRED_SKILL_MARKERS if marker not in content]
    if missing:
        raise AssertionError(f"SKILL.md is missing required protocol markers: {missing}")


def validate_references_and_repo() -> None:
    if not REFERENCE_PATH.is_file():
        raise AssertionError(f"Missing skill reference file: {REFERENCE_PATH.relative_to(ROOT)}")
    ref_text = REFERENCE_PATH.read_text(encoding="utf-8")
    if not re.search(r"Last Verified:\s*\d{4}-\d{2}-\d{2}", ref_text):
        raise AssertionError("references/models-and-hosts.md must declare 'Last Verified: YYYY-MM-DD'")
    if "non-normative" not in ref_text.lower():
        raise AssertionError("references/models-and-hosts.md must include an explicit non-normative snapshot warning")

    readme_en = ROOT / "README.md"
    readme_zh = ROOT / "README.zh-CN.md"
    license_file = ROOT / "LICENSE"
    workflow_file = ROOT / ".github" / "workflows" / "validate.yml"
    for path in (readme_en, readme_zh, license_file, workflow_file):
        if not path.is_file():
            raise AssertionError(f"Missing required repository file: {path.relative_to(ROOT)}")

    en_text = readme_en.read_text(encoding="utf-8")
    zh_text = readme_zh.read_text(encoding="utf-8")
    if "README.zh-CN.md" not in en_text:
        raise AssertionError("README.md must link to README.zh-CN.md")
    if "README.md" not in zh_text:
        raise AssertionError("README.zh-CN.md must link to README.md")
    ref_rel = "skills/neon-carbon-debate/references/models-and-hosts.md"
    if ref_rel not in en_text or ref_rel not in zh_text:
        raise AssertionError(f"Both READMEs must link to {ref_rel}")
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
    validate_references_and_repo()
    validate_privacy()
    print("validate_skill: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
