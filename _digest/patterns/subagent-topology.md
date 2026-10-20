# Subagent 与 brief

`poteto-mode` 的 Subagents 一节定基本约束，`orchestrate` 的 brief 定输入，两者合起来才是一次委派。父 agent 保留 playbook、todo 和最终判断；subagent 是输入输出封闭的执行单元。

![什么时候值得派 subagent](../figures/delegate-decision.svg)

## 为什么 brief 是唯一的接口

subagent 看不到 sibling，看不到你的 chat，也看不到你的意图。对它来说，**brief 之外的世界不存在**。

这句话把"字段"的性质变了。九个字段不是一份待办清单，而是唯一的输入通道。缺一个字段不等于"这次疏忽了"，等于**执行者必须自己发明那一部分**，而且发明得越自信，回来时越难发现问题。

这也解释了为什么源码把填不满的字段当成 refuse-to-spawn 条件，而不是"先派出去看看"：派出去之后，那个空白会被一个猜测填上，而你会把它当成你的决定。

同一条推理给出"默认 fresh"的理由。resume 一条旧链路，等于假设那个 agent 仍然记得未被重申的部分；而它只记得被写进它上下文的东西。interrupt 过的 resume 会静默丢指令，正是因为那些指令没有再进过一次 brief。

## `poteto-mode` 的 Subagents

- playbook 步骤里派的 subagent 用 `subagent_type: "poteto-agent"`。`how`、`why`、`interrogate`、`reflect`、`swarm` 自带 `subagent_type`，按 skill 写的来，不覆盖成 `poteto-agent`。
- 每次 `Task` 调用的默认：`run_in_background: true`、`readonly: false`（`readonly` 会剥掉 MCP）、给文件指针而不是内联上下文、每个角色显式指定模型。
- 角色行缺失时用 skill 默认值；`inherit-parent` 或 `auto` 时省略 `model`。难度决定档位：最难的工作交给 `hardest tasks` 的模型，例行的机械改动交给快的 code 模型。
- 默认 fresh subagent：新任务带 consolidated scope，即原始 brief、之后每一条指令、上一个 agent 的报告和分支。只有新工作确实依赖它持有的状态（本地 checkout、未提交改动、还在跑的进程）时才 resume。interrupt 过的 resume 会静默丢指令。
- 父 agent 拥有 subagent 的工作：自己看 diff，自己写总结，不原样转述。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)。

## `orchestrate` 的 brief

九个字段：GOAL / SCOPE / CONTEXT / ACCEPTANCE / VERIFY / TIMEBOX / FORBIDDEN / REPORT / STANDING。STANDING 把 `preferences.md` 逐字贴进去。

- GOAL 一句话，一个没有 chat 访问权限的陌生人也能执行。
- SCOPE 写可写的路径、不可写的路径、独占的 worktree 或 branch。
- CONTEXT 给文件与 PR 指针；依赖的上游报告要全文贴进来，因为 worker 看不到 sibling。
- ACCEPTANCE 一条一行，可检查。VERIFY 给准确命令或 control skill 路径，加已知 gotcha。TIMEBOX 到期返回部分结论并停。FORBIDDEN 写禁止动作。REPORT 要 status、branch、head SHA、PR、verdict、实际跑了什么、偏差、后续建议。
- 填不出的字段说明这个 unit 还没 scoped，是 refuse-to-spawn 条件。
- brief 要按 unit 大小伸缩。一条命令的 unit 可以压成一段，但仍要含 goal、scope、verify 命令和 report 形状。
- 永远不要 resume-chain 一条 brief。用 fresh subagent 加 consolidated scope。

源码：[`skills/poteto-mode/playbooks/orchestrate.md#the-brief`](../../skills/poteto-mode/playbooks/orchestrate.md#the-brief)。

## 三个 fan-out skill 只在合并规则上不同

`swarm`、`arena`、`interrogate` 都会一次派多个 subagent，brief 写法也像，所以最容易混。它们的差别不在"派多少个"，而在**回来之后拿它们做什么**——也就是合并规则：

| | `swarm` | `arena` | `interrogate` |
|---|---|---|---|
| 派什么 | 一个 brief 派多个 worker，各管一片或各跑一个 race arm | 同一件事派多个 runner，各自从零写一份完整候选 | 一份 diff 派多个 reviewer，各自独立找问题 |
| 回来的是 | 报告（`PASS` / `ISSUES` / `BLOCKED`）加证据 | 若干份可运行的完整实现 | 若干条批评意见 |
| 合并规则 | 聚合成一份报告；缺 SHA 或方法的报告丢弃重派 | 选一个做 base，把落选方案的零件嫁接过来 | 不自动应用任何改动，综合成一份 verdict 交给人 |
| 谁来拍板 | 父 agent 汇总 | 父 agent 读完全部候选，再与 cross-judge 比对 | 父 agent 读完全部意见，自己写结论 |

两个容易搞错的点：

1. **`arena` 的产品是代码，其余两个的产品是文字。** 所以 arena 的每个候选要有自己的输出位置（候选会写文件），swarm 与 interrogate 的 subagent 只读或只写自己的 patch 之外的东西。
2. **`interrogate` 明确不自动改代码。** 它的对抗信号来自模型不同，不来自给同一个模型分配不同人格；它的交付物是一份综合 verdict，不是一堆可以直接 `git apply` 的补丁。

源码：[`skills/swarm/SKILL.md`](../../skills/swarm/SKILL.md)、[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)、[`skills/interrogate/SKILL.md`](../../skills/interrogate/SKILL.md)。这张表的取舍与外部同类观察一致，见 [共鸣与分歧](../landscape/corroboration.md)。


## 其他 skill 的 subagent 形状

- `swarm`：brief 各自独立，写 goal、scope、slice 或 race arm、怎么验证、report 什么。报告用 `PASS` / `ISSUES` / `BLOCKED` 加证据。结果没记录 brief 要求的 SHA 与方法就丢掉并重派一次，第二次仍缺记 gap；gap 不算 pass。源码：[`skills/swarm/SKILL.md`](../../skills/swarm/SKILL.md)。
- `arena`：每个候选有自己的输出位置，因为候选会写文件；跨候选共享写入靠先分开。源码：[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)。
- `maintain-verification-skill`：每个 feature 一个只读 subagent 读源码，children 不驱动应用也不编辑文件；返回 feature summary、source entry points、likely drift、one recipe。源码：[`skills/maintain-verification-skill/SKILL.md`](../../skills/maintain-verification-skill/SKILL.md)。
- `orchestrate`：coordinator → sub-coordinator → worker / verifier，嵌套最多 3 层；in-flight 子 agent 约 10 个，滚动窗口，不做阻塞批次；每个 worktree 一个写者；unit 的 verifier 换一个模型家族。源码：[`skills/poteto-mode/playbooks/orchestrate.md#roles-and-placement`](../../skills/poteto-mode/playbooks/orchestrate.md#roles-and-placement)。

## 代价

- 成本。每个 subagent 是一次完整生成，N 个 worker 是 N 份 token。
- brief 质量决定上限。`orchestrate` 说 brief 就是产品；含糊的 brief 会安静地失败，因为 worker 不能反问你。
- 共享写入会互相破坏。同一 branch、同一文件、同一 key 上的并发要先分开，不能靠锁。
- 多层会重复付上下文成本。每嵌套一层都要重读一遍上下文。

## 关键洞察

1. subagent 的可靠性来自 brief，不来自模型。
2. fresh 是一种正确性策略，避免指令在 resume 链里悄悄丢失。
3. 父 agent 的复核不可省，否则多 agent 只是把同一个盲点复制了多份。
