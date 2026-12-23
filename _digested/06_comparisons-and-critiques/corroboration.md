# 共鸣与分歧

## 一句话

pstack 的六个设计赌注，各自都有来自 pstack 之外的人独立得出同一结论——但每一条也都留了一道缝，外部追问最集中的正是这些缝。

## 先看这张表

![六个设计赌注的拔河杆：外部印证 vs 暴露的裂缝](./figures/landscape-bets.svg)

> **读图判断：** 每条赌注都配一条真实裂缝。重点看第 6 条——拿 pstack 自己的 `explain-the-number` 反审“月合 2,500 PR”，照样立刻现形。

把 pstack 的设计拆成赌注，是因为"这框架好不好"没法验证，"押对了没有"可以。

| # | pstack 的赌注 | 源码位置 | 外部怎么说 | 强度 |
|---|---|---|---|---|
| 1 | 不让模型按 description 选 skill，改成一个人一个 router | `skills/poteto-mode/SKILL.md` | 有人用对照实验跑出来了 | 可复现实验 |
| 2 | 流程要逐字进 todo，禁止概括偷步 | `skills/poteto-mode/playbooks/` | 无关的框架对照项目重推出了同一理由 | 独立重建 |
| 3 | 判断做成可点名的名字，引用时必须说明它改变了什么 | `skills/poteto-mode/SKILL.md#Principles` | 同上，且被列为"让词汇层真实"的必要条件 | 独立重建 |
| 4 | 作者不能给自己发通行证 | `skills/poteto-mode/playbooks/shipping.md` | LLM 自评偏差有学术测量；另一团队在生产里得出同构拓扑 | 论文 + 生产实践 |
| 5 | 能删的句子删掉，能变成检查的变成检查 | `skills/correct/SKILL.md`、`principle-encode-lessons-in-structure` | 上游自己的 commit 历史就是这条的证据 | 源码自身（不算外部） |
| 6 | 数字要能解释限在哪里，否则等于没量 | `skills/principle-explain-the-number/SKILL.md` | 同一个外部作者，对 pstack 自己的数字提了同样的问题 | 二手 + 一手自述（双向） |

下面逐条展开。每条最后都写清**它在哪里不成立**——只讲印证不讲裂缝，就成了推荐材料。

## 赌注 1：让一个人来选路，别让模型猜

**pstack 做的**：60 个 skill 里 59 个写了 `disable-model-invocation: true`，只有装模型用的 `setup-pstack` 留给模型。所有路由发生在一个手动输入的 `poteto-mode` 里。

**外部证实**：有人真的搭了对照实验，把 pstack 的 router 搬到 Claude Code 上，造两个 description 高度重叠的 skill（一个判断 PR 状态、一个盯着 PR），跨三个模型各跑十次：

| 设置 | 结果 |
|---|---|
| 两个 skill 都允许模型自动调用 | 每次都选错 |
| 只把手动 skill 标成不可自动调用，不加 router | 仍然每次都选错 |
| 加一个手动 router，里面写死触发条件 | 每次都选对 |
| 对照组：把两个 description 互换 | 仍然选错 |

最后一行是关键：**description 根本不是决定因素**，所以"把描述写得更清楚"这条路修不好它。

**裂缝**：router 是开工前就付的固定成本。那份实验里 router 是 2,749 词；本仓库这份源码的 `poteto-mode/SKILL.md` 现在更大。而且失效是静默的——忘了输入 `/poteto-mode`，整套机制一点都不会启动，也不会报错。这两点见 [调用模型](../01_system-architecture/invocation-model.md)。

## 赌注 2：顺序必须被写死

**pstack 做的**：匹配到 playbook 后，步骤原样复制进 todo，开工前就能看见路线。当前源码没有"不做的步骤写 `skip: <reason>`"这条规则；`feature` 第 3 步只要求不适用的维度保留并写 `n/a: <reason>`。

**外部证实**：一个专门给"agent skill 框架"编本体论的项目（收录十来个同类框架，只读源码不采访作者）在 pstack 条目里写下的原话是：步骤正文留在 router 之外，用到才载入。它还给出一个更锋利的判断：pstack 的严谨度是**自限**的——按任务大小缩放严谨度，而不是按仪式大小。

它读的是较早版本，所以它看到的"跳过会留下痕迹"已经不在当前源码里；仍成立的是"顺序外化"和"按任务缩放"。

**裂缝**：todo 是自述。步骤可以被概括成"修一下并验证"，复现和验证的门就没了；固定上下文成本也真实存在。忘输入 `/poteto-mode` 时，整套机制静默失效。

## 赌注 3：判断要能被点名，点名要付代价

**pstack 做的**：24 条 `principle-*`，每条一句话规则；应用时读完整 leaf skill，并在回复里说清它改变了哪个决定。

**外部证实**：同一个对照项目把"只引用你这次真的读过的 principle"列为让这层词汇**保持真实**的必要条件——不是风格建议，是不做就会塌的东西。它还注意到 pstack 在这里发明了一种新的工件类型：给"一个没在看的人"读的决策日志。

**裂缝**：24 条规则对新人是一面墙。这也是本仓库要另写 [为什么会有 principle 这个类别](../04_engineering-principles/why-principles.md) 和 [怎么用](../04_engineering-principles/usage.md) 两页的原因。

## 赌注 4：作者不能给自己发通行证

**pstack 做的**：`shipping` 要求一个没写这份代码的 verifier，在真实表面跑用户路径，给出 verdict；`show-me-your-work` 要求另派一个不同厂商的模型的 subagent 复查轨迹；`eval` 的评判者是盲评。

**外部证实**，两条独立的线：

- **学术侧**：有论文专门测量"LLM 评判者偏好自己的输出"这一偏差，并且给了可计算的分数。这直接说明为什么"自己验自己"不能算数。
- **生产侧**：另一个做 coding agent 的团队从完全相反的方向出发（他们先公开反对多 agent），最后收敛到同一结构：**写入必须单线程，其他 agent 只提供智能**。他们发现干净的上下文审查者平均每个 PR 能抓出两个问题，且审查者**最好不共享**作者的上下文。

**裂缝**：跨模型只在两处是硬要求：`arena` 的 cross-judge 不选父会话的 vendor，`show-me-your-work` 交回前要另一个 vendor 复查。`shipping` 只要求 verifier 没写这份代码，不要求换 vendor。所以"默认单模型跑全流程"时，verifier 的独立性仍是流程上的，不是模型上的。外部追问正是这一点。

## 赌注 5：能删的删掉，能变成检查的变成检查

**pstack 做的**：`correct` 的顺序是先改架构让错误写不出来，再依次用类型、lint、测试、文档；`principle-encode-lessons-in-structure` 把这条讲成一条名字。

**外部证实**：不是论文，是上游自己的提交历史。有一个外部作者读了 90 个 commit，指出其中一个提交的标题是"再砍掉 19 条 Opus 5.5 不需要的指令"——被删掉的是"先构建、再运行、检查整条链路"这类**怎么做**的句子，而"谁来判断、判断对哪份代码生效"这类**约束**一个字没动。

这个区别很重要，它把"删烦"和"留结构"分开了：删掉的是可推导的步骤，保留的是不可推导的约束。

**裂缝**：这条推论依赖"模型只会变强"。模型若在某类任务上退化，被删掉的句子没有兜底。

## 赌注 6：说不出限在哪，就等于没量

**pstack 做的**：`benchmark-checklist` 的七问，第一条就是"为什么不是两倍"——先找 limiter 并映射到源码。后来这条被提升成一条独立 principle。

**双向证据**：同一个指向上游的作者，对 pstack 自己的传播数字提了同一类问题。传播里说"一个月合 2,500 个 PR 且不看代码"，但作者本人澄清她**看**合并后落到 trunk 上的代码，只是不在合并前逐个批准；而且其中大部分是维护性改动，不是功能。数字是自报的，没有人审计过。

她自己的说法是：我在一个 token 不用算钱的实验室里工作，所以我不能说这套东西适合所有人照搬。

**这条是本页最有价值的**：它同时证明了 pstack 的规则成立，和 pstack 的叙事需要被同一套规则检验。

## 一条必须写下的立场

外部材料里最容易误读的是**"有共鸣"这件事本身的含义**。

一个框架存在同类，说明市场存在，不说明它是对的。真正有分量的只有三类：能重跑的实验、只读源码就收敛的独立重建、生产里同构的机制描述。其余都是评价。

## 继续阅读

- [同类做法](./alternatives.md)：外面还有哪些框架，差别在哪个轴上。
- [反面的声音](./critiques.md)：批评成立在哪里。
- [为什么会有 playbook 这个类别](../03_workflow-playbooks/why-playbooks.md)：赌注 2 的展开。
- [验证与 verdict](../02_core-mechanisms/evidence-first.md)：赌注 4 的展开。
- [调用模型](../01_system-architecture/invocation-model.md)：赌注 1 的代价。

## 来源

- 源码断言：`skills/poteto-mode/SKILL.md`、`skills/poteto-mode/playbooks/shipping.md`、`skills/arena/SKILL.md`、`skills/show-me-your-work/SKILL.md`、`skills/benchmark-checklist/SKILL.md`、`skills/correct/SKILL.md`。
- 外部链接、它们各自的强度与局限，集中在 [`_change_log/local/0003-external-corroboration.md`](../_change_log/local/0003-external-corroboration.md) 维护。当前页只给判断，不重复引用清单。
