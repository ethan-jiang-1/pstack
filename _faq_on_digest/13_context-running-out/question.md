# 跑到一半上下文快满了，停下来还是硬撑？

> [FAQ 首页](../README.md) · [直接回答](./answer.md)

## 问题要解决什么

长任务跑到中段，上下文被大输出、长文件、几十轮工具调用塞满。这时候有三个选择：继续硬撑、主动停一次、或者换一个 agent 接上。选错了要么中途失忆，要么留下一堆没法恢复的半成品。

这个问题讨论**这三种情况怎么分、各自该做什么**。

## 不在本问题范围内

- 多天、几十个 subagent 的 program 怎么编排：见 [`orchestrate`](../../skills/poteto-mode/playbooks/orchestrate.md)。
- 全自动运行能授权到哪：见 [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)。
- 并行时怎么防止互相污染：见 [`principle-separate-before-serializing-shared-state`](../../skills/principle-separate-before-serializing-shared-state/SKILL.md)。
