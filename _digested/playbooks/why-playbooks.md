# 为什么会有 playbook 这个类别

pstack 有 60 个 skill，却只有 22 个 playbook，而且这 22 个被单独放在一个目录、单列一节、由 `poteto-mode` 专门匹配。为什么"技能"之外还要多出"流程"这一个类别？

答案不是"方便组织文档"。playbook 存在，是因为 **agent 的瓶颈从来不是不会做，而是顺序错、以及过早宣布做完。** 这个类别是把稀缺资源——顺序和停止条件——从每次运行的即兴判断里拿出来，固化成可复制的协议。

## 两类东西的分工

![skill 与 playbook 的分工](../figures/skill-vs-playbook.svg)

> **读图判断：** 60 个 skill 是扳手，22 份 playbook 是铁轨——“干得扎实”和“顺序别乱”必须拆成两层，否则每换一个模型就会漏一次步骤。

| | skill | playbook |
|---|---|---|
| 回答 | 这件事怎么做好 | 先做什么、什么算做完 |
| 单位 | 一种能力或判断词汇（`how`、`tdd`、`principle-*`） | 一条带门的路径 |
| 数量 | 60（36 项能力 + 24 条 principle） | 22 |
| 复用方式 | 被步骤或人按名加载 | 整份逐字复制进 todo |

数量比本身就是论证：**能力多、流程少。** 一条流程可以调用任意多种能力，而一种能力无法自己长出一条流程。所以流程的复用面更宽，值得被单独命名、单独维护。

这也解释了为什么步骤里写的是"用 `how` 做 X"而不是把 `how` 的内容抄进来。playbook 固定顺序，skill 提供方法；两者混合，就既没有可读的顺序，也没有可维护的方法。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)。

## 为什么瓶颈是顺序

看一份具体 playbook 的门，比看抽象论断更清楚。`bug-fix` 的第二步要求"存活的机制有运行时证据"，不是"想清楚了"；`shipping` 要求每个 PR 有一个没写这份代码的 verifier 给出 `PASS`，不是"CI 绿了"。这些都是**顺序上的约束**：不满足就不能进下一步。

一个只有能力的系统（比如"你很会调试"）在两种情况下会失守：

1. **顺序颠倒。** 先写修复再复现，于是永远不知道修的是不是那个 bug。所以 `bug-fix` 把"先在匹配表面上自己复现"放在规划修复之前，且把失败复现排在修复提交之前。
2. **停止条件缺位。** 只要 `build` 通过就可以说完成。所以 `prove-it-works` 要求跑真实产物，`shipping` 要求非作者 verdict。

这两件事都不是知识问题，是**纪律问题**。知识可以用文档传递，纪律必须用协议约束。playbook 是 pstack 对"纪律怎么传给一个没有记忆的执行者"的回答。

源码：[`playbooks/bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md)、[`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`principle-prove-it-works`](../../skills/principle-prove-it-works/SKILL.md)。

## 从"可归责跳过"到"收紧逃生口"（0.15.51 的关键演化）

早期版本的 `poteto-mode` 曾允许把不做的步骤留在 todo 里并写 `skip: <reason>`。但 **0.15.51 的源码已经移除了通用跳过口**：

- `poteto-mode/SKILL.md` 的 Playbooks 节只要求把匹配到的 playbook 步骤逐字复制进 todo，不再提供通用 `skip` 语法；
- `feature.md` 第 4 步（委派实现）甚至明文堵死：**`Mandatory: no skip-with-reason escape, and Laziness Protocol does not override it (the gain is review separation, not lines saved).`**
- 唯一保留占位标记的位置是若干 playbook 中的 `n/a: <reason>`：比如 `feature.md` 第 3 步的四个 throughput checkpoint（单文件无并行等维度不适用时不删项而是写 `n/a: <reason>`），以及 `investigation.md`、`runtime-forensics.md`、`trace-forensics.md` 里的只读 `throughput checkpoint: n/a, read-only ...`。

这个收紧极具启发意义：给 Agent 一个“只要编出一句合理理由就能跳过关键门”的通用逃生口，它很快就会学会为偷懒写出极其通顺的理由。**宁可在个别结构维度留 `n/a`，也不在核心隔离门上留通用跳过口。**

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)、[`playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md)。

## 22 份的切法不是按领域

最容易误读的地方：这 22 份不是按技术领域分的（前端 / 后端 / 数据），而是按**认知处境与结案证据**分——你现在知道什么，缺什么。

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

源码：[`playbooks/runtime-forensics.md`](../../skills/poteto-mode/playbooks/runtime-forensics.md)、[`playbooks/trace-forensics.md`](../../skills/poteto-mode/playbooks/trace-forensics.md)。

## `figure-it-out` 证明这是一份缓存

如果 22 份是完整分类学，那"没有合适的 playbook"就意味着系统失灵。但源码写得很明确：跨切面大改、无人值守长任务、或没有自带 playbook 覆盖时，走 `figure-it-out`，它**现场设计一份一次性、可审计的 playbook**。

这个逃生口的存在改变了 22 份的性质：它们不是对工作的穷举，而是**一份已经解决过的题型缓存**。命中就省一次设计，没命中就现设计一份——两条路的质量要求相同，只是成本不同。

一个只有固定菜单、没有出口的系统会变成笼子：遇到菜单外的任务，执行者要么硬塞进最像的那一项，要么自己发明流程且无人约束。pstack 把出口做成了一个 skill，于是"菜单外"也是一个被设计过的状态。

源码：[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)、[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)。

## 逐字复制：协议为什么抵抗转述

`poteto-mode` 要求把步骤**逐字**复制进 todo，不概括。这不是排版偏好。

看一个例子。`bug-fix` 的原句是 `"Reproduce it yourself on the matching surface"`。概括成"先复现"之后，两样东西没了：**责任主体**（yourself）和**表面约束**（on the matching surface）。剩下三个字仍然像一个正确建议，但它已经不再约束任何行为——谁来复现都行，在哪个表面上复现都行。

自然语言的压缩会稳定地销毁承诺。凡是"谁做、在哪做、做到什么程度"这类约束，都活不过一次转述。所以这份协议抵抗压缩：宁可复制得笨重，也不让约束在传递中蒸发。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)、[`playbooks/bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md)。

## 一个反直觉的推论

如果上面这段成立，那么**读进更多 playbook，不等于执行得更好**。22 份一起读，得到的是一张菜单；真正起作用的是当下被选中的那**一份**的细节——它的门、它的失败出口、它的 Reply 形状。

这也解释了为什么 `poteto-mode` 的匹配是"选一份、复制它"，而不是"参考若干份、综合着做"。综合会把门稀释掉：两套门的交集往往是两边都不严格执行。

## 代价

- **22 个标题不是 22 个显而易见的区别。** `babysit` 与 `shipping`、`autopilot-full` 与 `autopilot-stack` 都要读描述才分得对。
- **选错会放大。** 长流程里选错一份，代价远大于一次普通回答选错，而且往往到中段才发现。
- **"逐字复制"没有机械校验。** 靠执行者遵守，没有脚本比对 todo 与 playbook 文本。
- **缺工具时的 fallback 要自己补。** 缺 `deslop`、`control-cli`、`control-ui` 时按 Harness 一节替代，而不是假设它们都在。
- **骨架不统一。** 22 份里有 18 份完整具备 `You own` + `Reply`，四个例外是 `worktree-cleanup`（无 `You own`）、`autopilot-stack`（无 `You own`，继承 `autopilot-full`）、`babysit`（无 `Reply`）与 `opening-a-pr`（共享收尾片段，两者都没有）。

## 关键洞察

1. **能力不缺，纪律才缺。** 一个知道所有技能的执行者仍然会顺序颠倒、过早收工；playbook 约束的正是这两件事。
2. **协议必须抵抗转述，并收紧借口逃生口。** 约束活不过概括，而通用跳过口容易被 Agent 用来为偷懒写通顺理由，因此 0.15.51 只在 `feature` 维度与只读 playbook 的 `throughput checkpoint` 保留 `n/a: <reason>`。
3. **分类轴是证据，不是领域。** 该用哪份 playbook，取决于什么证据能结案，不取决于你在做哪个方向。
4. **`figure-it-out` 说明这 22 份是缓存。** 有出口的菜单才是协议，没出口的菜单只是笼子。
5. **读得多不如选得对。** 综合多份会把门稀释掉，一份的门才是有效约束。
