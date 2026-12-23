# harness 可移植性

## 一句话

pstack 按 Cursor 的模型写成。镜像在 `poteto-mode` 的 **Harness** 一节集中写换 harness 时的逐项映射；上游另有一份 `docs/harness/claude-code.md` 适配层。可移植性来自这些显式映射和降级，不来自中间抽象。

## 映射

逐项的对照表在 [poteto-mode 的 Harness](../02_core-mechanisms/harness-mapping.md)，只在那里维护。本页只记这张表的范围和它的代价，不复制表格，避免两处各自漂移。

覆盖的八类：subagent 工具（`Task` → `Agent` / `task` / `spawn_agent`）、`poteto-agent` 的替代、模型设置文件、会话记录路径、skill 目录、结构化提问、以及生态插件与 `/loop` 缺失时的替代。

各 skill 正文不再重复这张表；`reflect`、`swarm`、`interrogate` 等里用到 Cursor 名字的地方，统一按 Harness 一节映射（当前 `why/SKILL.md` 已无 Cursor 专属名称）。

## 缺生态插件时的替代

缺什么、用什么代替，同样记在 [poteto-mode 的 Harness](../02_core-mechanisms/harness-mapping.md)。这里只留判断：替代方案不是等价物。云端 agent 的隔离性、control skill 的覆盖面、`/loop` 的唤醒语义，都会影响流程的可靠性。pstack 的处理方式是明说降级，而不是假装能力仍在。

## 为什么写在正文里

上游为 Claude Code 提供了一份 adapter 文件；镜像则把跨 harness 的映射集中在一节。两者都是把条件分支写成可读的正文：

```text
Task 在你的 harness 里是 Agent / task / spawn_agent。
environment 是 cloud 时用云端；否则本地 worktree。
slug 不被接受时，用同家族最近的 slug，并说明。
```

好处是 agent 读到的就是当前要做的判断，不需要先理解一份中间抽象。代价是这份集中映射由镜像维护，上游改正文时要人工跟一次。

## 边界

- **"能跑"与"等价"不是一回事。** 没有云端 agent 时，`swarm` 的隔离假设变了；没有 control skill 时，`shipping` 的独立验证只能靠现有自动化或人工。
- **模型 slug 是最不可移植的部分。** 各 harness 的模型目录不同，pstack 只能用"同家族降级 + 说明"兜底。
- **`disable-model-invocation` 的执行方式仓库没有说明。** 见 [调用模型](./invocation-model.md)。
- **集中映射与上游正文会漂移。** 上游正文仍按 Cursor 写；它改一处，镜像的 Harness 一节要人工跟。

## 关键洞察

1. 可移植性可以是一组显式分支，不必是中间抽象。代价是要有人跟上游，收益是执行时不需要额外理解。
2. 降级要可见。"用同家族最近的 slug 并说明"比悄悄换模型更可靠。
3. 能力缺失要写替代路径。只写"需要 control skill"会把没装的人挡在门外。
4. 映射集中在一节，读者读到的就是当前要执行的判断；代价是这一节不在上游，得跟。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)（Harness）
- [`skills/how/SKILL.md`](../../skills/how/SKILL.md)、[`why`](../../skills/why/SKILL.md)、[`reflect`](../../skills/reflect/SKILL.md)、[`swarm`](../../skills/swarm/SKILL.md)、[`interrogate`](../../skills/interrogate/SKILL.md)
- [`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)、[`architect`](../../skills/architect/SKILL.md)
