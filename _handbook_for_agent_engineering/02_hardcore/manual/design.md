# 2 设计、并发拓扑与切片：形状先于代码，隔离先于并行

> 硬核手册 · 第 2 章 ｜ 上一章：[第 1 章：意图与入口](./intent.md) ｜ 下一章：[第 3 章：委派与容错自主](./delegate.md) ｜ 入门对应：[教程 03–05（形状、设计与切片）](../../01_getting_started/tutorial/03-shape.md)

> **一句话：** 大多数返工根源不在代码细节，在数据形状和并发边界定错了。写代码前先锁死数据结构；跨边界画双形状择一；并发 fan-out 按任务目标严格区分 `swarm`、`arena` 与 `interrogate` 三种合并语义。

![形状先于代码](../../01_getting_started/tutorial/figures/03-shape.svg)

> **读图判断：** 非法状态在类型上写不出来，后面就不用在五个文件里打地鼠写 `if`。

## 背后的判断

Agent 写代码时有一个极强的默认惯性：拿到需求立刻打开最近的一个文件，顺手加几个 `if` 和兼容分支让编译先过。短期最快，但每多一轮迭代就会长出散落多处的防御性补丁。

pstack 对抗这种熵增的手段不是“先写 20 页 RFC”，而是把设计压缩成四个**贴近代码、可立刻验证的最小工件**：

1. **命名数据形状（Data Shape）：** 先定输入联合、核心结果结构与穷举失败出口。
2. **双形状对比（`architect`）：** 跨函数边界只画两个真有差异的接口形状，用三条硬属性裁决。
3. **跑出来看（`prototype` / `hillclimb`）：** 能靠跑一次回答的分叉绝不空谈；持续优化靠冻结 harness 单变量爬坡。
4. **并发隔离与安全切片（`feature` 四 checkpoint / 三类 fan-out）：** 先消除共享写入，再决定是串行、分片并行、竞标移植还是证伪对抗。

## 2.1 先定数据形状：消灭散落的 `if` 补丁

写业务逻辑前先锁死三个问题：输入有哪几种合法形态？输出有哪些结构化结果？失败有哪几个明确出口？

以批量归档为例，如果接口只返回 `{ ok: boolean }`，下游 UI 和调用方就会被迫在五个文件里各自猜“是空选择、已归档还是没权限”。把领域写成结构（`Selection` 联合类型 + 带 `reason` 清单的 `ArchiveResult`），下游代码几乎自动收敛。

三条核心原则在这里协同工作：

- **`principle-model-the-domain`：** 把领域编码进结构（状态机、类型模型、注册表、reducer），而非散落的条件分支。
- **`principle-foundational-thinking`：** 先定核心数据结构、scaffold 与 feature 的顺序，以及并发参与者到底共享什么状态。
- **`principle-boundary-discipline` + `principle-type-system-discipline`：** 在系统边界集中做校验解析，让非法状态无法在内部类型中被表示，内部业务逻辑保持纯粹。

源码：[`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Non-negotiables；[`skills/principle-model-the-domain/SKILL.md`](../../../skills/principle-model-the-domain/SKILL.md)；[`skills/principle-foundational-thinking/SKILL.md`](../../../skills/principle-foundational-thinking/SKILL.md)；[`skills/principle-boundary-discipline/SKILL.md`](../../../skills/principle-boundary-discipline/SKILL.md)。

## 2.2 `architect` 与 `prototype`：按代价升级设计手段

![跨边界设计选型漏斗](../../01_getting_started/tutorial/figures/04-design.svg)

> **读图判断：** 别靠审美争方案——拿底栏三条冷酷标准（单一 owner、单一路径、最小调用心智）直接砍掉双头持有状态。

### `architect`：跨边界改动，画两个形状择一

`architect` 是短协议（当前源码没有旧版 Phase A–E 仪式），只做三步：追一遍触及的系统 → 画出两个真正不同的接口/所有权形状 → 按三条可核查标准择一，**不写实现代码**：

1. **每份状态一个 owner**：谁写谁读唯一，杜绝手工同步双份状态。
2. **每件事一条受支持的路**：删掉旧路和一层套一层的单调用者包装（`principle-minimize-reader-load`），防止后续 Agent 抄错路。
3. **调用者知道最少**：隐藏内部细节，把复杂度锁在模块内部。

如果发现自己在同一处反复打 workaround，直接触发 `principle-redesign-from-first-principles` 重画底座；如果设计太大或有争议，直接升格跑 `arena`。

### `prototype` 与 `hillclimb`：能跑出结果的，不要靠猜

- **`prototype`：** 凡是跑一下就能观察的分叉（布局、时序、算法、交互手感），直接在临时目录做一次性对比原型，放在切换器后面各自驱动并留截图/录屏/计时。**用完即删，绝不把原型债带进生产代码。**
- **`hillclimb`：** 面向单一可量化指标的持续科学优化。核心纪律是**先证明 harness 灵敏度并冻结它**，随后每轮只测一个基于架构机理的假设——单变量改动、冻结命令复测、回归门全绿且超过噪声才保留（一赢一 commit），否则彻底回滚；绝不悄悄放宽停止谓词。

源码：[`skills/architect/SKILL.md`](../../../skills/architect/SKILL.md)；[`skills/poteto-mode/playbooks/prototype.md`](../../../skills/poteto-mode/playbooks/prototype.md)；[`skills/poteto-mode/playbooks/hillclimb.md`](../../../skills/poteto-mode/playbooks/hillclimb.md)。

## 2.3 同一种 Fan-out 原语，三种截然不同的多 Agent 拓扑

很多团队做多 Agent 失败，是因为把“并发派 3 个 Agent”混为一谈，最后退化成“几个模型一起瞎聊投票”。pstack 的 `swarm`、`arena` 和 `interrogate` 复用同一套并行隔离原语（各自独立目录/worktree），**真正决定成败的是合并规则**：

![三种多 Agent Fan-out 拓扑对照](./figures/fanout-topologies.svg)

> **读图判断：** 三种拓扑真正的差别在底部“合并语义”：`swarm` 汇总覆盖，`arena` 选底座再嫁接，`interrogate` 只留跑出失败的并集。

| 维度 | `swarm`（分片覆盖 / 竞速） | `arena`（设计竞标 + 择优移植） | `interrogate`（证伪式对抗评审） |
|---|---|---|---|
| **派什么** | 互斥分片，或同 brief 竞速 | N 个异模型跑同一 brief（隐藏 rubric） | N 个异模型在独立 worktree 攻破同一 diff |
| **硬隔离** | 各自独立可写输出 + 强制记录 SHA/方法 | 独立 git worktree 或 `/tmp/arena-*` | 独立 worktree（含拷贝的未提交改动） |
| **裁判机制** | 协调者校验收据（缺 SHA 丢弃重派，缺口记 gap） | 强制**异厂商只读 judge**按 rubric 打分 + 协调者通读全量 | 跳过投票与择一：主流程**逐条重跑命令验真** |
| **合并规则** | 汇总覆盖表，或按预设规则（`first pass`/`rank all`/`best-of`）选胜者 | 选最易维护的一份做底座，**手工移植**落选者 1–2 个亮点（`Graft`） | **求并集**：保留主流程重跑证实且打破意图的缺陷，未过验真的提交项进 `Dropped`（对手侧已预先排除未运行意见） |
| **反常信号** | 两次漏报 SHA → 记 gap，绝不算 PASS | 全员收敛 = 强共识；剧烈发散 = Phase A 没写清，重框不折中 | `no verified findings` 合法；`Dropped` 必须暴露给人推翻 |

源码：[`skills/swarm/SKILL.md`](../../../skills/swarm/SKILL.md)、[`skills/arena/SKILL.md`](../../../skills/arena/SKILL.md)、[`skills/interrogate/SKILL.md`](../../../skills/interrogate/SKILL.md)。

## 2.4 切片与计划：消除共享写入先于加锁

![切片与并发安全闸门](../../01_getting_started/tutorial/figures/05-slice.svg)

> **读图判断：** 撞树并行比串行慢十倍——先在物理上切开 worktree，再过右边四道零跳过检查点。

在 `feature` 委派之前，必须先过四个 throughput checkpoint，不适用项保留写 `n/a: <reason>`，绝不直接删掉：

1. **阻塞先行（Blocking first）：** fan-out 前必须先落地的契约门。
2. **独立工作流（Independent streams）：** 文件、服务、层互不重叠才允许并行。
3. **共享可变状态（Shared mutable state）：** 遵循 `principle-separate-before-serializing-shared-state`，默认先拆写入目标；只有单一写者是真不变量时才串行。
4. **最小安全分解（Minimum safe split）：** 如果 1 个 worker 最好，明说为什么——**不为了并行而并行**。

跨多个 PR 时转入 `multi-phase-plan`：计划文件本身是交付物（依赖图、PR 顺序、每个 PR 的改动文件与 unit/live/perf 三类验证谓词），**必须等 operator 明确批准才开工**，改交互的 PR 等人工 review 再合。

源码：[`skills/poteto-mode/playbooks/feature.md`](../../../skills/poteto-mode/playbooks/feature.md) 第 3 步；[`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../../skills/poteto-mode/playbooks/multi-phase-plan.md)；[`skills/principle-separate-before-serializing-shared-state/SKILL.md`](../../../skills/principle-separate-before-serializing-shared-state/SKILL.md)。

## 2.5 正面继承与反面躲避

- **正面继承 ✓：** 写代码前先用 10 行类型定义锁死数据形状和失败出口；把多 Agent 并发严格拆成“分片汇总 / 盲评移植 / 实跑证伪”三种不同合并语义，绝不让多模型共享写入或靠嘴炮投票。
- **反面躲避 ⚠：**
  1. **`arena` 成本极高：** 多模型生成 + 跨厂商评判 + 手工移植，只值得用在公开 API、核心数据协议这类改起来极痛的底座，绝别拿它挑一个组件样式。
  2. **原型债：** `prototype` 的一次性代码若偷懒直接转正，会把缺乏边界检查的草稿永久埋进主干。
  3. **假并行：** 没过四个 checkpoint 就强行 fan-out，最后花在解冲突上的时间远超单 worker。

## 代价与边界

### 它不解决什么

- **需求本身的对错。** 形状画得再干净、arena 选得再好，也不能证明这个功能值得做。
- **产品与审美取舍。** 原型可以测出哪个更快，不能替你决定“要速度还是要多一个按钮”。
- **plan 不是持久 spec。** `multi-phase-plan` 只负责把执行切成可逐个证明的 PR，落地后不维护需求追溯文档。

## 源码

- [`skills/architect/SKILL.md`](../../../skills/architect/SKILL.md)
- [`skills/arena/SKILL.md`](../../../skills/arena/SKILL.md)、[`skills/swarm/SKILL.md`](../../../skills/swarm/SKILL.md)
- [`skills/poteto-mode/playbooks/prototype.md`](../../../skills/poteto-mode/playbooks/prototype.md)、[`skills/poteto-mode/playbooks/hillclimb.md`](../../../skills/poteto-mode/playbooks/hillclimb.md)
- [`skills/poteto-mode/playbooks/feature.md`](../../../skills/poteto-mode/playbooks/feature.md)、[`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../../skills/poteto-mode/playbooks/multi-phase-plan.md)
- 延伸对照：[Subagent 与并发拓扑](../../../_digested/02_core-mechanisms/subagent-topology.md)
