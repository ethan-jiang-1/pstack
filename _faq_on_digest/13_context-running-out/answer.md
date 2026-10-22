# 先降低占用，再考虑停；停是显式动作，不是放弃

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [Subagent 与 brief](../../_digest/patterns/subagent-topology.md)

## 直接回答

先做一件不需要停下的事：**把批量工作移出主线程**。上下文紧张的第一反应应该是"分派"，不是"停"。

真的需要停时，用 `Pause safely`——它是**显式动作**，只在你明确说"暂停"时发生。源码说得很清楚：说"继续"、"去睡觉，继续跑"、"别停"的意思都是**不要暂停**。

## 三种情况，三种处理

| 情况 | 判断依据 | 做什么 |
|---|---|---|
| **占用太多但还能继续** | 主线程里堆着大输出、长文件、重复读取 | 分派出去，主线程只留摘要 |
| **必须中断**（要关机、要换任务、要压缩上下文） | 你明确说了暂停 | `Pause safely` |
| **已中断，要接上** | 任务停了、要换人接手、或者要接管别人的工作 | `Session pickup` |

三者不是同一件事，混用会出问题：把"占用多"当"该停"，会白白丢掉一段能继续的工作；把"该停"当"占用多"，会在不安全的边界上被打断。

![三种情况：分派、暂停、接手](./figures/context-triage.svg)

## 第一条：先把占用移出主线程

`guard-the-context-window` 的判断很直接：**批量工作交给 subagent，主线程只留摘要。**

典型可移出的东西：

- 读一份巨大的 trace、大 log、整个目录
- 扫一遍几十个文件找同一种模式
- 一次 fan-out 里的子任务规划

移出之后主线程留下的是**摘要和指针**，不是原文。这也是为什么派 subagent 要给文件指针而不是内联内容——内联等于把占用又搬回来了。

源码：[`principle-guard-the-context-window`](../../skills/principle-guard-the-context-window/SKILL.md)、[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)。

## 第二条：真停的时候，停干净

`Pause safely` 的要求具体到能照着做：

1. **在安全的边界停。** 做完当前原子步骤，或从它退出。不启动新工作，取消嵌套的 subagent。
2. **不为暂停做不可逆动作。** 不开 PR、不推送（除非之前就已经推过）。
3. **未提交的改动做成一个 `wip:` 提交。** 不是丢掉，也不是留在工作区。
4. **在上下文之外写恢复说明。** 因为上下文本身会消失。

第 4 条是关键：**恢复说明必须写在会被保留的地方**，不是写在这轮对话里。写在这轮对话里，等于没写。

源码：[`playbooks/pause-safely.md`](../../skills/poteto-mode/playbooks/pause-safely.md)。

## 第三条：接上时先重建状态

`Session pickup` 不是"接着聊"，是**重建操作状态**：

1. 定位并读原轨迹（transcript、cloud agent URL 或已推送分支）。
2. 从轨迹里重建：做到哪一步、哪些已完成、哪些没做。
3. diff 已完成与待办。
4. 路由到对应的 playbook 继续。

有一条明确的禁令：**不要重做已经完成的工作**。这在接管别人的工作时尤其容易犯——你读不到他的判断过程，于是倾向于把每一步都自己再走一遍。

注意 `recall` 不干这个：它重建的是**你自己的**上下文，不是接手别人的在途工作。

源码：[`playbooks/session-pickup.md`](../../skills/poteto-mode/playbooks/session-pickup.md)、[`skills/recall/SKILL.md`](../../skills/recall/SKILL.md)。

## 一个容易踩的坑

**"继续"不是暂停的反义词，它是暂停的禁止令。**

源码列举了会阻止暂停的说法："keep going"、"going to bed, keep going"、"don't stop"。这些句子看起来像在描述状态（我要去睡了），实际是在给授权（别停，继续跑）。

所以如果你真的想让它停下来留个检查点，要说的是"暂停"或"停在这里"，而不是"我要走了"。

源码：[`playbooks/pause-safely.md`](../../skills/poteto-mode/playbooks/pause-safely.md)。

## 代价

- **分派有读回成本。** 把大输出移出去，仍要读回摘要并判断它是否可信。
- **暂停要写恢复说明。** 这是额外工作，而且在赶时间时最容易被跳过。
- **`Session pickup` 依赖轨迹完整。** 没有 transcript、没有推送分支时，它只能重建出很粗的状态。
- **`wip:` 提交会进历史。** 需要后续 squash 或说明。

## 继续阅读

- [Subagent 与 brief](../../_digest/patterns/subagent-topology.md)：为什么分派要带完整 scope
- [11：什么时候派 subagent](../11_when-to-delegate/answer.md)：派与不派的判据
- [当前行为的源码](../../skills/poteto-mode/playbooks/pause-safely.md)
