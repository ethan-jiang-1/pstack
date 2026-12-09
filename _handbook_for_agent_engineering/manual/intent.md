# 1 意图与入口：prompt、mode、playbook、skill

> **一句话：** 先把"什么算对"说清楚，再选入口。入口选错，流程会替你补上不必要的仪式；意图说不清，后面每一步都在替它猜。

![一条 prompt 的五个位置](../figures/00-five-slots.svg)

## 背后的判断

pstack 把意图放在离执行最近的地方：prompt、plan、kickoff。它不写 spec，因为 spec 会和代码形成两份事实源；它也不让模型按 description 自己选 skill，因为选路需要人的判断。

这个选择买的是：没有第二份要同步的意图工件；开工前能看见顺序；入口和流程可以由人打断。它不买的是：需求发现、需求可追溯，以及"模型自动选对流程"。

## 1.1 prompt 的五项

pstack 不要求先写 spec。它建议把意图放进最多五个位置，每个位置一句话：

| 位置 | 回答什么 | 例子 |
|---|---|---|
| goal | 哪里不对，或你要什么 | 导出从昨天开始丢最后一行 |
| done check | 哪句话能判真假 | 6 万行 fixture 导出后行数与源数据一致 |
| proof | 你打开什么来看 | 前后行数、最后一行内容、命令输出 |
| known | 你已经知道什么 | 昨天部署后开始；失败 job id 4812 |
| constraints | 什么不能动 | 先复现；不改列顺序；合并前让我看 |

三个要点：

1. **五是个上限，不是表格。** 一条清楚的 bug 报告可能只写前三项；上下文已经足够时，`do it`、`continue`、`keep going until done` 也是完整 prompt。
2. **done check 和 proof 最值得写。** 一个告诉你终点，一个让你能自己检查。写不出 done check，说明还没想清要什么。
3. **第一轮先复述。** `poteto-mode` 的第一条非协商规则是：先复述用户的目标和满足它的最小改动，再开始。复述错了，改一句话；修错了，改一堆代码。

源码：[`docs/guide/02-poteto-mode.md`](../../docs/guide/02-poteto-mode.md) 的 "What goes in a prompt"；[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Non-negotiables。

## 1.2 入口：mode 还是单 skill

`poteto-mode` 是前门。它读请求，匹配一个 playbook，把该 playbook 的步骤复制进 todo，再在步骤需要时调用其他 skill。

单 skill 是"只做一个动作"。它没有外层编排，也没有多步顺序。

| 情况 | 入口 | 理由 |
|---|---|---|
| 修一个有复现的 bug | mode → Bug fix | 复现、根因、修、同表面验证，顺序不能省 |
| 做 feature、重构、性能修复 | mode → 对应 playbook | 有设计、委派、验证、提交多个阶段 |
| 把栈推到可合并 | mode → Babysit | 冲突、线程、CI 有固定顺序 |
| 栈已有 verdict，要落地 | mode → Shipping | 连续段、patch-id、落地顺序 |
| 只读地问"X 怎么工作" | `how` | 一个动作，交付一个带引用的答案 |
| 只想让一个 diff 被拆 | `interrogate` | 它本身就是完整流程 |
| 只想先写失败测试 | `tdd` | 目标单一，不需要外层编排 |
| 只想清英文或写 PR 正文 | `unslop` / `technical-writing` | 一次编辑动作 |

拿不准就用 mode。它的成本是 token、缺 skill 时的降级、harness 缺工具时的替代；不是学习成本。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Playbooks；[`docs/guide/02-poteto-mode.md`](../../docs/guide/02-poteto-mode.md)。

## 1.3 playbook 与 todo

匹配到 playbook 后，`poteto-mode` 先把步骤复制进 todo，再写任务特有的 todo。

为什么原样复制，不概括？因为概括会丢步骤。一份 Bug fix 的步骤被概括成"修一下并验证"之后，复现和同表面验证就没了。

todo 是最便宜的状态记录：你在开工前就能看到它打算怎么走。走错了，现在打断最便宜。

当前源码没有"不做的步骤写 `skip: <reason>`"这条规则。唯一要求保留条目的是 `feature` 第 3 步的 throughput checkpoint：某个维度确实不适用时，保留该项并写 `n/a: <reason>`。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Playbooks；[`skills/poteto-mode/playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md) 第 3 步。

## 1.4 说不清的时候

有三种"说不清"，用的工具不同。

**请求很吵，但你知道要什么。** 先让它复述。`in-your-own-words` 只回放它理解的目标和问题，不做别的。

**你知道要什么，但说不准。** 用 `sharpen`。它给你四样东西：顶级从业者会做而你没要求的事、他会从什么原始材料开始、他会用什么方法、除了你和 agent 之外什么能证明结果对。然后它把 prompt 改写成更深的版本，不替你做任务。

**你连自己在做哪个问题都不确定。** 用 `reframe`。它从你的文件和原话出发，给你 8 到 12 个专家术语，按"会改变你建什么"排序；每个术语配一个真实项目、它命中的你描述里的哪句话，以及它让你能向 agent 要什么。它还会借两三个邻接领域的词，说明类比在哪里断掉，最后用新词重写你的描述。

一个粗糙的分界：**复述校准理解，sharpen 改问法，reframe 改问题。**

源码：[`skills/in-your-own-words/SKILL.md`](../../skills/in-your-own-words/SKILL.md)、[`skills/sharpen/SKILL.md`](../../skills/sharpen/SKILL.md)、[`skills/reframe/SKILL.md`](../../skills/reframe/SKILL.md)。

## 1.5 不写 spec，写承诺

pstack 的 README 原话是 "the best spec is code"。一份 spec 是第二份事实源，实现一变它就要跟着变，最后没人知道哪份是真的。

意图被压进三个更靠近执行的位置：

- **prompt 的五项。** 一次请求。
- **multi-phase plan。** 跨多个 PR 时，把这次工作切成可检查的段。
- **kickoff。** 一次委派的输入。

三者都不是 spec：它们不需要在实现之后继续维护，也不会和代码形成两份事实源。

**它买什么。** 没有第二份需要同步的意图工件；代码、测试、verdict 在同一层收口。

**它不买什么。** 需求歧义、需求可追溯、合规工件。如果你的返工主要是"做完了不是用户要的"，pstack 没有一套需求访谈；它只能靠产品岔口的提问和开工后的返工暴露。

源码：[`README.md`](../../README.md#why-are-there-no-planning-skills)、[`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)、[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)。

## 代价与边界

### 它不解决什么

- **mode 不在开头做需求澄清。** 它先匹配 playbook 再开工；选错的代价在长流程里放大。
- **五格不是表单。** 全部填满不保证清楚；填不满也不代表不能开工。
- **没有 spec，就没有可追溯的需求工件。** 需要合规或跨团队审计时，pstack 不提供。
- **只装一部分 skill 时，mode 可能点到不存在的 skill。**

## 源码

- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)
- [`docs/guide/02-poteto-mode.md`](../../docs/guide/02-poteto-mode.md)
- [`skills/sharpen/SKILL.md`](../../skills/sharpen/SKILL.md)、[`skills/reframe/SKILL.md`](../../skills/reframe/SKILL.md)、[`skills/in-your-own-words/SKILL.md`](../../skills/in-your-own-words/SKILL.md)
- [`README.md`](../../README.md#why-are-there-no-planning-skills)
