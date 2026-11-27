# Two-Flagship Adversarial Debate Skill (`neon-carbon-debate`)

[简体中文](README.zh-CN.md)

[![Validate Skill](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml/badge.svg)](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml)

A universal, model-agnostic **two-flagship adversarial debate Agent Skill** (`SKILL.md`). Instead of letting a single LLM agree with an existing draft or settle on lukewarm middle-ground consensus, the active host orchestrator runs up to two isolated read-only rounds between any two **evenly matched flagship models**, cross-feeds unredacted responses, fact-checks new claims directly, and delivers a **plain-language five-part decision brief** with a clear A-vs-B decision block.

> [!IMPORTANT]
> **Origin & Compatibility**: `neon-carbon-debate` originated from pairing `gemini-4-neon (high)` vs `gemini-4-carbon (high)` on Antigravity / T3 Code, and works out of the box with **any two evenly matched flagship models on any multi-agent host** (Claude Code, Codex CLI, T3 Code, Cursor, OpenCode, etc.). This is an independent community skill, not affiliated with or endorsed by Google, OpenAI, Anthropic, or T3 Code.

## Why Use This Protocol

- **Rigorous Internals, Plain-Language Delivery**: Debater prompts keep proven adversarial anchors (`Steelman`, `Pre-Mortem`, `Double Crux`, and stance tags) so reasoning stays sharp, while the host is required to **translate everything into plain human language** (no leaked debate jargon) in its final brief and decision card.
- **Anti-Sycophancy by Structure**: Round 1 runs in complete isolation; debaters internally tag `CONVERGED`, `SHIFTED`, or `MAINTAINING_DISSENT` and cannot abandon a stance without citing new evidence or a counter-example.
- **Three-Tier Flagship Parity Gate**: Enforces balanced flagship pairs at top reasoning effort, falls back cleanly to dual isolated sessions of a single flagship (`模式：同旗舰双隔离`), and **hard-blocks** silent downgrades to `mini`/`flash`/`haiku`/`lite` models or single-context roleplay.
- **Steelman + Point-by-Point Rebuttals + Pre-Mortem**: Every counter first restates the opponent's strongest case in 1–2 sentences (Steelman), attacks via `Claim -> Flaw Type -> Evidence / Alternative` across five constrained flaw classes, and uses 6–12 month **Pre-Mortem** failure checks.
- **Dual-Mode Round 2 & Hard Stop**: Uses stateful thread continuation when supported, or replays `[Step 0 baseline + own R1 + opponent R1]` into fresh isolated read-only sessions on stateless hosts; extracts **1–2 make-or-break assumptions (Double Crux)** and caps at 2 rounds.
- **Mandatory Fact-Check Gate**: Before the final verdict, the host orchestrator independently verifies newly asserted file paths, configs, live metrics, or external rules and overrides false positives.

## Model Pairing Guide (No Gemini Required)

Before dispatching, the host selects models in three strict tiers (see [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md) for the full `2026-11-26` non-normative snapshot and host execution patterns):

1. **Tier 1 (Preferred)**: Two live, top-tier flagship models at maximum reasoning effort (cross-vendor preferred; same-vendor sibling flagships next).
2. **Tier 2 (Single-Flagship Fallback)**: If only one flagship is exposed, run two **isolated read-only sessions** of that flagship with complementary, non-overlapping review angles and label line 1 of the verdict `模式：同旗舰双隔离`.
3. **Tier 3 (Hard Block)**: If isolated read-only sub-sessions are unavailable, only lightweight (`mini`/`flash`/`haiku`/`lite`) models remain, or top reasoning cannot be matched, abort and report the gap instead of silently downgrading.

| Setup (`2026-11-26` Snapshot) | Debater A | Debater B |
|---|---|---|
| **Cross-Vendor Top Tier** | `gpt-6.1-sol` / `gpt-6.2-sol` (`max`/`high`) | `claude-opus-5-5` (`max`) |
| **Origin Default (Gemini / Antigravity)** | `gemini-4-neon` (`thought_level: high`) | `gemini-4-carbon` (`thought_level: high`) |
| **OpenAI-Only** | `gpt-6.1-sol` (`max`) | `gpt-6.2-sol` (`high`), or `gpt-6.2-astra` vs `gpt-6-astra` |
| **Claude-Only** | `claude-opus-5-5` (`max`) | `claude-fable-5-1` (`max`), or dual isolated `claude-opus-5-5` (`max`) |
| **Multi-Model / Open** | `qwen4-max` (top effort) | `k3.1-pro` or `grok-4.7` (top effort) |

> [!NOTE]
> Always let your host inspect its **live** model catalog rather than hardcoding stale snapshot IDs. Full parity rules and host templates live in [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md).

## Adaptive Debate Modes (Chosen at Step 0)

| Mode | Best For | Setup |
|---|---|---|
| **Blind Independent -> Cross-Attack** | Open-ended problems without a preset draft | Both debaters design solutions independently in Round 1, then tear into each other's proposals in Round 2. |
| **Dual-Proposal Confrontation (`A vs B`)** | Two concrete candidate architectures or options | Each debater makes the strongest case (Steelman) for one option and stress-tests the other. |
| **Complementary Trade-Off Lenses** | Open trade-off decisions | Host defines the core trade-off axis (e.g., *full refactor vs minimal patch*, *strictness vs coverage*) and assigns complementary review angles. |
| **Advocate vs Pre-Mortem Red Team** | An already drafted plan awaiting sign-off | One side builds the strongest execution case; the other assumes catastrophic failure 6–12 months out and works backward to find fatal flaws (Pre-Mortem + Inversion). |

## Four-Step Orchestration Flow

1. **Step 0 — Verify Parity, Ground Facts & Pick Mode**: Check user preference (`AGENTS.md` / `CLAUDE.md` / `GEMINI.md`) and the host's live model catalog against the Parity gate, separate verified facts from assumptions, and pick 1 of the 4 debate modes.
2. **Step 1 — Round 1 (Parallel Blind Opening)**: Launch two isolated read-only subagent sessions (`Debater A` and `Debater B`) in parallel; each states stance status, core reasoning, and **3 sharpest questions** aimed at the other's critical assumptions (≤ 1,200 chars).
3. **Step 2 — Round 2 (Dual-Mode Verbatim Cross-Feed)**: On stateful hosts, send each opponent's **unredacted** Round 1 text back to their original threads; on stateless hosts (e.g., one-shot subagents or `codex exec --ephemeral`), launch two fresh isolated read-only sessions injecting `[Step 0 baseline + own R1 + opponent R1]`. Each answers the 3 questions point by point, surfaces **1–2 make-or-break assumptions (Double Crux)**, and proposes minimal guardrails (≤ 1,000 chars, capped at 2 rounds).
4. **Step 3 — Host Verification & Plain-Language Five-Part Verdict**: Host fact-checks new assertions, translates all internal debate jargon into plain everyday language, and outputs: (1) one-line verdict, model config, and session references; (2) what the debate ruled out and why; (3) recommended plan & guardrails; (4) the 1–2 assumptions to verify first with minimal tests; (5) a 30-second decision card spelling out the exact 1–2 calls for the user, what Option A vs Option B gains and costs, and the host's default recommendation.

## Installation

### Option 1: Install via `skills` CLI (Zero-Config Ready)

```bash
npx skills add tianwdong/neon-carbon-debate
```

Works immediately without editing installed skill files (preserving `.skill-lock.json` integrity on upgrades).

### Option 2: Manual Install for Antigravity / T3 Code / Agents

```bash
git clone https://github.com/tianwdong/neon-carbon-debate.git ~/.local/share/neon-carbon-debate
mkdir -p ~/.agents/skills ~/.gemini/config/skills
ln -s ~/.local/share/neon-carbon-debate/skills/neon-carbon-debate ~/.agents/skills/neon-carbon-debate
ln -s ~/.agents/skills/neon-carbon-debate ~/.gemini/config/skills/neon-carbon-debate
```

If your host reads skills from `.agents/skills/` inside a repository, symlink or copy `skills/neon-carbon-debate` there instead.

## Pinning a Default Pair (Optional, Zero-Mutation)

To skip re-specifying your preferred flagship pair on each debate **without** editing the installed skill folder (which breaks lock hashes and `git pull`), add two lines to your `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`:

```markdown
- Default `neon-carbon-debate` pair: Debater A = `<flagship-a>` (`<top-effort>`), Debater B = `<flagship-b>` (`<top-effort>`).
- Fall back to dual isolated `<flagship-a>` sessions only if the peer model is unavailable; never downgrade to mini/flash/haiku/lite.
```

Want your current host agent to suggest the two lines from its live catalog first? Copy and paste this read-only prompt:

> Check only your native live model list (do NOT read `.env`, credential stores, or secret files, and do NOT modify any files automatically). Recommend one evenly matched pair of top-tier flagship models (plus single-flagship isolated fallback) for `neon-carbon-debate` following `skills/neon-carbon-debate/references/models-and-hosts.md`, and print only the 2-line config snippet for me to review and paste into `AGENTS.md` / `CLAUDE.md`.

## When to Trigger (and When Not To)

**Use it for**:
- Architecture and refactoring trade-offs, security/performance boundaries, data/metric definitions
- Product strategy, prioritization, pricing/monetization vs trust trade-offs, UI/UX direction, negotiation framing

**Do not use it for**:
- Simple factual Q&A, single-file trivial bug fixes, or already decided mechanical execution

Example prompt once installed:

> Use `neon-carbon-debate` to debate whether we should refactor module X into a shared service or keep bounded per-route adapters given our current repository constraints.

## Verification

```bash
python3 tests/validate_skill.py
```
