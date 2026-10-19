# 什么时候该派 subagent，派了跑偏怎么办？

> [FAQ 首页](../README.md) · [直接回答](./answer.md)

## 问题要解决什么

派 subagent 看起来总是划算：并行、省上下文、便宜模型能干粗活。但实际经常是：派出去三小时，回来一个方向不对的成果，你连它做了什么都要重新读一遍。

这个问题讨论**两个决定**：什么时候值得派，以及派出去之后怎么保证收得回来。

## 不在本问题范围内

- 多个 agent 跑多天的 program 怎么编排：见 [`orchestrate`](../../skills/poteto-mode/playbooks/orchestrate.md)。
- 模型怎么选、role line 怎么配：见 [04：模型与预算](../04_model-panel-and-budget/answer.md)。
- 为什么这整套设计要这样拆：见 [Subagent 与 brief](../../_digest/patterns/subagent-topology.md)。
