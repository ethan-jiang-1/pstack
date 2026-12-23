# 05 切成可验证的单元

> 教程 05 · 上一页：[04 先画形状再写代码](./04-design.md) · 下一页：[06 把工作交出去](./06-delegate.md)

## 眼前的问题

批量归档看起来是一个功能，拆开却有很多块：选择、权限、归档接口、失败清单、刷新、已归档筛选。

一次全做完，最后只有一个"做完了"或"没做完"。中间有一块错了，你要从头找。

## 一句话判断

**把工作切成"每一步结束时都能被证明"的单元。一个 feature 先写四个 checkpoint；跨多个 PR 时写 multi-phase plan，一个 PR 一个 change，每个 PR 带自己的证据。**

![四个 checkpoint，把大工作切成可验证的单元](./figures/05-slice.svg)

## 四个 checkpoint

`feature` playbook 第 3 步要求先写四个 checkpoint。不适用的一项不删，写 `n/a: <reason>`：

| checkpoint | 回答什么 |
|---|---|
| **阻塞先行** | fan-out 之前必须先跑完什么门？ |
| **独立工作流** | 哪些文件、服务或层互不重叠，可以并行？共享写入要串行 |
| **共享可变状态** | 哪些状态会被多个 worker 写？先拆目标，只有真正的不变量才串行 |
| **最小安全分解** | 如果一个 worker 最好，为什么？ |

这四个问题不是项目管理。它们决定后面哪些事能并行、哪些必须先做、哪些会互相踩。

## 一个例子

批量归档可以切成三个单元：

1. **数据与接口**：`Selection`、`ArchiveResult`、权限检查、归档接口。
2. **界面**：选择、批量操作栏、确认、失败清单。
3. **列表状态**：默认列表移除、已归档筛选、刷新后保持。

每个单元结束时都能被证明：接口有请求和响应，界面有录屏，列表状态有行数变化。单元之间通过明确的形状连接，不靠"我记得那边改了什么"。

## 跨多个 PR 时

工作大到要跨多个 PR，用 `multi-phase-plan`：

- 一个 PR 是一个 change，带自己的证据。
- 每个 PR 写清：依赖什么、改哪些文件、建什么、你看到什么、怎么验证。
- 验证不是"测试通过"：unit、live、perf 三类都要跑；live 要驱动真实表面，perf 要先量 trunk 基线。
- plan 是交付物。执行要等 operator 明确说开始。

## 你现在能做什么

给你的任务写四个 checkpoint。如果只能写出一项，说明工作还没切好。

如果这件事要跨多个 PR，先写 plan，不要先写代码。plan 里每个 PR 的"怎么验证"必须能跑，不是一句"测试通过"。

## 源码

- [`skills/poteto-mode/playbooks/feature.md`](../../../skills/poteto-mode/playbooks/feature.md) 第 3 步
- [`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../../skills/poteto-mode/playbooks/multi-phase-plan.md)
- [`skills/principle-sequence-verifiable-units/SKILL.md`](../../../skills/principle-sequence-verifiable-units/SKILL.md)
