# playbook：把顺序做成协议

pstack 有 54 个 skill，却只有 23 个 playbook，而且这 23 个被单独放在一个目录、单列一节、由 `poteto-mode` 专门匹配。为什么"技能"之外还要多出"流程"这一个类别？

答案不是"方便组织文档"。playbook 存在，是因为 **agent 的瓶颈从来不是不会做，而是顺序错、以及过早宣布做完。** 这个类别是把稀缺资源——顺序和停止条件——从每次运行的即兴判断里拿出来，固化成可复制的协议。

## 两类东西的分工

| | skill | playbook |
|---|---|---|
| 回答 | 这件事怎么做好 | 先做什么、什么算做完 |
| 单位 | 一种能力（`how`、`audit`、`tdd`） | 一条带门的路径 |
| 数量 | 54 | 23 |
| 复用方式 | 被步骤点名后加载 | 整份复制进 todo |

数量比本身就是论证：**能力多、流程少。** 一条流程可以调用任意多种能力，而一种能力无法自己长出一条流程。所以流程的复用面更宽，值得被单独命名、单独版本化。

这也解释了为什么步骤里写的是"用 `how` 做 X"而不是把 `how` 的内容抄进来。playbook 固定顺序，skill 提供方法；两者混合，就既没有可读的顺序，也没有可维护的方法。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)。

## 为什么瓶颈是顺序

看一份具体 playbook 的门，比看抽象论断更清楚。`bug-fix` 的第二步要求"存活的机制有运行时证据"，不是"想清楚了"；`shipping` 要求每个 PR 有一个没写这份代码的 verifier 给出 `PASS`，不是"CI 绿了"。这些都是**顺序上的约束**：不满足就不能进下一步。

一个只有能力的系统（比如"你很会调试"）在两种情况下会失守：

1. **顺序颠倒。** 先写修复再复现，于是永远不知道修的是不是那个 bug。所以 `bug-fix` 把"先在该表面上自己复现"放在规划修复之前，且把失败复现排在修复提交之前。
2. **停止条件缺位。** 只要有 `build` 通过就可以说完成。所以 `prove-it-works` 要求跑真实产物，`shipping` 要求非作者 verdict。

这两件事都不是知识问题，是**纪律问题**。知识可以用文档传递，纪律必须用协议约束。playbook 是 pstack 对"纪律怎么传给一个没有记忆的执行者"的回答。

源码：[`playbooks/bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md)、[`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`principle-prove-it-works`](../../skills/principle-prove-it-works/SKILL.md)。

## 一份 playbook 由三样东西构成

23 份里有 20 份是同一个骨架（例外见代价一节）：

```text
### <Title>

**You own <something>. <一句边界>.**

1. 步骤（带可检查条件与失败出口）
...
N. Run **Opening a PR**.   ← 只读或不再交付改动的流程以 Reply 结束，不执行这一步

**Reply:** 这次交付必须包含的文本形状。
```

三样东西各自解决一个问题：

- **`You own` 定义责任。** 不是摘要，是责任声明。agent 的默认失败是责任在步骤之间扩散——每一步都做了，没人负责结果。一行 `You own` 把结果钉在一个人身上。
- **步骤定义顺序与失败出口。** 每一步都写"做到什么算过、过不了往哪走"，而不是只写动作。
- **`Reply` 定义交付面。** 交付不是"做完了"，是"按这个形状说清楚"。

三者缺一，playbook 就退化成一份提示词建议。这也是为什么它值得单独成一个类别：**只有同时具备责任、顺序、交付面三者的文本，才真的能约束执行。**

源码：[`playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md)（`You own` + 步骤 + `Reply` 的典型形态）。

## `skip` 是这个设计里最深的一步

源码的原话是：不做的步骤留在 todo 里，写一行 `skip: <reason>`。

这一条比它看起来重要得多。绝大多数流程文档无法表达"跳过"：步骤要么在，要么被删掉。删掉之后，**遗漏就变成不可见**——没人知道它曾经存在，也没人知道为什么没做。

`skip: <reason>` 把遗漏变成一个有作者的判断：

- 步骤不能被静默删除，只能被显式跳过；
- 跳过必须给出理由，所以"懒得做"和"这里不需要"会被迫分开；
- 事后复盘读 todo 就能看出哪一步被放弃了、当时怎么想的。

这是**对"可归责的省略"的设计**。它承认了一个事实：真实的工程从来不是把清单全做完，而是有理由地不做一部分。系统要么给这件事一个表达方式，要么就只能假装它没发生。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)（"A step you choose not to do stays in the list with a one-line `skip: <reason>`"）。

## 23 份的切法不是按领域

最容易误读的地方：这 23 份不是按技术领域分的（前端 / 后端 / 数据），而是按**认知处境**分——你现在知道什么，缺什么。

| 你现在的处境 | 缺的东西 | 对应 playbook |
|---|---|---|
| 不知道系统怎么运转 | 解释 | Investigation |
| 知道有缺陷，不知道原因 | 机制 | Bug fix |
| 知道变慢了，有数字 | 因果 | Perf issue |
| 有一个指标，要持续逼近 | 方向 | Hillclimb |
| 只有活体症状 | 归约 | Runtime forensics |
| 只有捕获的 profile | 符号化 | Trace forensics |

这解释了为什么会有两份 forensics、两份 inspection：它们的区别不在主题，而在**什么样的证据能结案**。Runtime forensics 有活体可以注入 instrumentation，Trace forensics 只有一份 artifact 可以查；Investigation 交付带引用的答案，Bug fix 交付运行时证据。

所以判断该用哪份 playbook，问的不是"我在做什么方向"，而是"**什么东西一旦拿到，这件事就算完了**"。这个问题答对了，playbook 基本就定了；答错了，后面每一步都会歪。

源码：[`playbooks/runtime-forensics.md`](../../skills/poteto-mode/playbooks/runtime-forensics.md)、[`playbooks/trace-forensics.md`](../../skills/poteto-mode/playbooks/trace-forensics.md)（两份 forensics 的分界是证据形态，不是症状）。

## `figure-it-out` 证明这是一份缓存

如果 23 份是完整分类学，那"没有合适的 playbook"就意味着系统失灵。但源码写得很明确：没有自带的 playbook 覆盖时，走 `figure-it-out`，它**现场设计一份定制的、严格的 playbook**。

这个逃生口的存在改变了 23 份的性质：它们不是对工作的穷举，而是**一份已经解决过的题型缓存**。命中就省一次设计，没命中就现设计一份——两条路的质量要求相同，只是成本不同。

一个只有固定菜单、没有出口的系统会变成笼子：遇到菜单外的任务，执行者要么硬塞进最像的那一项，要么自己发明流程且无人约束。pstack 把出口做成了一个 skill，于是"菜单外"也是一个被设计过的状态。

源码：[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)、[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)。

## 逐字复制：协议为什么抵抗转述

`poteto-mode` 要求把步骤**逐字**复制进 todo，不概括。这不是排版偏好。

看一个例子。`bug-fix` 的原句是 "Reproduce it yourself on the matching surface"。概括成"先复现"之后，两样东西没了：**责任主体**（yourself）和**表面约束**（on the matching surface）。剩下四个字仍然像一个正确建议，但它已经不再约束任何行为——谁来复现都行，在哪个表面上复现都行。

自然语言的压缩会稳定地销毁承诺。凡是"谁做、在哪做、做到什么程度"这类约束，都活不过一次转述。所以这份协议抵抗压缩：宁可复制得笨重，也不让约束在传递中蒸发。

这也带来一个真实的代价：没有脚本比对 todo 与 playbook，"逐字"完全靠执行者遵守。见下面的代价一节。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)（"Copy its steps in verbatim"）、[`playbooks/bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md)。

## 代价

- **23 个标题不是 23 个显而易见的区别。** `babysit` 与 `shipping`、`autonomous-run` 与 `orchestrate`、`autopilot-full` 与 `autopilot-stack` 都要读描述才分得对。
- **选错会放大。** 长流程里选错一份，代价远大于一次普通回答选错，而且往往到中段才发现。
- **"逐字复制"没有机械校验。** 靠执行者遵守，没有脚本比对 todo 与 playbook 文本。
- **缺工具时的 fallback 要自己补。** 缺 `deslop`、`control-cli`、`control-ui` 时按 Harness 一节替代，而不是假设它们都在。
- **骨架不统一。** 21 份有 `You own`、21 份有 `Reply`，例外是 `worktree-cleanup`（无 `You own`）、`babysit`（无 `Reply`）与 `opening-a-pr`（共享收尾片段，两者都没有）。读的时候要认得出哪些是片段、哪些是完整协议。

## 关键洞察

1. **能力不缺，纪律才缺。** 一个知道所有技能的执行者仍然会顺序颠倒、过早收工；playbook 约束的正是这两件事。
2. **`skip: <reason>` 是对省略的设计。** 它让"没做"变成一个可归责、可复盘的判断，而不是一段消失的历史。
3. **分类轴是证据，不是领域。** 该用哪份 playbook，取决于什么证据能结案，不取决于你在做哪个方向。
4. **`figure-it-out` 说明这 23 份是缓存。** 有出口的菜单才是协议，没出口的菜单只是笼子。
5. **协议必须抵抗转述。** 约束活不过概括，所以宁可逐字复制。
