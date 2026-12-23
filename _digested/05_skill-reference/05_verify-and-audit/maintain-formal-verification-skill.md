# `maintain-formal-verification-skill`

> 源码：[`skills/maintain-formal-verification-skill/SKILL.md`](../../../skills/maintain-formal-verification-skill/SKILL.md)
> 调用：**U**（user-invoked，只有人能触发）
> 索引：[技能索引](../README.md) · [形式验证 skill 的生成](./create-formal-verification-skill.md)

## 一句话

当代码变了而验证没变时，检查可能继续通过却描述已经不存在的代码；这个 skill 找出覆盖代码里的每一次改动、按当前代码更新模型与 harness、重跑，并把每个失败判定为验证漂移或代码 bug。

## 它解决什么

形式检查证明的是"它所描述的东西"的属性。代码改变、验证不跟着改，检查就可能继续通过——源码把这种通过点名为最危险的情况，"because it looks like a proof"（[源码开头](../../../skills/maintain-formal-verification-skill/SKILL.md#maintain-a-formal-verification-skill)）。

它补的是 `create` 管不到的时间段：项目本地 verify skill 只管 agent 使用它时做出的改动；merge、绕过 skill 的编辑、跨很多 commit 累积的漂移，都属于这里。适用对象是 [`/create-formal-verification-skill`](../../../skills/create-formal-verification-skill/SKILL.md) 生成的 verify skill，也包括任何针对命名代码跑 model checker、prover 或代码级 verifier 的项目本地 skill。

## 核心机制

### 1. 先定义四种 outcome

[Outcomes](../../../skills/maintain-formal-verification-skill/SKILL.md#outcomes) 在执行前固定了词汇，每个 check 只能落在其中之一：

- **in sync**：最后一次同步之后没有任何改动改变检查所描述的东西，且检查通过。
- **updated**：代码变了，验证现在描述新代码，且检查通过。
- **bug**：验证描述的是当前代码，而代码违反属性。这是关于代码的 finding，不是漂移。
- **blocked**：检查无法回到同步状态，或无法运行；必须说明确切原因。

一个 check 可以同时是 updated 和 bug：更新让验证重新描述代码，随后属性在新代码上失败。blocked 是正当 outcome，不是失败。

### 2. 编辑范围只有验证

[Edit scope](../../../skills/maintain-formal-verification-skill/SKILL.md#edit-scope)：只改 models、harnesses、property 文件和 verify skill 本身；run 期间绝不改产品代码，除非用户要求。属性在当前代码上失败时，不削弱属性或模型让它通过，而是报告。这条与 `create` 的 "findings stay findings" 是同一条约束，在维护阶段更容易被违反，因为"更新"天然带有让检查变绿的动机。

### 3. 六步 Pass

[Pass](../../../skills/maintain-formal-verification-skill/SKILL.md#pass) 把维护拆成可核对的动作：

1. **Find the checks。** verify skill 没有固定名字，按行为识别：跑 model checker、prover 或 verifier 对命名代码的项目 skill。读每个找到的或用户点名的，收集 property、覆盖代码、bounds 与 assumptions、运行命令、最后确认描述代码的 commit。没有 verify skill 就停下并指向 `create`；skill 没记录同步 commit 时，用最后修改验证文件的 commit，并说明用了它。
2. **Run it as it is。** 改任何东西之前先原样跑一次并记录结果。通过不说明代码正确，只说明旧描述仍然成立；失败可能是漂移也可能是 bug，在这一步不做判断。
3. **Read every change to covered code。** 从同步 commit 到当前 commit diff 覆盖文件，读每条 commit message；还要找移动过的代码（重命名、拆分、换文件仍算覆盖），以及触碰被检查状态的新代码（例如写同样字段的新函数）。每个改动归入四类：no effect（要对照 model 或 harness 判断，不是对照 commit message）；验证不再描述代码（一个不可分动作变成两个、分支增删、检查移动、新路径到达被守卫的状态、值域改变）；承诺被有意改变（doc comment、tests、changelog、commit message 之一提供证据，属性要改且必须引用证据）；承诺可能被破坏（代码变了，没有证据说承诺变了）。
4. **Update from the code, not from the result。** 让每个改动部分重新指向 reviewer 能打开的代码，代码里的一个不可分步骤在验证里仍是一步。更新要在重跑之前按代码写，不按"怎样才能通过"塑形。只有承诺被有意改变时才改 property，并写下旧措辞、新措辞与证据。bounds 除非改动使其错误否则保留；必须降低时在报告里说明。
5. **Rerun and judge each result。** 通过时，要意识到检查可能已经失去失败能力：按属性防的方式破坏新代码（删掉新检查、重排新步骤），确认它能抓住，再撤销。失败时，把 counterexample 逐步 replay 到真实代码：某一步在代码里不可能发生，说明验证错了，修验证并说清错在哪；每一步都可能发生，就是 bug，指出引入它的 commit，用代码自己的词讲反例，一句话说伤害。若便宜的 test 或 repro 能对真实代码显示这个 bug，把它作为证据放进报告，但不提交进产品代码。
6. **Update the verify skill。** 更新每项检查覆盖的代码、命令、bounds、assumptions 与同步 commit；同步 commit 设为你检查过的那个 commit。blocked 的检查不前移同步 commit，并在报告里说明。最后照 verify skill 走一遍，确认步骤仍然能跑。

### 4. 报告必须区分漂移与 bug

[Report](../../../skills/maintain-formal-verification-skill/SKILL.md#report) 要求对每个 check 给出：outcome 与读过的 commits；验证里改了什么、为什么（代码形状变了，或承诺被有意改变并附证据）；重跑结果，以及用来证明更新后仍能失败的那次破坏；每个 bug 的平实描述（按代码的词讲 counterexample、伤害、引入 commit）；仍然不覆盖什么，包括应该覆盖而未覆盖的新代码。必须直说哪些失败是验证漂移、哪些是代码 bug。更新前通过、更新后失败的检查，要说明旧的通过是建立在一份过期描述上。验证更新要单独成一个 change，与任何产品修复分开。

## 设计意图

- **把"通过"拆成两种含义。** "旧描述仍成立"与"代码正确"在源码里被明确分开；不拆开，维护就会把一次 stale pass 当成证据。
- **先跑再读 diff。** 原样运行给出基线，使后面的差异可以归因；先读 diff 再看结果，容易用更新后的理解解释旧状态。
- **从代码写更新，不从结果写更新。** 这是对抗"削弱属性直到 green"的操作化表述：写作顺序被安排在重跑之前。
- **每次更新都要重新证明能失败。** 否则"更新"可能只是把检查改成永远通过；源码把这个动作写成 pass 分支的必做项。
- **改 property 需要外部证据。** doc comment、tests、changelog、commit message 把"承诺变了"从执行者裁量变成可引用的判断。
- **验证更新单独成 change。** 它让改动可归属、可评审，也避免产品修复与验证调整混在一起，掩盖其中一个的意图。
- **blocked 被承认为正常结果。** 没有这一项，执行者会被迫在"通过"和"bug"之间猜一个。

## 依赖关系

- **上游**：[`/create-formal-verification-skill`](./create-formal-verification-skill.md) 生成被维护的 verify skill，并把覆盖记录与同步 commit 写进去；没有 verify skill 时本 skill 会停下并指向它。
- **被调用**：[`poteto-help`](../../../skills/poteto-help/SKILL.md) 在覆盖代码于同步 commit 之后发生变化时提及本 skill，技能表与 recipes 也列为入口；[`docs/guide/06-verify-and-ship.md`](../../../docs/guide/06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) 把本 skill 放在 merge 与 refactor 之后。
- **对照**：[`/maintain-verification-skill`](./maintain-verification-skill.md) 维护的是驱动 app 的验证 skill；本 skill 维护的是对命名代码跑模型检查、证明或 verifier 的验证。两者共享"一次审计、至多一个修正 PR、不改产品代码"的形状，但检查对象不同。
- **未连接**：源码没有把 TLA+ 结果的阅读路由到 `/statechart`；那是 `create` 与文档的路径，本 skill 只要求重跑与 replay。

## 使用边界

- **只改验证。** 产品代码不动；发现 bug 时交付报告、反例和引入 commit，不交付修复。
- **没有同步 commit 时用近似值。** 以"最后修改验证文件的 commit"代替，落在它之前、真实同步点之后的覆盖代码改动不会进入 diff；源码要求说明用了这个替代。
- **属性本身的正确性不在范围内。** 它对齐的是"验证描述代码"与"代码是否满足属性"，不判断属性是否写对了。
- **无法运行的检查只能 blocked。** 源码没有给离线或降级替代；blocked 的同步 commit 不前移，下一次 run 会重新面对同一段 diff。
- **一次 run 可以包含多个 check。** 每项的 outcome 与同步 commit 独立；不能因为其中一项 updated 就把整次 run 说成 updated。
- **"no effect"需要对照模型判断。** 只读 commit message 不足以排除改动，源码明确要求对照 model 或 harness。

## 值得注意

- **"in sync"依赖阅读，不是机械证明。** diff、commit message 和模型三者的对照由执行者完成；漏读一个触碰被守卫状态的新函数，就会得到错误的 in sync。
- **证据清单没有强弱排序。** doc comment、tests、changelog、commit message 被并列为例；当它们互相矛盾时，源码没有给裁决规则。
- **"更新后仍能失败"只覆盖构造出的那一次破坏。** 它证明检查没有完全失去失败能力，不证明它覆盖了新的所有路径。
- **旧 pass 是 stale description 这一结论只能由本次 diff 支持。** 更早的历史需要更早的同步点；源码用同步 commit 划定范围，范围之外的判断没有依据。
- **replay counterexample 的成本可能很高。** 源码要求逐步对真实代码验证，没有给"明显是建模错误"的快速通道；这是判断质量的价格。

## 关键洞察

1. **最危险的通过，是描述已经消失的代码的通过。**
2. **先跑旧检查再读 diff**，才能把旧状态与新结果分开。
3. **更新从代码写，不从期望结果写。** 写作顺序决定了是否在无意中改题。
4. **失败要 replay 到真实代码**，否则无法区分建模错误与真 bug。
5. **同步 commit 是验证的保质期，不是元数据。** 它决定下一次需要读哪一段历史。
