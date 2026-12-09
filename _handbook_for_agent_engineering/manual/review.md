# 5 对抗与评审：interrogate、blast-radius、no-comments、babysit

> **一句话：** 让没写这份代码的人或模型来拆；只留跑得出来的发现；评审不等于合。

![四类评审对象与对应方法](../figures/05-review.svg)

## 背后的判断

作者检查的是"我想建的东西"，不是"实际建出来的东西"。同一家族的模型也会犯相似的错。所以评审要有独立性：不同的人、不同的模型、不同的运行。

评审也不是"再看一眼"。它要有范围、有判据、有产物；否则就会变成两种极端：挑无关紧要的刺，或者全部放行。

## 5.1 interrogate：只留跑得出来的发现

`interrogate` 把改动和意图交给对手，每个对手都试图用一次真实运行打破它。

范围默认是分支从 merge base 到工作区的 diff；用户点名时按用户的范围。意图用 `in-your-own-words` 从用户消息、commit 和 PR 描述里重建；意图不清时问人。

对手用 `generalPurpose` 派，每个在自己的 worktree 里跑。它们收到的 brief 是：打破这个改动，每条发现都要有一次真实运行的证据（失败的测试、复现脚本、显示错误行为的命令输出）；设计或计划就用原型或探针；风格、命名、结构、需要未来改动才成立的风险，不在范围内；没有发现是合法结果。

验证时重跑每条发现的命令，只有输出真的显示失败、并且失败破坏了意图，才留下；其余丢掉；同一根因的合并。

输出只有三节：

- **Intent**：复述的意图。
- **Findings**：每条被证实的发现，附命令、输出、怎么破坏意图、哪些对手发现。
- **Dropped**：每个对手丢掉了多少、为什么。

它不应用修改。读报告时，**Dropped 列表也要读**，你可以推翻它的判断。

源码：[`skills/interrogate/SKILL.md`](../../skills/interrogate/SKILL.md)。

## 5.2 blast-radius：一个小改动会不会炸到别处

`blast-radius` 针对"看起来很小"的改动。它找出让这个改动安全的那个关键事实，并且用跑代码来证明，不靠论证。

它适合你在放行前最后一个犹豫："这东西只改了一行，但会不会影响别的路径？"

产物不是一份风险清单，而是一条被跑出来的事实：为什么这个改动是安全的，或者为什么不安全。

源码：[`skills/blast-radius/SKILL.md`](../../skills/blast-radius/SKILL.md)。

## 5.3 no-comments：把注释噪音从 diff 里拿掉

`no-comments` 派 Comment Sicko 做只读审查，范围是这次改动。Comment Sicko 只报告，不改：

- 碰了哪些文件。
- 删了多少行注释。
- 哪些是 `MUST KILL`。
- 哪些跳过、为什么。

`no-comments` 复核它的报告和 diff，修掉接受的 flag，对声称的约束给出编码建议（类型、lint、测试），最后报告。Comment Sicko 自己不编辑文件。

源码：[`skills/no-comments/SKILL.md`](../../skills/no-comments/SKILL.md)；[`agents/comment-sicko.md`](../../agents/comment-sicko.md)。

## 5.4 形式验证与 statechart

有些 bug 不在任何人驱动的路径上：两个重试重叠、锁在写入中途过期、状态变更乱序到达。测试很少碰到这些情况。

`create-formal-verification-skill` 从代码里挑一个承诺：破坏了会伤到用户，测试又很少能到。它选最高伤害的目标，不选最好证的。问题决定工具：事件能不能乱序，适合模型检查器，TLA+ 是默认；代码对所有输入是否成立，适合直接在代码上跑的验证器。

它验证一个性质，并且先在故意破坏的代码上让这个性质失败。一个你从没见过失败的检查，证明不了什么。它写出一个项目内的 skill，记录覆盖的代码和最后一次匹配的 commit；合并或重构后，用 `maintain-formal-verification-skill` 更新并重跑。

`statechart` 把 TLA+ 模型或 Lean 4 证明画成 Mermaid：状态图、引理依赖图、证明树。行为或设计的 owner 不用读 TLA+，也能看到"你永远不该在离线时看到已同步"这条规则在哪被打破，以及最短的复现路径。

源码：[`skills/create-formal-verification-skill/SKILL.md`](../../skills/create-formal-verification-skill/SKILL.md)；[`skills/maintain-formal-verification-skill/SKILL.md`](../../skills/maintain-formal-verification-skill/SKILL.md)；[`skills/statechart/SKILL.md`](../../skills/statechart/SKILL.md)。

## 5.5 babysit：推到 merge-ready，不替你合

`babysit` 把 PR 或栈推到可合并。第一行先声明模式：

- `drive`：持续推进。
- `threads-only`：只处理评审线程。
- `check`：只看状态，不启动循环。

它按顺序处理阻塞：冲突，然后评审线程，然后 CI。它不 rebase、不 retarget、不 force-push；冲突或 base 过期会带着需要 rebase 的分支回来。评审线程要按代码核对：真发现就修，噪音就用证据驳回，并在线程里贴出反证。

它停在 merge-ready，从不合并，即使全绿。合并是另一个决定。

源码：[`skills/poteto-mode/playbooks/babysit.md`](../../skills/poteto-mode/playbooks/babysit.md)。

## 代价与边界

### 它不解决什么

- **评审不能代替需求判断。** 一个改动可以完全符合意图，但意图本身是错的。
- **评审有噪音。** bot 和人都可能提无关紧要的评论；每一条都要按代码判。
- **interrogate 不修。** 它只报告；修是另一个动作。
- **形式验证只覆盖模型或边界。** 通过的是模型，不是整个系统。
- **babysit 不合并。** 它把 PR 推到可合并，落地仍要 verdict 和 operator 的决定。
- **`no-comments` 不判断注释该不该存在。** 它删噪音、给约束找编码；产品性的注释仍要人看。

## 源码

- [`skills/interrogate/SKILL.md`](../../skills/interrogate/SKILL.md)
- [`skills/blast-radius/SKILL.md`](../../skills/blast-radius/SKILL.md)
- [`skills/no-comments/SKILL.md`](../../skills/no-comments/SKILL.md)
- [`skills/create-formal-verification-skill/SKILL.md`](../../skills/create-formal-verification-skill/SKILL.md)
- [`skills/poteto-mode/playbooks/babysit.md`](../../skills/poteto-mode/playbooks/babysit.md)
