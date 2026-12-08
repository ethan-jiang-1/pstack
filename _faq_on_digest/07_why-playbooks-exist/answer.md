# 行，但你会丢掉顺序、省略的可归责性和交付面

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [为什么会有 playbook 这个类别](../../_digest/playbooks/why-playbooks.md)

## 直接回答

可以不跑 mode，直接让 agent 办事。丢掉的是三样东西：**顺序**（先做什么）、**省略的可归责性**（没做的那一步去哪了）、**交付面**（做完该说什么形状）。playbook 不是给 agent 补知识，它固化的是纪律——而纪律恰恰是模型最容易省掉的部分。

一句话：**它不让你做得更好，它让你漏得可见。**

## 直接做会怎样

三个具体的失效，都能在源码的 gate 里找到对治：

| 失效 | 长什么样 | playbook 怎么对治 |
|---|---|---|
| **顺序颠倒** | 先写修复，再想怎么复现；于是永远不知道修的是不是那个 bug | `bug-fix` 把"先在该表面上自己复现"排在规划修复之前，且失败复现排在修复提交之前 |
| **停止条件缺位** | `build` 通过、测试绿了，就宣布做完 | `prove-it-works` 要求跑真实产物；`shipping` 要求非作者 verifier 给 `PASS` 或 `PASS+NOTES` |
| **责任扩散** | 每一步都做了，没人对结果负责 | `You own …` 一行把结果钉在一个人身上 |

这三件事都不是"知不知道"的问题。模型知道该先复现，也知道 CI 绿不等于验证过——它仍然会省掉，因为省掉之后看起来一样能交付。**知识拦不住这个，协议才拦得住。**

## 它换来的三样东西

一份符合骨架的 playbook 提供三件事，各自对应上面一种失效：

- **`You own` 定义责任。** 不是摘要，是责任声明。
- **步骤里的 gate 定义顺序与失败出口。** 每一项都写"做到什么算过、过不了往哪走"。
- **`Reply` 定义交付面。** 交付不是"做完了"，是"按这个形状说清楚"。

还有第三样半——`skip: <reason>`。不做的步骤不能删掉，只能显式跳过并给理由。这让"没做"变成一个有作者的判断，而不是一段消失的历史。

## 什么时候确实不需要

- **单点任务。** 一个 `how`、一个 `unslop`、一次 `blast-radius`，直接调 skill 就行，不需要流程外壳。
- **纯知识问题。** 问"这个函数怎么工作"，答案是解释，不是交付。
- **任务太特殊，23 份都不像。** 这时不是硬选一份，而是让 `figure-it-out` 现场设计一份——它的质量要求和自带 playbook 一样，只是要付一次设计成本。

判断标准不是"这件事重不重要"，而是"**这件事有没有一个能被检查的完成条件**"。有，就值得走流程；没有，先把它问清楚。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)、[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)。

## 代价

用 playbook 不是免费的，这些代价是真的：

- **23 份要选。** 而且 `babysit` / `shipping`、`autopilot-full` / `autopilot-stack` 这几对必须读描述才分得对，选错往往到流程中段才暴露。
- **"逐字复制进 todo"没有机械校验。** 靠执行者自觉，没有脚本比对。
- **骨架不统一。** 三个例外（`worktree-cleanup`、`babysit`、`opening-a-pr`）要单独认。
- **会显得笨重。** 复制一份长协议进 todo，比"直接干"啰嗦得多；这笔啰嗦是买上面那三样东西的价钱。

## 继续阅读

- [为什么会有 playbook 这个类别](../../_digest/playbooks/why-playbooks.md)：`skip` 为什么是这套设计里最深的一步、23 份为什么按证据而不是按领域切
- [一份 playbook 的解剖](../../_digest/playbooks/anatomy.md)：骨架、三个例外、阅读顺序
- [playbook 索引](../../_digest/playbooks/README.md)：按处境找，以及几对容易混的怎么分
- [当前行为的源码](../../skills/poteto-mode/SKILL.md#playbooks)
