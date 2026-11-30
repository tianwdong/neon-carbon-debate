# 双旗舰决策辩论与双盲审查 Skill（`neon-carbon-debate`）

[English](README.md)

[![Validate Skill](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml/badge.svg)](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml)

这是一个由**当前对话主控**主持的通用、跨模型、跨宿主**双旗舰两轮协同协议 Agent Skill**（`SKILL.md`）。唤起后主控在 Step 0 **自动分流两条赛道**：

- **赛道 A｜方案决策辩论**：面对路线取舍、二选一或策略拍板，让两款同档顶配旗舰隔离立论、原文交叉交锋。
- **赛道 B｜同方案双盲交叉审查**：面对已有一份方案、架构、文档或 PR，不硬造对立立场，让两款同档顶配旗舰先独立盲审找硬伤，再交叉复核打假去噪。

两条赛道共用同一套严格底层引擎，最后由主控亲自核实客观事实，并用**全程说人话的五栏结论与拍板清单**交付结果。

> [!IMPORTANT]
> **起源与通用性说明**：`neon-carbon-debate` 起源于 Antigravity / T3 Code 上的 `gemini-4-neon (high)` vs `gemini-4-carbon (high)` 默认对决；协议内核现已完全去模型与去宿主绑定，可在 Claude Code、Codex CLI、T3 Code、Cursor、OpenCode 等任意支持隔离只读子会话的宿主上搭配任意两款同档旗舰开跑。本项目为独立开源社区 Skill，与任何模型或 IDE 厂商无隶属或背书关系。

## 核心机制设计

- **Step 0 自动赛道分流 ＋ 防剧透与实图门控**：只有明确要求正反交锋／对比互斥路线时才强进赛道 A；单方案找坑或批量资料／答卷深挖默认进赛道 B。超短口令（如「审一下」）唯一可判时首行钉死 `对象＋版本`，多候选先 1 句澄清；严禁把主控倾向或辩解塞进基线。UI／图表／PPT 审查在可抓图且双方可读图时必附同版实图（并入 R2 回放包），否则显式标明 `未做视觉实图核验`。
- **同方案双盲审查（兼资料深挖）＋ 严格客观早停 ＋ 主控实证防漏报**：赛道 B 的 Round 1 输出放行判断与**编号分级问题清单（`A1/B1...`）**（资料深挖变体改报编号发现＋样本定位＋证据）；仅当双方放行判断一致、全部阻断／重要项均为共同命中（修法兼容）或主控已实证的纯客观机械错漏、零单方主观分歧且零未核实前提时才允许早停（并明示未做 R2）。Round 2 按编号逐条复核 **`确认采纳` / `降级延后` / `反驳打掉`**（资料深挖对应 `证实` / `限缩` / `否定`）并允许据证自撤 R1 误报；Step 3 由主控实证覆盖单方误拒，只有核验证伪或提出方自撤才归误报栏。
- **内核严格约束，对外全程说人话 ＋ 空栏一行显式折叠**：内部保留经过验证的推理锚点（`Steelman`、`Pre-Mortem`、`Double Crux` 与状态码），对外全部译成日常大白话；必留栏①与栏②（赛道 A 已将「推荐做法与防踩坑底线」前移至栏②），栏③／④／⑤为空时禁凑字数也禁静默删除，统一折为文末一行显式回执。
- **三级同档选模与硬阻断门禁**：强制两款同梯队顶配旗舰并开对等高推理档（常规 `high`／`max`，除非用户点名不自动拉到 `ultra`／`ultrathink` 等极限超贵档）；仅 1 款旗舰可用时自动切为「同旗舰双隔离（两个互补切入角度，赛道 B 自动切分工 2 防假重合）」并在裁决首行明示 `模式：同旗舰双隔离`；凑不齐隔离会话或仅剩 `mini`／`flash`／`haiku`／`lite` 小模型时**直接硬阻断报错**，绝不静默降级凑数。
- **R2 双态完整回放 ＋ 2 轮封顶 ＋ 主控事实纠偏闸门**：允许复审续发的宿主发回各自原会话；无状态或要求复审新开任务的宿主（如 T3 Code、一次性子智能体、CLI `--ephemeral`）新开隔离会话完整回放 `[原始任务 + 待审原件/版本引用 + 当前赛道 + Step 0 基线 + 本方 R1 + 对手 R1]`；最终交付前由主控亲自核实新引用事实并纠偏误报。

## 模型选配指南（不限于 Gemini）

主控在 Step 0 按三级同档铁律自动选模（完整 `2026-11-26` 非规范参考快照与三类宿主调用范式见 [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md)）：

1. **一级优先（双旗舰顶配）**：宿主实时可用目录中的两款同档顶配旗舰（跨厂异构最佳，同厂兄弟旗舰次之），双方均开对等高推理档（常规 `high`／`max`，不自动拉极限超贵档）。
2. **二级回退（单旗舰双隔离）**：仅暴露 1 款顶配旗舰时，开两个完全隔离的只读会话并分派两个互补切入角度，裁决首行明示 `模式：同旗舰双隔离`。
3. **三级硬阻断**：宿主不支持只读子会话隔离、仅剩 `mini`/`flash`/`haiku`/`lite` 轻量模型、或无法开启对等高推理档时直接报错停止，禁止在同一对话里自己演两派。

| 常见订阅场景（`2026-11-26` 快照） | 辩手／审稿人 A | 辩手／审稿人 B |
|---|---|---|
| **跨厂顶配（推荐）** | `gpt-6.1-sol` / `gpt-6.2-sol`（`max`/`high`） | `claude-opus-5-5`（`max`） |
| **起源默认对（Gemini / Antigravity）** | `gemini-4-neon`（`thought_level: high`） | `gemini-4-carbon`（`thought_level: high`） |
| **仅 OpenAI 订阅** | `gpt-6.1-sol`（`max`） | `gpt-6.2-sol`（`high`），或 `gpt-6.2-astra` vs `gpt-6-astra` |
| **仅 Claude 订阅** | `claude-opus-5-5`（`max`） | `claude-fable-5-1`（`max`），或双隔离 `claude-opus-5-5`（`max`） |
| **多模型／开源生态** | `qwen4-max`（最高推理档） | `k3.1-pro` 或 `grok-4.7`（最高推理档） |

> [!NOTE]
> 上表为 `2026-11-26` 时间点快照，模型换代极快；主控实际派发前必须先核对宿主实时模型列表，严禁跳过实时探测照抄过期型号。细则见 [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md)。

## 双赛道与自适应模式

### 赛道 A｜方案决策辩论（要定方向、二选一或权衡策略）

| 模式 | 适用场景 | 分工机制 |
|---|---|---|
| **双盲独立 → 交叉互搏** | 开放复杂难题、暂无预设草稿 | 双方互不可见各自独立给方案，Round 2 交叉拆解对方漏洞。 |
| **既定双案攻防（A vs B）** | 已有两个清晰候选方案待抉择 | 两方各认领一案，先替己方把最强理由说透（Steelman），再攻击对方方案风险。 |
| **正反权衡双视角** | 开放权衡议题 | 主控提炼核心取舍轴（如「彻底重构 vs 最小改动」），分派互补审视重心。 |
| **辩护 vs 假定失败红队** | 用户明确想围绕同一大方向同时听正反声音 | 一方论证最强成立条件，另一方先假设「未来彻底搞砸」倒推致命死因（Pre-Mortem ＋ 逆向拆解）。 |

### 赛道 B｜同方案双盲交叉审查（已有一份方案／文档／PR，找硬伤排雷）

| 分工 | 适用场景 | 分工机制 |
|---|---|---|
| **同题双盲全审（默认）** | 常规体量方案、设计稿、PR | 两人不设相反立场，各自独立全面抓硬伤；双方共同命中的重合项置信度最高，异构模型自然撞出盲区。 |
| **主攻不同切面＋允许跨界报硬伤** | 体量大或维度清晰的复杂方案 | 分派互补主攻面（如「工程边界与稳定性」vs「业务收益与运维代价」），双方均可跨界上报阻断级硬伤。 |

## 四步主持流程速览

1. **Step 0｜校验同档模型 ＋ 拉齐客观事实基线 ＋ 自动分流亮明赛道**：核对同档门禁与真实约束，自动判定进入赛道 A 或赛道 B 并在派发提示中写明。
2. **Step 1｜Round 1 并行盲答（≤ 1,200 字）**：赛道 A 输出立场、推导与 3 个尖锐问题；赛道 B 输出总体放行判断、编号三级问题清单（`A1/B1...`，必带位置、触发路径与最小修法）与最担心的未核实前提（双方均直接通过且无阻断／重要项可早停）。
3. **Step 2｜Round 2 原文无损交叉转交（≤ 1,000 字，2 轮封顶）**：支持并允许续发的宿主发回原线程；无状态或要求复审新开任务的宿主新开隔离只读会话完整回放 `[原始任务 + 待审原件/版本引用 + 当前赛道 + Step 0 基线 + 本方 R1 + 对手 R1]`。赛道 A 正面回应 3 问并提炼关键前提；赛道 B 按编号逐条复核对方审稿单（`确认采纳`／`降级延后`／`反驳打掉`，并可据证自撤 R1 误报）完成去噪。
4. **Step 3｜主控核实事实 ＋ 全程说人话的五栏交付**：主控先亲自验证新引用的事实并纠偏误报，再把内部术语全部译成日常白话——赛道 A 交付五栏决策结论与 30 秒拍板单；赛道 B 交付放行结论、高置信必改清单（含主控实证覆盖单方误拒的真问题）、仅含核验证伪或提出方自撤的误报清单、待核实前提与仅剩争议项。

## 安装方式

### 方式一：使用 `skills` CLI 一键安装（零配置直跑）

```bash
npx skills add tianwdong/neon-carbon-debate
```

安装后即可直接使用，无需修改已安装目录内的任何文件（可完整保留 `~/.agents/.skill-lock.json` 校验哈希，后续更新无冲突）。

### 方式二：手动安装并挂接到全局 Skill 目录

```bash
git clone https://github.com/tianwdong/neon-carbon-debate.git ~/.local/share/neon-carbon-debate
mkdir -p ~/.agents/skills ~/.gemini/config/skills
ln -s ~/.local/share/neon-carbon-debate/skills/neon-carbon-debate ~/.agents/skills/neon-carbon-debate
ln -s ~/.agents/skills/neon-carbon-debate ~/.gemini/config/skills/neon-carbon-debate
```

也可将 `skills/neon-carbon-debate` 软链或复制到具体项目仓库的 `.agents/skills/` 中随项目共享。

## 固定默认模型组合（可选，零改写安装）

不要直接编辑已安装的 `SKILL.md`（会破坏 CLI 锁哈希或阻塞 `git pull`）。如需把固定组合写入个人或项目长期记忆，在宿主自动加载的 `AGENTS.md`、`CLAUDE.md` 或 `GEMINI.md` 中追加这两行即可（零额外读取成本）：

```markdown
- Default `neon-carbon-debate` pair: Debater A = `<flagship-a>` (`<top-effort>`), Debater B = `<flagship-b>` (`<top-effort>`).
- Fall back to dual isolated `<flagship-a>` sessions only if the peer model is unavailable; never downgrade to mini/flash/haiku/lite.
```

如果想让当前宿主先帮你从实时列表里挑一对并生成这两行供你确认，可直接复制下面这段只读引导词：

> 请只调用你原生的实时可用模型列表（**严禁**读取 `.env`、密钥目录或凭据文件，也不要自动改动任何文件），按 `skills/neon-carbon-debate/references/models-and-hosts.md` 的同档标准为 `neon-carbon-debate` 推荐一组势均力敌的顶配旗舰组合及单旗舰回退，并只输出供我确认粘贴到 `AGENTS.md`／`CLAUDE.md` 的两行配置。

## 适用场景与禁用边界

- **推荐触发（自动分流）**：
  - **决策辩论**：架构与重构选型、安全／性能权衡、产品与商业策略、数据口径制定、复杂资源优先级分配。
  - **双盲审查**：审阅设计文档、技术方案、上线计划、复杂 PR 或架构改动，抓高置信硬伤并过滤 AI 误报。
- **禁用场景**：简单事实问答、无争议的局部几十行小改。

安装后直接描述任务即可自动分流，例如：

> 用 `neon-carbon-debate` 辩论一下当前模块究竟该做彻底架构解耦，还是只做最小兼容层。
> 用 `neon-carbon-debate` 帮我双盲审一下这份重构方案，看看有没有遗漏的硬伤。

## 本地校验

```bash
python3 tests/validate_skill.py
```
