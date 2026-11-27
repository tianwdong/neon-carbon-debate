# 双旗舰通用对抗辩论 Skill（`neon-carbon-debate`）

[English](README.md)

[![Validate Skill](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml/badge.svg)](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml)

这是一个由**当前对话主控**主持的通用、跨模型、跨宿主**双旗舰两轮对抗辩论 Agent Skill**（`SKILL.md`）。面对需要严肃权衡的决策时，主控调度任意两款**势均力敌的顶配旗舰模型**在隔离的只读会话中先独立作答、再原文交叉交锋，最后亲自核实事实，并用**全程说人话的五栏结论与拍板清单**交付结果。

> [!IMPORTANT]
> **起源与通用性说明**：`neon-carbon-debate` 起源于 Antigravity / T3 Code 上的 `gemini-4-neon (high)` vs `gemini-4-carbon (high)` 默认对决；协议内核现已完全去模型与去宿主绑定，可在 Claude Code、Codex CLI、T3 Code、Cursor、OpenCode 等任意支持隔离只读子会话的宿主上搭配任意两款同档旗舰开跑。本项目为独立开源社区 Skill，与任何模型或 IDE 厂商无隶属或背书关系。

## 核心机制设计

- **内核严格约束，对外全程说人话**：内部给辩手保留了经过验证的对抗提示锚点（如 `Steelman`、`Pre-Mortem`、`Double Crux` 与状态码），保证推理深度不打折；但要求主持人在向用户汇报和给出「需要你拍板的事」时**必须全部翻译成日常大白话，严禁甩辩论黑话**。
- **结构化防止和稀泥（Anti-Sycophancy）**：Round 1 双方完全隔离独立作答，避免被先入为主带偏；严禁礼貌妥协与「双方都有道理」的稀泥共识；辩手内部显式声明立场状态（`CONVERGED` / `SHIFTED` / `MAINTAINING_DISSENT`），没有新证据或反例不许无故改口。
- **三级同档选模与硬阻断门禁**：强制两款同梯队顶配旗舰并开最高推理档；仅 1 款旗舰可用时自动切为「同旗舰双隔离（两个互补切入角度）」并在裁决首行明示 `模式：同旗舰双隔离`；凑不齐隔离会话或仅剩 `mini`／`flash`／`haiku`／`lite` 小模型时**直接硬阻断报错**，绝不静默降级凑数。
- **先帮对方说透再反驳 ＋ 假定失败倒推死因**：反驳前先用 1–2 句准确还原对方最强理由（Steelman）不许歪曲原意，再按 `针对哪条主张 → 错在哪类问题 → 证据或替代做法` 逐条拆解，必要时假定「方案半年至一年后彻底搞砸」倒推致命死因（Pre-Mortem）。
- **R2 双态兼容 ＋ 找关键前提封顶 2 轮**：有状态宿主发回各自原会话，无状态宿主新开隔离会话完整注入 `[Step 0 基线 + 本方 R1 + 对手 R1]`；提炼 **1–2 个一旦不成立就要换方案的关键前提（Double Crux）**，默认 2 轮封顶。
- **主控事实纠偏闸门**：最终汇报前，主控必须亲自只读核实辩论中新引用的代码路径、配置、线上指标或外部规则，误报直接纠偏。

## 模型选配指南（不限于 Gemini）

主控在 Step 0 按三级同档铁律自动选模（完整 `2026-11-26` 非规范参考快照与三类宿主调用范式见 [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md)）：

1. **一级优先（双旗舰顶配）**：宿主实时可用目录中的两款同档顶配旗舰（跨厂异构最佳，同厂兄弟旗舰次之），双方均开最高推理档。
2. **二级回退（单旗舰双隔离）**：仅暴露 1 款顶配旗舰时，开两个完全隔离的只读会话并分派两个互补切入角度，裁决首行明示 `模式：同旗舰双隔离`。
3. **三级硬阻断**：宿主不支持只读子会话隔离、仅剩 `mini`/`flash`/`haiku`/`lite` 轻量模型、或无法开启对等高推理档时直接报错停止，禁止在同一对话里自己演两派。

| 常见订阅场景（`2026-11-26` 快照） | 辩手 A | 辩手 B |
|---|---|---|
| **跨厂顶配（推荐）** | `gpt-6.1-sol` / `gpt-6.2-sol`（`max`/`high`） | `claude-opus-5-5`（`max`） |
| **起源默认对（Gemini / Antigravity）** | `gemini-4-neon`（`thought_level: high`） | `gemini-4-carbon`（`thought_level: high`） |
| **仅 OpenAI 订阅** | `gpt-6.1-sol`（`max`） | `gpt-6.2-sol`（`high`），或 `gpt-6.2-astra` vs `gpt-6-astra` |
| **仅 Claude 订阅** | `claude-opus-5-5`（`max`） | `claude-fable-5-1`（`max`），或双隔离 `claude-opus-5-5`（`max`） |
| **多模型／开源生态** | `qwen4-max`（最高推理档） | `k3.1-pro` 或 `grok-4.7`（最高推理档） |

> [!NOTE]
> 上表为 `2026-11-26` 时间点快照，模型换代极快；主控实际派发前必须先核对宿主实时模型列表，严禁跳过实时探测照抄过期型号。细则见 [skills/neon-carbon-debate/references/models-and-hosts.md](skills/neon-carbon-debate/references/models-and-hosts.md)。

## 按议题自适应的 4 种博弈模式

| 模式 | 适用场景 | 分工机制 |
|---|---|---|
| **双盲独立 → 交叉互搏** | 开放复杂难题、暂无预设草稿 | 双方互不可见各自独立给方案，Round 2 交叉拆解对方漏洞。 |
| **既定双案攻防（A vs B）** | 已有两个清晰候选方案待抉择 | 两方各认领一案，先替己方把最强理由说透（Steelman），再攻击对方方案风险。 |
| **正反权衡双视角** | 开放权衡议题 | 主控提炼核心取舍轴（如「彻底重构 vs 最小改动」「严格口径 vs 覆盖广度」），分派互补审视重心。 |
| **辩护 vs 假定失败红队** | 已有拟定方案待拍板 | 一方论证最强成立条件，另一方先假设「未来彻底搞砸」倒推致命死因（Pre-Mortem ＋ 逆向拆解）。 |

## 四步主持流程速览

1. **Step 0｜校验同档辩手 ＋ 拉齐客观事实基线 ＋ 定模式**：主控先查用户规则偏好与宿主实时模型目录（满足三级同档门禁），再只读核查真实约束区分「已核实事实」与「待验证假设」，选定上述 4 种模式之一。
2. **Step 1｜Round 1 并行盲答立论 ＋ 互抛 3 个最尖锐问题**：同回合并行启动两路隔离只读子会话（`辩手 A` 与 `辩手 B`），各自输出立场状态、推导与直击关键前提的 3 个尖锐问题（≤ 1,200 字）。
3. **Step 2｜Round 2 原文无损交叉转交 ＋ 正面交锋**：读全双方 R1 后并行启动 R2（≤ 1,000 字）——有状态宿主发回各自原线程；无状态宿主（如一次性子智能体或 `codex exec --ephemeral`）新开隔离只读会话并完整注入 `[Step 0 基线 + 本方 R1 + 对手 R1 原文]`。逐条正面回应 3 问、提炼决定胜负的关键前提与止损线，默认 2 轮封顶。
4. **Step 3｜主控核实事实 ＋ 全程说人话的五栏交付**：主控核实新增断言并纠偏误报后，把内部机制术语全部译成日常白话，按五栏交付：① **一句话结论**（推荐做法＋参与模型与会话引用）；② **辩论后推翻了什么**；③ **推荐做法与防踩坑底线**；④ **动手前最该先确认的 1–2 件事与最小验证办法**；⑤ **需要你拍板的事**（30 秒能看懂的决策单：要定什么、选 A vs 选 B 的得失账本、以及默认建议）。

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

## 固定默认辩手组合（可选，零改写安装）

不要直接编辑已安装的 `SKILL.md`（会破坏 CLI 锁哈希或阻塞 `git pull`）。如需把固定组合写入个人或项目长期记忆，在宿主自动加载的 `AGENTS.md`、`CLAUDE.md` 或 `GEMINI.md` 中追加这两行即可（零额外读取成本）：

```markdown
- Default `neon-carbon-debate` pair: Debater A = `<flagship-a>` (`<top-effort>`), Debater B = `<flagship-b>` (`<top-effort>`).
- Fall back to dual isolated `<flagship-a>` sessions only if the peer model is unavailable; never downgrade to mini/flash/haiku/lite.
```

如果想让当前宿主先帮你从实时列表里挑一对并生成这两行供你确认，可直接复制下面这段只读引导词：

> 请只调用你原生的实时可用模型列表（**严禁**读取 `.env`、密钥目录或凭据文件，也不要自动改动任何文件），按 `skills/neon-carbon-debate/references/models-and-hosts.md` 的同档标准为 `neon-carbon-debate` 推荐一组势均力敌的顶配旗舰组合及单旗舰回退，并只输出供我确认粘贴到 `AGENTS.md`／`CLAUDE.md` 的两行配置。

## 适用场景与禁用边界

- **推荐触发**：架构与重构选型、代码／安全／性能权衡、产品与商业策略、交互设计决策、评测与数据口径制定、对外谈判／叙事策略、复杂资源优先级分配。
- **禁用场景**：简单事实问答、无争议的局部几十行小改。

安装后直接在对话中描述问题并触发即可，例如：

> 用 `neon-carbon-debate` 辩论一下当前模块究竟该做彻底架构解耦，还是只做最小兼容层。

## 本地校验

```bash
python3 tests/validate_skill.py
```
