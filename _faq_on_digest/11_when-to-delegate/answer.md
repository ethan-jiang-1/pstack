# 派出去容易，收回来难

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [Subagent 与 brief](../../_digest/patterns/subagent-topology.md)

## 直接回答

值得派的只有四种情况：**可以真的并行**、**上下文会被撑爆**、**需要不同模型的独立判断**、**可以切成片的粗活**。其余情况自己做完更快，因为派发的真实成本不是 spawn，是**你要读回它的成果并为它负责**。

而"跑偏"几乎总在派之前就注定了：brief 里缺了字段，回来必然偏。

## 什么时候值得派

| 情况 | 为什么值得 | 例子 |
|---|---|---|
| **真并行** | 几份互不依赖的工作同时推进 | 一次评审拆给三个 reviewer |
| **上下文会被撑爆** | 大输出、长文件、重复读取挤占主线程 | 读一份巨大的 trace、扫一遍大目录 |
| **要独立判断** | 同一个问题换模型看，才有第二个信号 | 跨家族复查 decision trail、盲评 |
| **粗活并行** | 机械改动、重复迁移，便宜模型按片处理 | 同一模式改 40 个 call site |

![什么时候值得派 subagent，以及 brief 怎么收口](../../_digest/figures/delegate-decision.svg)

反过来，**这些不值得派**：

- 一件事只有一个下一步，派出去只是多一次交接。
- 需要你边做边判断的探索（派出去就失去了即时反馈）。
- 你还没想清楚要什么（brief 写不出来，说明你自己还没定）。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)、[`principle-guard-the-context-window`](../../skills/principle-guard-the-context-window/SKILL.md)。

## 派之前：brief 的九个字段

`orchestrate` 的 brief 模板是 pstack 里最完整的一份，九个字段缺一个都会在回来时暴露：

```text
GOAL        一句话说清结果，陌生人没有聊天记录也能执行
SCOPE       可以写哪些路径、不能写哪些、独占的 worktree 或分支
CONTEXT     文件和 PR 的指针；依赖上游时把上游报告原文贴进来
ACCEPTANCE  可检查的验收条件，一行一条
VERIFY      确切的命令，或 control skill 的路径，以及已知的坑
TIMEBOX     运行时间上限；到点返回部分结论并停下，不要继续跑
FORBIDDEN   不许 retarget、不许合并、不许 rebase、不许 force-push、
            不许改 scope 外的代码，外加这个 unit 特有的禁令
REPORT      状态、分支、head SHA、PR、verdict、实际跑了什么、偏差、建议的后续
STANDING    长期偏好，原文照贴
```

三个最常被省掉、也最致命：

- **`ACCEPTANCE` 与 `VERIFY` 分开**：前者是"什么算对"，后者是"用什么命令证明"。只有 `VERIFY` 没有 `ACCEPTANCE`，会得到一个能跑但不对的结果。
- **`TIMEBOX`**：没有它，一个跑不完的 unit 会一直跑到上下文耗尽。
- **`FORBIDDEN`**：默认的破坏是 retarget、rebase、force-push，这些必须显式禁掉。

源码里还有一条硬规则：**填不满的字段意味着这个 unit 还没 scope 清楚**；缺字段是拒绝 spawn 的条件，不是"先派出去看看"。源码：[`playbooks/orchestrate.md#the-brief`](../../skills/poteto-mode/playbooks/orchestrate.md)。

## 派的时候：默认值

- **用 `poteto-agent`。** playbook 步骤里派的 subagent 一律用它。但 `how`、`why`、`interrogate`、`reflect`、`swarm` 这些路由型 skill 自己指定 `subagent_type`，**不要覆盖**。
- **后台跑。** 默认 `run_in_background: true`。
- **给文件指针，不要内联内容。** 把文件路径给它，而不是把整个文件贴进 prompt。
- **默认 fresh，不是 resume。** 新工作给全新 subagent，带上合并后的 scope：原始 brief、之后每条指令、上一个 agent 的报告和分支。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)。

## 什么时候才 resume

只有一种情况：新工作**严格依赖只存在于那个 agent 里的状态**——它的本地 checkout、未提交改动、或者它还在跑的进程（dev server、模拟器、babysit watcher）。

除此之外一律 fresh。源码给了一条很硬的警告：**interrupt 过的 resume 会静默丢掉指令**，所以宁可重新起一个带完整 scope 的，也不要相信它说的"done"。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)。

## 收回来：你是它工作的负责人

这一条最容易被忽略：**你拥有每个 subagent 的工作成果。要自己读 diff、自己写总结，不要把它的说法转述给人。**

- 读 diff，不是读它的 summary。
- 自己写总结，不要 pass-through。
- 一致的意见是高信号；不一致要读双方理由。

这也是"跑偏"的真正定义：不是它做错了，而是**你没有为它负责**。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)。

## 跑偏了怎么修

按症状找原因，不要重派一次了事：

| 症状 | 真正的原因 | 修法 |
|---|---|---|
| 改了 scope 外的文件 | brief 缺 `SCOPE` | 补 SCOPE 再派，不要口头叮嘱 |
| 回来没法验证 | brief 缺 `VERIFY` | 写出一条可执行命令再派 |
| 报告看不出做了什么 | brief 缺 `REPORT` | 规定回来要说清的字段 |
| 反复丢指令 | 用了 interrupt 过的 resume | 改 fresh，带合并 scope |
| 方向对但质量差 | 模型/档位不匹配 | 按 role line 调模型或 effort |

共同点：**这五种都不是 agent 的问题，是 brief 的问题。**

## 代价

- **读回成本常被低估。** 派一份一小时的工作，收回来可能要二十分钟读 diff 和写总结。
- **并行会掩盖依赖。** 看起来互不依赖的两份工作，可能改了同一个文件。
- **fresh 会重复背景。** 每次都要重新交代 scope，prompt 变长。
- **跨家族复查更慢。** 要等另一个模型，而且它可能给出你不认同的意见。

## 继续阅读

- [Subagent 与 brief](../../_digest/patterns/subagent-topology.md)：为什么 brief 要固定字段、fresh 与 resume 的取舍
- [04：模型与预算](../04_model-panel-and-budget/answer.md)：role line 怎么决定每个 subagent 的模型
- [当前行为的源码](../../skills/poteto-mode/SKILL.md#subagents)
