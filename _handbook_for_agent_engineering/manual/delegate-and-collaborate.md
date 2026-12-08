# 委派：Subagent 与 kickoff

> 本章 4 个单元 · [手册目录](./README.md) · [上一章：设计与计划](./design-and-plan.md) · [下一章：验证与 verdict](./verify.md)

## 这一章解决什么

委派失控通常不是模型能力问题，而是输入问题：kickoff 没写清目标与验收，subagent 类型选错，或者父 agent 不看 diff 就转述"做完了"。pstack 把这些拆成四块：Subagents 的默认值、kickoff 与 `worker.md` 的共同契约、fresh 与 resume 的边界，以及多天 / 多队列项目该路由到哪。

| 单元 | 卡点 | 带走 |
|---|---|---|
| 3.1 | 不知道 subagent 默认该怎样跑 | `poteto-mode#Subagents` 的默认值 |
| 3.2 | kickoff 写完，worker 还是做偏 | kickoff 的骨架与 `worker.md` 的规则 |
| 3.3 | 该新开还是续用？角色模型怎么选？ | fresh / resume 判断与 role line |
| 3.4 | 工作跨很多天、很多 PR | `figure-it-out` 与 autopilot 队列 |

---

## 背后的判断：为什么失败总在派之前

因为 subagent 看不到 sibling，看不到你的 chat，也看不到你没写下来的意图。

对它来说，kickoff 之外的世界不存在。上游没有给一张九字段模板，而是把契约拆成两半：`worker.md` 放所有任务共享的规则，kickoff 放这一次任务的目标与验收。缺的是后者时，执行者只能自己发明那一部分，而发明得越自信，回来时越难察觉。写不出一句话的目标，说明这个 unit 还没切好——先别派。

同一条推理解释了"父 agent 必须读 diff"。转述会把"我没看"变成"它说没问题"，而这两句话在事后完全无法区分。

源码：`skills/poteto-mode/SKILL.md#Subagents`、`skills/poteto-mode/worker.md`。

### 它不解决什么

kickoff 补得再满，也补不回「这个 agent 见过你没写下来的东西」。有些判断只能靠当面说清，而那恰恰是字段装不下的部分——pstack 的处理是把长期有效的规则写进 `worker.md`，把这一次的验收写进 kickoff，而不是指望写得更详细。

代价也是真的：kickoff 与「默认 fresh」都会让一次委派变慢。派一个只跑一条命令的 unit 却写满整页，是仪式；源码允许把它压成一段，但仍要含目标、边界和验证。

### 这一节的外部对照

另一个做 coding agent 的团队独立得出同一拓扑：写入必须单线程，其他 agent 只在周围提供智能；他们发现干净的上下文审查者平均每个 PR 能抓出两个问题，而且**最好不共享**作者的上下文。这与「默认 fresh subagent」「把上一个 agent 的报告全文贴进 kickoff」是同一件事的两种说法。

见 digest 的 [Subagent 与 kickoff](../../_digest/patterns/subagent-topology.md)。

## 3.1 Subagents 的默认值

### 工作情境

你让一个 subagent 改导出器。它改了，但没跑测试，也没告诉你改了哪些文件。回来看 diff，发现它顺手重构了页面。

pstack 的 Subagents 一节先把默认值定死：后台运行、agent 模式、给文件指针、按角色指定模型、父 agent 自己复核。源码：`skills/poteto-mode/SKILL.md#Subagents`。

### 做法

- playbook 步骤里的任何 subagent 默认用 `poteto-agent`，不只是写代码。`interrogate`、`swarm`、`arena` 自带 `subagent_type`，不被覆盖。
- 默认后台运行（`run_in_background: true`），agent 模式；`readonly` 会剥掉 MCP，除非 skill 明确要只读，否则不要加。
- 给文件指针，不把整段上下文内联。
- 每个角色显式指定模型；难度决定 effort，参考 `setup-pstack` 的 role lines。
- 父 agent 拥有每个 subagent 的产出：自己看 diff、自己跑检查、自己写总结，不原样转述。

### 质量门

- kickoff 里有明确的目标、验收与验证命令。
- subagent 类型正确；没有把自带 `subagent_type` 的 skill 覆盖成 `poteto-agent`。
- 父 agent 看过了 diff 和验证输出。

### 进阶

后台不是默认就安全。`readonly: true` 会剥掉 MCP；需要查 ticket、chat、trace 时，用 agent 模式并在 prompt 里限制可写范围。

---

## 3.2 kickoff：worker.md 加这一次的目标

### 工作情境

你写了一句"把勾选导出做完"，worker 做出来的东西和你想的不一样。它不能反问你，只能按自己的默认值补。

### 带走什么

每个 subagent 的 kickoff 第一行固定是：

```text
Read <path>/worker.md before anything else.
```

`<path>` 是 `poteto-mode` 目录的绝对路径；用 `poteto-agent` 时，kickoff 里再附上 `poteto-mode/SKILL.md` 的绝对路径。然后才是这一次的任务：

```text
目标：让勾选导出只导出选中的行。
范围：可以写 exporter/ 与 export-page/；不改 skills/ 与 package.json；独占 branch feat/export-selection。
验收：勾选 3 行导出 3 行，表头与全量一致；无勾选时按钮禁用并提示。
验证：`pnpm test exporter`；打开导出页勾选 3 行、下载并读行数。
```

`worker.md` 承载所有任务共享的规则，不必在每条 kickoff 里重抄：

- kickoff 的 bar 就是全部 bar，subagent 不许加检查、门、签收或评审轮；
- 不向人提问；能撤销的选择自己选并说明；只有 deploy、删数据、force-push 共享分支、给外部人发消息才停；
- 开 PR 一律 ready，从不 draft；标题 `type(scope): subject`；正文 40 行内，按 Why / What changed / Scope / Tradeoffs / Blast Radius / Verification 顺序；
- 证据日志、运行历史和长表放文件或 PR 评论，正文只给链接。

源码：`skills/poteto-mode/worker.md`、`skills/poteto-mode/SKILL.md#Non-negotiables`。

### 做法

1. 先写目标与验收。写不出验收，说明工作还没切开。
2. 范围与禁止分开写。范围说"做哪里"，禁止说"哪里不能碰"。
3. 上下文用文件和 PR 指针；依赖的上游报告逐字粘贴，因为 worker 看不到兄弟。不要把整段聊天粘进去。
4. 验证写成可执行命令或可观察表面。`prove-it-works` 认的是真实产物，不是"我跑过了"。
5. 回来时的形状由 `worker.md` 的 PR 规则兜住；unit 级别还需要 status、branch、head SHA、verdict 与偏离时，单独写进 kickoff。

### 质量门

- kickoff 按 unit 大小收放；一条命令的 unit 可压成一段，仍要点名目标、边界、验证。
- 验收能通过或失败。
- 验证是命令或真实表面，不是"检查一下"。
- 禁止项至少挡住一种扩大解释。

---

## 3.3 fresh、resume 与角色

### 工作情境

一个 subagent 做到一半，你要它继续。是 resume，还是新开一个？

pstack 的默认是 fresh：新任务带 consolidated scope（原始 kickoff、后续指令、上一个 agent 的报告和分支）。只有新工作确实依赖旧 agent 的状态（本地 checkout、未提交改动、还在跑的进程）时才 resume。源码：`skills/poteto-mode/SKILL.md#Subagents`。

### 做法

- fresh 时，把上一个 agent 的报告和分支指针放进 kickoff，不要把它的整段对话塞进去。
- resume 只在状态搬不走时用；resume 链会安静地丢指令，源码明确警告过。
- 角色行从设置文件读。0.15.51 的默认角色是：`feature, refactoring`、`bug-fix`、`perf-issue`、`hillclimb`、`judgment and prose`、`arena runners`、`arena cross-judge pool`、`swarm workers`、`interrogate reviewers`。旧的 how explorer、how explainer、why investigators、why synthesizer、reflect tooling、reflect judgment, divergent, synthesizer、architect runners、hardest tasks 这些角色已退役。
- 角色行缺失时，退回 skill 内默认值；不要把默认值硬编码进 kickoff。

### 质量门

- 新任务默认 fresh；resume 有明确的状态理由。
- 每个 subagent 有角色行或 skill 默认值。
- kickoff 里没有"继续上次"这种无法执行的指令。

---

## 3.4 多天项目：先设计流程，再按队列跑

### 工作情境

工作超出一个 agent 的一个 session：几十个 stacked PR、几十到几百个 subagent、operator 一天看两次。

pstack 没有 `orchestrate` playbook，也没有 coordinator / sub-coordinator、`units.tsv`、`preferences.md`、单一 stacker 这些机制。现在只有两条路：

- **没有现成的 playbook 适配**：交给 `figure-it-out`，它现场设计一套专门流程，质量要求与自带 playbook 相同。
- **一批 PR 要全自动推进**：`autopilot-full`（各自合并）或 `autopilot-stack`（交出待人工落地的栈）。

执行阶段仍然是 `poteto-mode` 的 playbook 步骤加 `worker.md` 的 subagent 契约；没有另一套 coordinator 编排层。

### 质量门

- 流程由 `figure-it-out` 写出并且有 done predicate；不是"边跑边想"。
- 每个 unit 有 verdict、PR 和 head SHA。
- 队列类任务声明了合并规则：谁合并、什么条件下合并。
- 父 agent 或独立 verifier 复核过每个 unit 的证据。

---

## 本章与 pstack 的边界

pstack 处理协作的机制只剩三层：`poteto-mode` 的 Subagents 默认值、`worker.md` 的共同规则、以及每个 skill 自己的 `subagent_type` 与角色行。长期项目不再有专用 playbook，`figure-it-out` 负责现设计，`autopilot-*` 负责队列。不要给这些机制另起名字，也不要把已删除的 coordinator / stacker 结构写回流程里。
