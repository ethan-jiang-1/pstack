# pstack 最擅长的七个局面

> [FAQ 17](./answer.md) · [问题原文](./question.md) · [FAQ 首页](../README.md)

## 这组页面回答什么

pstack 的文档里没有采用率数据；我读到的材料里，也没有一份独立研究能回答"别人到底用它解决了什么"。这组页面不是用户调查，而是**从它的 gate 反推**：每个局面都给出源码里的机制、没有它时的失败方式、一个具体走法，以及它救到的人。

一句话：pstack 不卖"更会写代码"，它卖的是**让一种特定的失败在合并之前变得可见，而且无法静默跳过**。

## 七个局面

| 编号 | 擅长的事 | 一句话 | 你什么时候需要 |
|---|---|---|---|
| [01](./strength-01-verified-landing.md) | 只落地连续通过的那一段 | 中间缺一个 verdict，上面再绿也不能先合 | 你在合 PR 栈 / merge train |
| [02](./strength-02-visible-omission.md) | 省略要留痕 | 不做的步骤留在 todo 里，写清为什么 | 复现不了、但不想偷偷跳过 |
| [03](./strength-03-independent-verdict.md) | 完成不由作者自证 | 只有没写这份代码的人跑过才算 | 你的"完成"靠作者和绿 CI |
| [04](./strength-04-parallel-ownership.md) | 并行先分所有权 | 一个 writer 一个 worktree，一个 stacker 改拓扑 | 同时跑多个 agent |
| [05](./strength-05-safe-autonomy.md) | 授权不覆盖不可逆写入 | grant 改变要不要问，不改变什么不能做 | 跑 overnight / 队列 |
| [06](./strength-06-environment-hardening.md) | 把重复错误变成会失败的检查 | 在能生效的最高层修，并证明它真的会红 | 同一句 review comment 反复出现 |
| [07](./strength-07-auditable-trail.md) | 长任务留下可审计的轨迹 | 一行一个决定，证据是指针 | 离开后要复查长任务 |

## 共同模式

七个局面都不是"模型更聪明"，而是**把判断从执行者手里拿走一部分，交给一个不会替它说话的东西**：

- 栈的落地由连续 verdict 决定，不由"都绿"决定。
- 省略由 `skip: <reason>` 决定，不由沉默决定。
- 完成由非作者 verifier 决定，不由作者自证决定。
- 并行由所有权 + ledger 决定，不由 agent 自报决定。
- 授权由不可逆门决定，不由 grant 的措辞决定。
- 环境由会失败的检查决定，不由再写一条规则决定。
- 长任务由可审计的 trail 决定，不由总结决定。

## 怎么读

按顺序读，也可以只读你中的那一条。每条都独立成页，配一张图；页面顶部有上一个 / 下一个。

## 它不擅长的

- 需求没想清、做完总不是用户要的：pstack 没有一套需求访谈，见 [17](./answer.md) 与 grill-me。
- 小、可逆、单文件的改动：任何重流程都像仪式，见 [15](../15_is-it-over-engineered/answer.md)。
- 跨 harness、极轻、自己掌控流程：pstack 是 Cursor 原生。
- 数据边界与 cloud verifier：见 [18](../18_data-and-privacy/answer.md)。

## 继续阅读

- [什么时候 pstack 才开始划算](./when-it-pays.md)：五个信号、五个不适合、两周试用
- [FAQ 17：和 SpecKit / OpenSpec / grill-me 比](./answer.md)
- [同类做法](../../_digest/landscape/alternatives.md)：带来源强度的对比图景
