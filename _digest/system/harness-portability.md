# harness 可移植性

## 一句话

pstack 按 Cursor 的模型写成，但在 `poteto-mode` 的 **Harness** 一节，以及 `how`、`why`、`reflect`、`swarm`、`interrogate` 各自的 **Other harnesses** spawn 映射段里，逐项写了换 harness 时要换成什么。可移植性来自这些显式映射和降级，不来自中间抽象。

## 映射

逐项的对照表在 [poteto-mode 的 Harness](../patterns/harness-portability.md)，只在那里维护。本页只记这张表的范围和它的代价，不复制表格，避免两处各自漂移。

覆盖的七类：subagent 工具（`Task` → `Agent` / `task` / `spawn_agent`）、云端 agent、`poteto-agent` 的替代、模型设置文件、推理档位与速度、会话记录路径、skill 目录与结构化提问。

`arena` 和 `architect` 不重复这张表：它们只写设置文件路径，并复用 `arena` 的 runner 规则。

## 缺生态插件时的替代

缺什么、用什么代替，同样记在 [poteto-mode 的 Harness](../patterns/harness-portability.md)。这里只留判断：替代方案不是等价物。云端 agent 的隔离性、control skill 的覆盖面、`/loop` 的唤醒语义，都会影响流程的可靠性。pstack 的处理方式是明说降级，而不是假装能力仍在。

## 为什么写在正文里

pstack 没有 harness adapter 文件，也没有能力探测脚本。它在正文里写条件分支：

```text
Task 在你的 harness 里是 Agent / task / spawn_agent。
environment 是 cloud 时用云端；否则本地 worktree。
slug 不被接受时，用同家族最近的 slug，并说明。
```

好处是 agent 读到的就是当前要做的判断，不需要先理解一份中间抽象。代价是同一段映射在五个 skill 里重复，上游改一处，本地要跟五处，没有单一来源。

## 边界

- **"能跑"与"等价"不是一回事。** 没有云端 agent 时，`swarm` 的隔离假设变了；没有 control skill 时，`shipping` 的独立验证只能靠现有自动化或人工。
- **模型 slug 是最不可移植的部分。** 各 harness 的模型目录不同，pstack 只能用"同家族降级 + 说明"兜底。
- **`disable-model-invocation` 的执行方式仓库没有说明。** 见 [调用模型](./invocation-model.md)。
- **重复的映射段会漂移。** 修一处不等于修全部，这是当前结构的已知成本。本目录内的重复已收敛到 `patterns/harness-portability.md` 一处，上游正文里的重复仍在。

## 关键洞察

1. 可移植性可以是一组显式分支，不必是中间抽象。代价是重复，收益是执行时不需要额外理解。
2. 降级要可见。"用同家族最近的 slug 并说明"比悄悄换模型更可靠。
3. 能力缺失要写替代路径。只写"需要 control skill"会把没装的人挡在门外。
4. 映射写在正文里，读者读到的就是当前要执行的判断；代价是没有单一来源。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)（Harness）
- [`skills/how/SKILL.md`](../../skills/how/SKILL.md)、[`why`](../../skills/why/SKILL.md)、[`reflect`](../../skills/reflect/SKILL.md)、[`swarm`](../../skills/swarm/SKILL.md)、[`interrogate`](../../skills/interrogate/SKILL.md)
- [`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)、[`architect`](../../skills/architect/SKILL.md)
