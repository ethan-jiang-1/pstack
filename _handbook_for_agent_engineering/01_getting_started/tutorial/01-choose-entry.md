# 01 选入口：用 mode，还是直接调一个 skill

> 教程 01 · 上一页：[00 先把"什么算对"说清楚](./00-start-here.md) · 下一页：[02 把顺序摆出来](./02-order.md)

## 眼前的问题

prompt 写好了。现在有两个入口：

```text
/poteto-mode 导出的 CSV 从昨天开始丢最后一行……
```

或者直接：

```text
/tdd 先写一个会失败的测试，再修导出丢行。
```

选错入口不会让任务失败，但会让你多付一层不需要的成本，或者少掉一道需要的门。

## 一句话判断

**有多步顺序、有验证门、有交付收口，用 `/poteto-mode`。只做一个动作、结果形状已经清楚，直接调那个 skill。拿不准就用 mode。**

![有顺序走 mode，没顺序直接调 skill](./figures/01-entry.svg)

## mode 到底做了什么

`poteto-mode` 不负责把模型变聪明。它做三件事：

1. **选路。** 读请求，从 playbook 里匹配一个。
2. **外化顺序。** 把该 playbook 的步骤原样复制进 todo，再写任务特有的 todo。
3. **按步骤路由。** 步骤需要 `how`、`architect`、`tdd` 时，再调用对应 skill。

它买的是开工前就能看见路线，以及每一步有人负责。它不买"更会写代码"。

## 什么时候直接调 skill

只做一个动作、结果形状已经清楚时：

| 你想做的事 | 直接调 |
|---|---|
| 只想知道一个子系统怎么运作 | `how` |
| 只想追一段设计动机 | `why` |
| 只想让一个 PR 被不同模型拆一遍 | `interrogate` |
| 只想先写一个失败测试再修 | `tdd` |
| 只想把一段英文改成不油的版本 | `unslop` |
| 只想把 PR 正文写清楚 | `technical-writing` |

这些不需要外层编排。套上 mode 只是多一层固定成本。

## 拿不准为什么用 mode

因为 mode 在开工前就把流程外化：先把匹配到的 playbook 步骤复制进 todo，然后才写任务特有的 todo。你可以在任务真正展开前就判断"这不对"，然后打断或换 playbook。

直接调单 skill 时，顺序错了往往要到结果出来才发现。

## 成本

- **token。** 一次 mode 运行可能派多个 subagent，远高于一次单 skill 调用。
- **缺 skill 或 harness 缺工具。** mode 的步骤会点名很多 skill；只装一部分时可能走到不存在的 skill。
- **选择风险。** mode 先把请求匹配成 playbook 再开工，不在开头做一轮需求澄清。

这三项都可接受时，mode 的收益是稳定：同样的任务每次都走同一条有门的路径。

## 你现在能做什么

看你的 prompt：如果里面有多步顺序、验证门或交付收口，用 `/poteto-mode`。如果你能一句话说出"只做哪一个动作"，直接调那个 skill。

说不清要用哪个单 skill，就用 mode。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Playbooks 一节
- [`docs/guide/02-poteto-mode.md`](../../../docs/guide/02-poteto-mode.md)
