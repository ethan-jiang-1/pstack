# 什么时候 pstack 才开始划算

> [FAQ 17](./answer.md) · [七个局面](./strength-00-index.md) · [FAQ 首页](../README.md)

## 先说清楚

没有采用率数据，也没有一份独立研究能回答"别人用它到底解决了什么"。这一页给的是**从机制反推的适用信号**，加一个两周就能做完的试用方案。它不替你决定，只帮你避免"为了用而用"。

一句话：pstack 卖的不是"更会写代码"，是**"完成"和"落地"之间的信任**。当这段信任很贵时，它才划算。

## 五个信号

| 信号 | 你看到的样子 | pstack 的哪一段 | 代价 |
|---|---|---|---|
| **你在合栈 / merge train** | 每个 PR 都绿，但中间一个没验；rebase 后不知道旧结论还算不算 | 连续 verdict + patch-id | 每个 PR 一个 verifier |
| **"完成"靠作者自证** | 作者说"我测过了"，CI 绿，bot approve；没人像用户一样跑过 | 非作者 verdict + 真实表面 | 多一个 agent / 人的时间 |
| **同一类 review comment 反复出现** | 第三次说"不要加吞掉配置的 fallback" | `correct` 的阶梯 + `reflect` 的批准门 | 一次环境改造 |
| **同时跑多个 agent** | 文件互相踩、栈拓扑打架、自报 done 但没证据 | one writer + 单 stacker + ledger | 前期搭 brief / store |
| **长任务、离开后要复查** | 交回一段总结，你说不清它跳过了什么 | decision trail + transcript 审计 | 每步留证据的成本 |

五个里中两个以上，pstack 就值得试；一个都不中，它大概率只是仪式。

## 五个不适合

| 不适合 | 为什么 | 更合适的 |
|---|---|---|
| **小、可逆、单文件** | 验证成本高于改动本身；任何重流程都像大锤 | 直接单 skill 或 plan mode，见 [15](../15_is-it-over-engineered/answer.md) |
| **需求没想清** | pstack 没有一套需求访谈；它假设意图能压进 prompt / brief（产品 / operator 岔口仍会问） | grill-me、SpecKit、OpenSpec，见 [17](./answer.md) |
| **没有 control surface / 测试路径** | 真实表面跑不了，verdict 只能退化成读代码 | 先建验证路径，见 [09](../09_when-is-it-actually-done/answer.md) |
| **必须跨 harness / 极轻** | pstack 主路径是 Cursor 原生，换 harness 要付映射成本 | Matt 的 skills、Superpowers、SpecKit / OpenSpec |
| **没人愿意做独立 verifier** | 作者自己验，gate 只是名义上的 | 先把"谁有权说通过"定下来，再谈工具 |

最后一条最容易被忽略：pstack 不能凭空制造独立性。如果团队里没有人、也没有第二个 agent 愿意做 verifier，它会跑得很完整，但证据强度是假的。

## 两周试用

不要一上来装完整 mode。用最小组合跑两周，再决定。

### 第一周：一个 bug fix

- 挑一个**有真实复现路径**的 bug，最好是你最近返工过的那类。
- 只走 `bug-fix`，不跑完整 mode；需要时用 `tdd`，测试路径不便宜就写 `skip: <reason>`。
- 落地前找一个**没写这份代码**的人或 agent，按 `shipping` 第 1 步跑一遍，给 `PASS` / `PASS+NOTES` / `FAIL`。
- 记录：总耗时、review 轮次、verifier 抓到的问题数、有没有返工。

### 第二周：一个 2–3 段栈

- 用 `shipping` 走一次栈：从最低未合并 PR 开始，记录停止点、patch-id 复核次数、有没有"上面绿但不能合"的情况。
- 长任务加一份 `decisions.tsv`，交回前按 `show-me-your-work` 审计一次。
- 记录：栈落地耗时、被挡住的 PR 数、合并后一周内有没有逃逸缺陷。

### 看哪几个数

| 指标 | 怎么算 | 期望 |
|---|---|---|
| **verifier 抓到的问题** | 非作者 verifier 给出 `FAIL` 或 `PASS+NOTES` 的次数 | 至少一次真实问题，否则 gate 可能只是形式 |
| **review 轮次** | 每个 PR 从开出到 merge 的 review 轮数 | 不高于你现在的水平；如果更高，看是不是 brief 太差 |
| **verdict 覆盖** | 落地 PR 中有非作者 verdict 的比例 | 目标 100%；做不到就说明"谁说了算"没定 |
| **逃逸缺陷** | merge 后一周内发现的、本可在真实表面抓到的问题 | 应该下降；不降就说明验证没打在真实路径上 |
| **时间成本** | 端到端耗时、token、verifier 等待时间 | 允许变慢；但要能说出慢在哪、买到了什么 |

### 决策规则

- **抓到真问题、信任变高、成本可解释** → 扩到一个 playbook 或一条栈，不要直接全量。
- **没抓到问题、时间翻倍、review 更累** → 停。这说明你的瓶颈不在"落地信任"，见 [15](../15_is-it-over-engineered/answer.md)。
- **抓到问题但成本失控** → 先砍证据层，保留"非作者验收"这一条；它是最便宜、收益最高的一件。

## 三类人最容易被救到

1. **一个人做高风险改动的开发者。** 没有第二个 reviewer，最容易把"我测过了"当成完成；一个独立 verifier 就能补上最大的洞。
2. **带 PR 栈 / merge train 的 tech lead。** 真正的痛不是写代码，是"中间那段没验，上面全被挡住"，以及 rebase 后旧结论失效。
3. **反复 review 同一类问题、同时带多个 agent 的团队。** 规则写了没人执行，agent 抄最近的例子；`correct` / `reflect` 比再写一条 AGENTS.md 有用。

反过来，如果你在做需求探索、改文案、或只是想让 agent 快点写一个小脚本，pstack 的增量很可能是负的。

## 一句话

**当"错了也能自己发现、也能撤回来"成立时，别用 pstack；当"错了会被合进去、而且没人说得清谁验过"时，它才开始值钱。**

## 继续阅读

- [七个具体局面](./strength-00-index.md)：每个机制救到的具体场景
- [FAQ 17](./answer.md)：和 SpecKit / OpenSpec / grill-me 的分层
- [15：是不是过度设计](../15_is-it-over-engineered/answer.md)：按风险缩放的退出条件
- [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)：授权到哪一步
