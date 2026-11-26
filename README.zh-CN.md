# Neon vs Carbon 通用对抗辩论 Skill（`neon-carbon-debate`）

[English](README.md)

[![Validate Skill](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml/badge.svg)](https://github.com/tianwdong/neon-carbon-debate/actions/workflows/validate.yml)

这是一个由**当前对话主控**主持的通用**双模型两轮对抗辩论 Agent Skill**（`SKILL.md`）。当遇到需要严肃博弈取舍的决策时，主控不再单模型自问自答，而是调度 `gemini-4-neon`（`thought_level: high`）与 `gemini-4-carbon`（`thought_level: high`）进行两轮只读对抗互辩，原话无损交叉质询，最后由主控核实客观事实并输出结构化终局裁决。

> [!IMPORTANT]
> 本项目为独立开源社区 Skill，与任何模型或 IDE 工具厂商无隶属或背书关系。默认调用示例基于 T3 Code / Antigravity 的子智能体工具接口；在其他宿主环境中可按需替换对应模型与调度指令。

## 核心机制设计

- **结构化反谄媚（Anti-Sycophancy）**：Round 1 完全隔离盲发破除锚定；严禁礼貌妥协与「综合都对」的稀泥共识；每轮显式声明立场状态（`CONVERGED` / `SHIFTED` / `MAINTAINING_DISSENT`），无新证据或反例禁止无故改口。
- **先 Steelman 再拆台**：反驳对手前必须先用 1–2 句准确还原其最强成立前提，杜绝稻草人攻击。
- **原子化反驳 ＋ 事前验尸（Pre-Mortem）**：反驳强制采用 `主张 → 缺陷类型 → 反证／替代路径` 结构（限定 5 类缺陷），并结合半年至一年后的失败事前验尸与逆向检验。
- **枢纽分析（Double Crux）与防拖沓封顶**：Round 2 强制提炼决定胜负的 **1–2 个未证承重假设**与可证伪推翻条件；默认 2 轮封顶，已收敛即早停、复读即截断。
- **主控事实纠偏闸门**：终局裁决前，主控必须亲自核实辩论中新冒出的代码路径、配置、线上表现或规则断言，误报直接纠偏。

## 按议题自适应的 4 种博弈模式

| 模式 | 适用场景 | 分工机制 |
|---|---|---|
| **双盲独立 → 交叉互搏** | 开放复杂难题、暂无预设草稿 | 双方互不可见各自独立给方案，Round 2 交叉拆解对方漏洞。 |
| **既定双案攻防（A vs B）** | 已有两个清晰候选方案待抉择 | 两方各认领一案做最强 Steelman 辩护并攻击对方方案风险。 |
| **动态张力双轴** | 开放权衡议题 | 主控提炼核心矛盾轴（如「彻底重构 vs 最小改动」「严格口径 vs 覆盖广度」），分派互补审视重心。 |
| **辩护 vs 事前验尸红队** | 已有拟定方案待拍板 | 一方论证最强可行性与成立条件，另一方假定未来彻底失败做 Pre-Mortem ＋ 逆向拆解。 |

## 四步主持流程速览

1. **Step 0｜拉齐客观事实基线 ＋ 选定模式**：主控先只读核查真实约束，严格区分「已核实事实」与「待证假设」，选定上述 4 种博弈模式之一。
2. **Step 1｜Round 1 并行盲发立论 ＋ 互抛 3 问**：同回合并行异步启动 `gemini-4-neon (high)` 与 `gemini-4-carbon (high)`，各自给出立场状态、推演逻辑与直击承重假设的 3 个致命质询（≤ 1,200 字）。
3. **Step 2｜Round 2 原文无损交叉转交 ＋ 正面交锋**：通过 `t3_thread_send` 将对方未经主控洗稿的 R1 完整原文发回各自原线程，逐条正面回应 3 问、明示吸收与底线、提炼 Double Crux 与收敛边界（≤ 1,000 字，2 轮封顶）。
4. **Step 3｜主控事实核验 ＋ 五栏终局裁决**：主控核实新增断言并纠偏误报后，按五栏交付：① 裁决结论与双方原线程链接；② 互辩撞出的关键修正与淘汰项；③ 幸存的收敛方案与护栏；④ 关键承重假设（Double Crux）与最小验证法；⑤ 仍未弥合的真正分歧与各选项代价（交用户拍板）。

## 安装方式

### 方式一：使用 `skills` CLI 一键安装

```bash
npx skills add tianwdong/neon-carbon-debate
```

### 方式二：手动安装并挂接到全局 Skill 目录

```bash
git clone https://github.com/tianwdong/neon-carbon-debate.git ~/.local/share/neon-carbon-debate
mkdir -p ~/.agents/skills ~/.gemini/config/skills
ln -s ~/.local/share/neon-carbon-debate/skills/neon-carbon-debate ~/.agents/skills/neon-carbon-debate
ln -s ~/.agents/skills/neon-carbon-debate ~/.gemini/config/skills/neon-carbon-debate
```

也可直接将 `skills/neon-carbon-debate` 复制或软链到具体项目根目录下的 `.agents/skills/` 中随仓库共享。

## 适用场景与禁用边界

- **推荐触发**：架构与重构选型、代码／安全／性能权衡、产品与商业策略、交互设计决策、评测与数据口径制定、对外谈判／叙事策略、复杂资源优先级分配。
- **禁用场景**：简单事实问答、无争议的局部几十行小改。

安装后直接在对话中描述问题并触发即可，例如：

> 用 `neon-carbon-debate` 辩论一下当前模块究竟该做彻底架构解耦，还是只做最小兼容层。

## 本地校验

```bash
python3 tests/validate_skill.py
```
