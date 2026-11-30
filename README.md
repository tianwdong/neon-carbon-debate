# Two-Flagship Debate & Dual-Blind Review Skill (`neon-carbon-debate`)

[简体中文](README.zh-CN.md)

[![Validate Skill](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml/badge.svg)](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml)

A universal, model-agnostic **two-flagship decision debate & dual-blind review Agent Skill** (`SKILL.md`). At Step 0, the active host orchestrator **automatically routes** each request to the right track:

- **Track A — Adversarial Decision Debate**: When choosing between competing directions, trade-offs, or strategies, two evenly matched flagship models argue independently in Round 1 and cross-attack verbatim in Round 2.
- **Track B — Dual-Blind Independent Review & Cross-Audit**: When reviewing a single existing proposal, design doc, plan, or PR with no opposite direction, both flagships audit it blind in Round 1 and cross-verify/de-noise each other's findings in Round 2 instead of forcing one side to artificially defend flaws.

Both tracks share the same flagship parity gate, isolated read-only execution, verbatim Round 2 cross-feed, mandatory host fact-checking, and a **plain-language five-part brief**.

> [!IMPORTANT]
> **Origin & Compatibility**: `neon-carbon-debate` originated from pairing `gemini-4-neon (high)` vs `gemini-4-carbon (high)` on Antigravity / T3 Code, and works out of the box with **any two evenly matched flagship models on any multi-agent host** (Claude Code, Codex CLI, T3 Code, Cursor, OpenCode, etc.). This is an independent community skill, not affiliated with or endorsed by Google, OpenAI, Anthropic, or T3 Code.

## Why Use This Protocol

- **Automatic Step 0 Routing + Anti-Spoiler & Visual-Capture Gate**: Only explicit requests for head-to-head debate or competing options force Track A; single-proposal audits and batch data/artifact insight mining route to Track B by default. Short triggers (e.g., "review this") pin `target + version` up front (or ask one concise clarification if multiple candidates exist), while host bias/self-defense is strictly barred from Step 0 baselines. For UI/chart/slide reviews, same-version screenshots are attached (and replayed in R2) whenever capture and multimodal reads are available; otherwise visual coverage is explicitly marked unverified.
- **De-Noised Dual-Blind Review (and Insight Mining) + Strict Objective Early-Stop**: Track B Round 1 emits a verdict and numbered findings (`A1/B1...`; insight mining emits numbered findings + sample locators + evidence). Early-stop is allowed only when verdicts match, every blocking/major item is jointly caught (compatible fixes) or a host-verified objective mechanical flaw, with zero subjective/severity disputes and zero unverified assumptions (explicitly noting R2 was skipped). Round 2 triages every numbered peer item (`confirm` / `downgrade` / `refute`, or `verify` / `narrow` / `reject` for insight mining) plus self-withdrawal; Step 3 lets host-verified evidence override single-sided peer rejection.
- **Rigorous Internals, Plain-Language Delivery & One-Line Empty-Slot Folding**: Internal prompts retain proven cognitive anchors (`Steelman`, `Pre-Mortem`, `Double Crux`, stance tags) while user delivery translates everything into plain language. Slots ① and ② are always kept (Track A puts the recommended plan & guardrails in required slot ②); empty optional slots never get padded or silently dropped — they collapse into a single explicit footer receipt line.
- **Three-Tier Flagship Parity Gate**: Enforces balanced flagship pairs at matched high reasoning effort (typically `high`/`max`, without auto-escalating to extreme tiers like `ultra`/`ultrathink` unless requested), falls back cleanly to dual isolated sessions of a single flagship (`模式：同旗舰双隔离`, automatically switching Track B to Split 2 complementary lenses to avoid same-model echo), and **hard-blocks** silent downgrades to `mini`/`flash`/`haiku`/`lite` models or single-context roleplay.
- **Policy-Compliant Dual-Mode Round 2 & Mandatory Fact-Check Gate**: Continues original threads only on hosts that support and allow review continuation; on stateless hosts or orchestrators requiring fresh tasks per review round (such as T3 Code, one-shot subagents, or CLI `--ephemeral`), launches fresh isolated sessions with the full replay packet (`[Original Task + Artifact/Version Ref + Active Track + Step 0 baseline + own R1 + peer R1]`). Caps at 2 rounds, and requires the host to verify newly cited paths, configs, or rules before delivering the verdict.

## Model Pairing Guide (No Gemini Required)

Before dispatching, the host selects models in three strict tiers (see [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md) for the full `2026-11-26` non-normative snapshot and host execution patterns):

1. **Tier 1 (Preferred)**: Two live, top-tier flagship models at matched high reasoning effort (typically `high`/`max`, without auto-escalating to `ultra`/`ultrathink` unless requested; cross-vendor preferred, same-vendor sibling flagships next).
2. **Tier 2 (Single-Flagship Fallback)**: If only one flagship is exposed, run two **isolated read-only sessions** of that flagship with complementary, non-overlapping review angles and label line 1 of the verdict `模式：同旗舰双隔离`.
3. **Tier 3 (Hard Block)**: If isolated read-only sub-sessions are unavailable, only lightweight (`mini`/`flash`/`haiku`/`lite`) models remain, or top reasoning cannot be matched, abort and report the gap instead of silently downgrading.

| Setup (`2026-11-26` Snapshot) | Debater / Reviewer A | Debater / Reviewer B |
|---|---|---|
| **Cross-Vendor Top Tier** | `gpt-6.1-sol` / `gpt-6.2-sol` (`max`/`high`) | `claude-opus-5-5` (`max`) |
| **Origin Default (Gemini / Antigravity)** | `gemini-4-neon` (`thought_level: high`) | `gemini-4-carbon` (`thought_level: high`) |
| **OpenAI-Only** | `gpt-6.1-sol` (`max`) | `gpt-6.2-sol` (`high`), or `gpt-6.2-astra` vs `gpt-6-astra` |
| **Claude-Only** | `claude-opus-5-5` (`max`) | `claude-fable-5-1` (`max`), or dual isolated `claude-opus-5-5` (`max`) |
| **Multi-Model / Open** | `qwen4-max` (top effort) | `k3.1-pro` or `grok-4.7` (top effort) |

> [!NOTE]
> Always let your host inspect its **live** model catalog rather than hardcoding stale snapshot IDs. Full parity rules and host templates live in [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md).

## Dual Tracks & Adaptive Modes (Auto-Routed at Step 0)

### Track A — Adversarial Decision Debate

| Mode | Best For | Setup |
|---|---|---|
| **Blind Independent -> Cross-Attack** | Open-ended problems without a preset draft | Both debaters design solutions independently in Round 1, then tear into each other's proposals in Round 2. |
| **Dual-Proposal Confrontation (`A vs B`)** | Two concrete candidate architectures or options | Each debater makes the strongest case (Steelman) for one option and stress-tests the other. |
| **Complementary Trade-Off Lenses** | Open trade-off decisions | Host defines the core trade-off axis (e.g., *full refactor vs minimal patch*) and assigns complementary review angles. |
| **Advocate vs Pre-Mortem Red Team** | Explicit request to hear both strongest support and harshest failure case on one direction | One side builds the strongest execution case; the other assumes catastrophic failure 6–12 months out and works backward to find fatal flaws (Pre-Mortem + Inversion). |

### Track B — Dual-Blind Independent Review & Cross-Audit

| Split | Best For | Setup |
|---|---|---|
| **Full Blind Audit (Default)** | Standard proposals, RFCs, plans, or PRs | Both reviewers audit the entire artifact independently with no artificial opposing stance; overlapping findings carry the highest confidence while model diversity exposes blind spots. |
| **Complementary Primary Lenses + Cross-Boundary Blockers** | Large, multi-dimensional proposals | Each reviewer focuses primarily on one complementary dimension (e.g., *engineering boundaries & reliability* vs *product value & operational cost*), while both can flag blocking issues anywhere. |

## Four-Step Orchestration Flow

1. **Step 0 — Verify Parity, Ground Facts & Auto-Route Track**: Check user preference (`AGENTS.md` / `CLAUDE.md` / `GEMINI.md`) and live model catalog, separate verified facts from assumptions, and automatically select Track A or Track B (stating the chosen track up front).
2. **Step 1 — Round 1 (Parallel Blind Run, ≤ 1,200 chars)**: Track A produces stance, reasoning, and 3 sharpest questions; Track B produces a ship/fix/redesign verdict, numbered tiered findings (`A1/B1...` with location, concrete trigger/consequence, minimal fix), and top 1–2 unverified assumptions (early-stop if both cleanly approve with no blocking/major issues).
3. **Step 2 — Round 2 (Dual-Mode Verbatim Cross-Feed, ≤ 1,000 chars, capped at 2 rounds)**: On stateful hosts permitting review continuation, feed the peer's unredacted Round 1 verbatim text back to original threads; on stateless hosts or fresh-task review orchestrators (e.g., T3 Code, one-shot subagents, or `codex exec --ephemeral`), launch fresh isolated read-only sessions injecting `[Original Task + Artifact/Version Ref + Active Track + Step 0 baseline + own R1 + peer R1]`. Track A answers the 3 questions and extracts Double Crux; Track B triages every numbered peer finding (`confirm`, `downgrade/defer`, or `refute`) and may withdraw own R1 false positives.
4. **Step 3 — Host Verification & Plain-Language Five-Part Brief**: Host fact-checks new assertions, translates all internal debate jargon into everyday language, and outputs the track-specific five-part brief (decision card for Track A; ship verdict, high-confidence must-fix list with host-verified override, strictly host-refuted/self-withdrawn false positives, assumptions to verify first, and remaining disputed calls for Track B).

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

To skip re-specifying your preferred flagship pair on each run **without** editing the installed skill folder (which breaks lock hashes and `git pull`), add two lines to your `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`:

```markdown
- Default `neon-carbon-debate` pair: Debater A = `<flagship-a>` (`<top-effort>`), Debater B = `<flagship-b>` (`<top-effort>`).
- Fall back to dual isolated `<flagship-a>` sessions only if the peer model is unavailable; never downgrade to mini/flash/haiku/lite.
```

Want your current host agent to suggest the two lines from its live catalog first? Copy and paste this read-only prompt:

> Check only your native live model list (do NOT read `.env`, credential stores, or secret files, and do NOT modify any files automatically). Recommend one evenly matched pair of top-tier flagship models (plus single-flagship isolated fallback) for `neon-carbon-debate` following `skills/neon-carbon-debate/references/models-and-hosts.md`, and print only the 2-line config snippet for me to review and paste into `AGENTS.md` / `CLAUDE.md`.

## When to Trigger (and When Not To)

**Use it for (auto-routed)**:
- **Decision Debate (Track A)**: Architecture and refactoring trade-offs, security/performance boundaries, product strategy, pricing/trust trade-offs, metric definitions.
- **Dual-Blind Review (Track B)**: Auditing an RFC, architecture doc, launch plan, or complex PR to catch high-confidence blockers while filtering out noisy AI false positives.

**Do not use it for**:
- Simple factual Q&A, single-file trivial bug fixes, or already decided mechanical execution

Example prompts once installed:

> Use `neon-carbon-debate` to debate whether we should refactor module X into a shared service or keep bounded per-route adapters given our current repository constraints.
> Use `neon-carbon-debate` to run a dual-blind review on this migration plan and catch any blocking flaws before we implement it.

## Verification

```bash
python3 tests/validate_skill.py
```
