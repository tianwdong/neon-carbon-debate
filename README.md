# Neon vs Carbon Debate Skill (`neon-carbon-debate`)

[简体中文](README.zh-CN.md)

[![Validate Skill](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml/badge.svg)](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml)

A general-purpose, host-orchestrated **two-model adversarial debate Agent Skill** (`SKILL.md`). Instead of letting a single LLM agree with an existing draft or settle on lukewarm middle-ground consensus, the active orchestrator runs two isolated rounds of read-only debate between `gemini-4-neon` (`thought_level: high`) and `gemini-4-carbon` (`thought_level: high`), cross-feeds unredacted responses, fact-checks new claims directly, and delivers a five-part decision brief.

> [!IMPORTANT]
> This is an independent community skill. It is not affiliated with, sponsored by, or endorsed by Google, T3 Code, or any AI provider. Model IDs and subagent delegation APIs assume a compatible T3 Code / Antigravity runtime; adapt model identifiers if running on another host.

## Why Use This Protocol

- **Anti-Sycophancy by Structure**: Round 1 runs in total isolation (`delegate_task`, `mode: "async"`); agents must explicitly tag `CONVERGED`, `SHIFTED`, or `MAINTAINING_DISSENT` and cannot abandon a stance without citing new evidence or a counter-example.
- **Steelman Before Attack**: Neither side may attack a strawman; each rebuttal first restates the opponent's strongest valid premise in 1–2 sentences.
- **Atomic Rebuttals + Pre-Mortem**: Attacks use `Claim -> Flaw Type -> Counter` across five constrained flaw classes, plus 6–12 month **Pre-Mortem** failure analysis and **Inversion** checks.
- **Double Crux & Hard Stop**: Round 2 compresses debate to **1–2 load-bearing unverified assumptions (Double Crux)** with falsifiable overturn thresholds and caps rounds at 2 by default.
- **Mandatory Fact-Check Gate**: Before writing the final verdict, the host orchestrator independently verifies newly asserted code paths, configs, live behavior, or external rules and overrides false positives.

## Adaptive Debate Modes (Chosen at Step 0)

| Mode | Best For | Setup |
|---|---|---|
| **Blind Independent -> Cross-Attack** | Open-ended problems without a preset draft | Both models design solutions independently in Round 1, then tear into each other's proposals in Round 2. |
| **Dual-Proposal Confrontation (`A vs B`)** | Two concrete candidate architectures or options | Each model Steelmans one option and stress-tests the other. |
| **Dynamic Tension Axes** | Open trade-off decisions | Host defines the core tension axis (e.g., *full refactor vs minimal patch*, *strictness vs coverage*) and assigns complementary review lenses. |
| **Advocate vs Pre-Mortem Red Team** | An already drafted plan awaiting sign-off | One side builds the strongest execution case; the other assumes catastrophic failure 6–12 months out and runs Pre-Mortem + Inversion. |

## Four-Step Orchestration Flow

1. **Step 0 — Ground Facts & Select Mode**: Host verifies real codebase/config/data/rule constraints read-only, separates verified facts from assumptions, and selects 1 of the 4 debate modes.
2. **Step 1 — Round 1 (Parallel Blind Opening)**: Parallel read-only `delegate_task` (`gemini-4-neon` high vs `gemini-4-carbon` high); each states stance status, core reasoning, and **3 lethal questions** aimed at the other's load-bearing assumptions (≤ 1,200 chars).
3. **Step 2 — Round 2 (Verbatim Cross-Feed & Convergence)**: Host sends each agent's **unredacted** Round 1 response back via `t3_thread_send` into their original threads; each directly answers the 3 questions, states concessions vs non-negotiable boundaries, extracts **Double Crux**, and converges on actionable guardrails (≤ 1,000 chars, capped at 2 rounds).
4. **Step 3 — Host Verification & Five-Part Verdict**: Host fact-checks new assertions, then outputs: (1) one-line verdict + original thread links; (2) key corrections & eliminated options; (3) surviving plan & guardrails; (4) Double Crux & minimal validation tests; (5) genuine unresolved forks left to the user.

## Installation

### Option 1: Install via `skills` CLI

```bash
npx skills add tianwdong/neon-carbon-debate
```

### Option 2: Manual Install for Antigravity / T3 Code / Agents

```bash
git clone https://github.com/tianwdong/neon-carbon-debate.git ~/.local/share/neon-carbon-debate
mkdir -p ~/.agents/skills ~/.gemini/config/skills
ln -s ~/.local/share/neon-carbon-debate/skills/neon-carbon-debate ~/.agents/skills/neon-carbon-debate
ln -s ~/.agents/skills/neon-carbon-debate ~/.gemini/config/skills/neon-carbon-debate
```

If your host reads skills from `.agents/skills/` inside a project repository, copy or symlink `skills/neon-carbon-debate` there instead.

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
