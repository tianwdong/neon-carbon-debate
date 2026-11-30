#!/usr/bin/env python3
"""Validate neon-carbon-debate repository structure, SKILL.md section contracts, and privacy hygiene."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "neon-carbon-debate"
SKILL_PATH = SKILL_DIR / "SKILL.md"
REFERENCE_PATH = SKILL_DIR / "references" / "models-and-hosts.md"

MAX_SKILL_LINES = 115
MAX_SKILL_CHARS = 7500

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
    "自动切分工 2",
    "不自动拉到极限超贵档",
    "硬阻断",
    "有状态宿主",
    "无状态或要求复审新开任务的宿主",
    "CONVERGED",
    "SHIFTED",
    "MAINTAINING_DISSENT",
    "Steelman",
    "Pre-Mortem",
    "Double Crux",
    "双盲独立",
    "既定双案攻防",
    "正反权衡双视角",
    "赛道 A",
    "赛道 B",
    "同方案双盲交叉审查",
    "同题双盲全审",
    "确认采纳",
    "降级延后",
    "反驳打掉",
    "Step 0",
    "Step 1",
    "Step 2",
    "Step 3",
    "事实纠偏闸门",
    "全程说人话",
    "需要你拍板的事",
    "需要你拍板的争议项",
]

REQUIRED_SECTION_MARKERS = {
    "Step 0": [
        "同档铁律",
        "客观事实基线",
        "防剧透铁律",
        "对象＋版本",
        "未做视觉实图核验（仅代码／结构审查）",
        "锁死同一数据集、切片与口径",
    ],
    "Step 1": [
        "赛道 A",
        "赛道 B",
        "编号分级问题清单",
        "直接通过",
        "资料深挖变体",
        "已完成",
        "零单方主观设计／分级分歧",
        "零未核实前提",
        "本次未做 Round 2 交叉复核",
        "早停直接进入 Step 3",
    ],
    "Step 2": [
        "原始任务",
        "待审原件",
        "含同版实图路径",
        "当前赛道",
        "赛道 A 输出 4 项",
        "赛道 B 输出 4 项",
        "按编号逐条复核对方 R1 清单",
        "确认采纳",
        "降级延后",
        "反驳打掉",
        "证实",
        "限缩",
        "否定",
        "Double Crux",
    ],
    "Step 3": [
        "强制事实纠偏闸门",
        "全程说人话",
        "禁静默删除、禁凑字数",
        "其余核验",
        "赛道 A（方案决策辩论）",
        "② **推荐做法与防踩坑底线**",
        "③ **辩论后推翻了什么**",
        "赛道 B（同方案双盲交叉审查／资料深挖）",
        "经主控实证成立",
        "主控实证覆盖单方误拒",
        "经证据支持的发现与反常样本",
        "仅收录经主控核验证伪或由提出方在 R2 主动撤回的条目",
        "需要你拍板的事",
        "需要你拍板的争议项",
    ],
}

REQUIRED_REFERENCE_MARKERS = [
    "Active Track",
    "Original Task",
    "Artifact",
    "Same-Version Visual Screenshots",
    "Track B",
    "Cross-Audit Triage",
    "Split 2",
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


def split_step_sections(content: str) -> dict[str, str]:
    matches = list(re.finditer(r"^###\s+(Step\s+[0-3])\b.*$", content, re.MULTILINE))
    sections: dict[str, str] = {}
    for idx, match in enumerate(matches):
        name = re.sub(r"\s+", " ", match.group(1).strip())
        start = match.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(content)
        sections[name] = content[start:end]
    return sections


def validate_skill_text(content: str) -> None:
    line_count = len(content.splitlines())
    if line_count > MAX_SKILL_LINES:
        raise AssertionError(f"SKILL.md exceeds {MAX_SKILL_LINES} lines ({line_count} lines)")
    char_count = len(content)
    if char_count > MAX_SKILL_CHARS:
        raise AssertionError(f"SKILL.md exceeds {MAX_SKILL_CHARS} chars ({char_count} chars)")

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

    sections = split_step_sections(content)
    for step_name, markers in REQUIRED_SECTION_MARKERS.items():
        if step_name not in sections:
            raise AssertionError(f"SKILL.md is missing required heading section: ### {step_name}")
        sec_text = sections[step_name]
        sec_missing = [m for m in markers if m not in sec_text]
        if sec_missing:
            raise AssertionError(f"SKILL.md section '{step_name}' is missing required markers: {sec_missing}")

    step1 = sections["Step 1"]
    if "可早停直接进入 Step 3" not in step1 or "双方放行判断一致" not in step1:
        raise AssertionError("SKILL.md Step 1 Track B early-stop must require matched verdict and objective verification")

    step3 = sections["Step 3"]
    if "亲自只读验证" not in step3:
        raise AssertionError("SKILL.md Step 3 must retain mandatory host read-only verification")
    track_a_pos_plan = step3.find("② **推荐做法与防踩坑底线**")
    track_a_pos_elim = step3.find("③ **辩论后推翻了什么**")
    if track_a_pos_plan == -1 or track_a_pos_elim == -1 or track_a_pos_plan > track_a_pos_elim:
        raise AssertionError("SKILL.md Step 3 Track A must keep recommended plan at required slot ② before eliminated items ③")


def validate_skill() -> None:
    if not SKILL_PATH.is_file():
        raise AssertionError(f"Missing skill definition: {SKILL_PATH}")
    content = SKILL_PATH.read_text(encoding="utf-8")
    validate_skill_text(content)


def validate_references_and_repo() -> None:
    if not REFERENCE_PATH.is_file():
        raise AssertionError(f"Missing skill reference file: {REFERENCE_PATH.relative_to(ROOT)}")
    ref_text = REFERENCE_PATH.read_text(encoding="utf-8")
    if not re.search(r"Last Verified:\s*\d{4}-\d{2}-\d{2}", ref_text):
        raise AssertionError("references/models-and-hosts.md must declare 'Last Verified: YYYY-MM-DD'")
    if "non-normative" not in ref_text.lower():
        raise AssertionError("references/models-and-hosts.md must include an explicit non-normative snapshot warning")
    ref_missing = [m for m in REQUIRED_REFERENCE_MARKERS if m not in ref_text]
    if ref_missing:
        raise AssertionError(f"references/models-and-hosts.md is missing dual-track replay markers: {ref_missing}")
    if "call `t3_thread_send(" in ref_text:
        raise AssertionError("references/models-and-hosts.md must not instruct Pattern A to force t3_thread_send on T3 reviews")

    pattern_c_match = re.search(r"### Pattern C:[\s\S]*?(?=\n---|\Z)", ref_text)
    if not pattern_c_match:
        raise AssertionError("references/models-and-hosts.md is missing Pattern C section")
    pattern_c = pattern_c_match.group(0)
    for token in ("Original Task", "Same-Version Visual Screenshots", "Active Track", "Track B Cross-Audit Triage"):
        if token not in pattern_c:
            raise AssertionError(f"references/models-and-hosts.md Pattern C is missing {token!r}")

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
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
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
