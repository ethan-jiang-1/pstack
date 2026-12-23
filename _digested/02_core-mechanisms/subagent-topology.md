# Subagent 与 kickoff

`poteto-mode` 的 Subagents 一节定基本约束，`worker.md` 与 kickoff 定输入，两者合起来才是一次委派。父 agent 保留 playbook、todo 和最终判断；subagent 是输入输出封闭的执行单元。

![什么时候值得派 subagent](./figures/delegate-decision.svg)

> **读图判断：** 左侧四类才值得派，右侧三类纯亏本；底栏那句 `DEFAULT: FRESH` 才是精髓——子代理是无状态节点，不是长对话助手。

## 为什么 brief 是唯一的接口

subagent 看不到 sibling，看不到你的 chat，也看不到你的意图。对它来说，**brief 之外的世界不存在**。

这句话把 kickoff 的性质变了。它不是一个招呼，而是唯一的输入通道。少写一句不等于"这次疏忽了"，等于**执行者必须自己发明那一部分**，而且发明得越自信，回来时越难发现问题。

这也解释了为什么源码要求 kickoff 第一行先让子 agent 读 `worker.md`：那份文件承载所有任务共同的前提（不加门、不提问、PR 的形状），kickoff 只需要写**这个任务**的目标与验收。写不出一句话的目标，说明这个 unit 还没 scoped，先别派。

同一条推理给出"默认 fresh"的理由。resume 一条旧链路，等于假设那个 agent 仍然记得未被重申的部分；而它只记得被写进它上下文的东西。interrupt 过的 resume 会静默丢指令，正是因为那些指令没有再进过一次 brief。

## `poteto-mode` 的 Subagents

- playbook 步骤里派的 subagent 用 `subagent_type: "poteto-agent"`。`interrogate`、`swarm`、`how`（`generalPurpose`）与 `no-comments`（`comment-sicko`）自带 `subagent_type`，按 skill 写的来，不覆盖成 `poteto-agent`（0.15.51 的 `why` 与 `reflect` 已改为单遍无子代理）。
- 每次 `Task` 调用的默认：`run_in_background: true`、`readonly: false`（`readonly` 会剥掉 MCP）、给文件指针而不是内联上下文、每个角色显式指定模型。
- 角色行缺失时用 skill 默认值；`inherit-parent` 或 `auto` 时必须省略 `model` **并改派 `generalPurpose`**（因为 `poteto-agent` 固定写了 `claude-opus-5-5-xhigh-fast`）。难度决定档位：最难的工作升一档（上限 `xhigh`），例行的机械改动降档；验证固定在 `swarm workers` 的模型上。
- 默认 fresh subagent：新任务带 consolidated scope，即原始 brief、之后每一条指令、上一个 agent 的报告和分支。只有新工作确实依赖它持有的状态（本地 checkout、未提交改动、还在跑的进程）时才 resume。interrupt 过的 resume 会静默丢指令。
- 父 agent 拥有 subagent 的工作：自己看 diff，自己写总结，不原样转述。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)。

## 一次 kickoff 的形状

源码没有一份九字段模板；它把契约拆成两半：`worker.md` 放所有任务共享的规则，kickoff 放这一次任务的目标与验收。

- **第一行固定**：`Read <path>/worker.md before anything else.`，`<path>` 是这个 skill 目录的绝对路径。用 `poteto-agent` 时，kickoff 里再附上 `poteto-mode/SKILL.md` 的绝对路径。
- **然后写目标**：一句话，一个没有 chat 访问权限的陌生人也能执行。
- **再写任务与验收**：可写的路径、独占的 worktree 或 branch、验证用的准确命令、报告要什么形状。依赖的上游报告要全文贴进来，因为 worker 看不到 sibling。
- **`worker.md` 里的固定规则**：kickoff 的 bar 就是全部 bar，不许加门；不许向人提问，能撤销的选择自己选并说明；只有 deploy、删数据、force-push 共享分支、给外部人发消息才停；PR 一律 ready、标题 `type(scope): subject`、正文 40 行内按 Why / What changed / Scope / Tradeoffs / Blast Radius / Verification 顺序。
- **按 unit 大小伸缩**：一条命令的 unit 可以压成一段，但仍要含目标、边界和验证命令。
- **永远不要 resume-chain 一条 kickoff**：用 fresh subagent 加 consolidated scope。

源码：[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)、[`skills/poteto-mode/SKILL.md#non-negotiables`](../../skills/poteto-mode/SKILL.md#non-negotiables)。

## 三个 fan-out skill 只在合并规则上不同

`swarm`、`arena`、`interrogate` 都会一次派多个 subagent，brief 写法也像，所以最容易混。它们的差别不在"派多少个"，而在**回来之后拿它们做什么**——也就是合并规则：

| | `swarm` | `arena` | `interrogate` |
|---|---|---|---|
| 派什么 | 一个 brief 派多个 worker，各管互斥分片或各跑一个 race arm | 同一 brief 派多模型 runner（隐藏 rubric），各自在独立目录从零实现 | diff + 复述意图派多模型对手，各自在独立 worktree 试图跑出失败 |
| 回来的是 | `PASS` / `ISSUES` / `BLOCKED` 报告加精确 SHA 与证据 | 若干份可运行的完整候选实现与理由 | 带精确命令与失败输出的运行证明（未运行的一律禁报） |
| 合并规则 | 缺 SHA/方法丢弃重派，缺口记 gap；汇总覆盖或按预设竞速规则选胜者 | 异厂商只读 judge 打分 → 父 agent 通读选 base → 手工 graft 亮点 | 跳过打分与择一：主流程逐条重跑验真**求并集**进 `Findings`，其余进 `Dropped` |
| 谁来拍板 | 父 agent 汇总校验收据 | 父 agent 对照 cross-judge 结论选 base 并验证 | 父 agent 只报告 `Intent / Findings / Dropped`，不自动改代码 |

两个容易搞错的点：

1. **`arena` 产出合成代码，`swarm` 产出汇总报告，`interrogate` 产出实跑证伪清单。** `interrogate` 的对手同样在独立 worktree 中运行代码/复现脚本（含未提交改动拷贝），但只回传被运行证实的失败证据，绝不直接改主工作区。
2. **`interrogate` 明确不自动改代码，且公开 `Dropped`。** 风格、命名、未运行推测统统丢弃，同时把各对手丢弃数与理由摆给用户，避免过滤黑盒。

此外，长周期多 PR 并发还有第四种分布式拓扑——[`autopilot-full`](../../skills/poteto-mode/playbooks/autopilot-full.md)：Root 层只拥有 verdict 与 `/loop 1h` 副作用探活（加放宽门禁的 countersign 闸门），每个 PR 一名独立 Owner 直接 off trunk 并行交付，绝不互相 stack。

源码：[`skills/swarm/SKILL.md`](../../skills/swarm/SKILL.md)、[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)、[`skills/interrogate/SKILL.md`](../../skills/interrogate/SKILL.md)。这张表的取舍与外部同类观察一致，见 [共鸣与分歧](../06_comparisons-and-critiques/corroboration.md)。


## 其他 skill 的 subagent 形状

- `swarm`：brief 各自独立，写 goal、scope、slice 或 race arm、怎么验证、report 什么。报告用 `PASS` / `ISSUES` / `BLOCKED` 加证据。结果没记录 brief 要求的 SHA 与方法就丢掉并重派一次，第二次仍缺记 gap；gap 不算 pass。源码：[`skills/swarm/SKILL.md`](../../skills/swarm/SKILL.md)。
- `arena`：每个候选有自己的输出位置，因为候选会写文件；跨候选共享写入靠先分开。源码：[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)。
- `maintain-verification-skill`：每个 feature 一个只读 subagent 读源码，children 不驱动应用也不编辑文件；返回 feature summary、source entry points、likely drift、one recipe。源码：[`skills/maintain-verification-skill/SKILL.md`](../../skills/maintain-verification-skill/SKILL.md)。
- `show-me-your-work`：把重要判断写成 decision trail，长跑或无人值守的工作留一份可审计记录。源码：[`skills/show-me-your-work/SKILL.md`](../../skills/show-me-your-work/SKILL.md)。

## 代价

- 成本。每个 subagent 是一次完整生成，N 个 worker 是 N 份 token。
- kickoff 质量决定上限。含糊的 kickoff 会安静地失败，因为 worker 不能反问你。
- 共享写入会互相破坏。同一 branch、同一文件、同一 key 上的并发要先分开，不能靠锁。
- 多层会重复付上下文成本。每嵌套一层都要重读一遍上下文。

## 关键洞察

1. subagent 的可靠性来自 kickoff 与 `worker.md` 的共同契约，不来自模型。
2. fresh 是一种正确性策略，避免指令在 resume 链里悄悄丢失。
3. 父 agent 的复核不可省，否则多 agent 只是把同一个盲点复制了多份。
