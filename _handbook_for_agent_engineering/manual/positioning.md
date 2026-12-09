# 7 定位与边界：pstack 为什么长成这样

> **一句话：** pstack 把信任放在落地，不放在 spec。它买顺序、独立证据和可审计的轨迹；它不买需求发现、部署和多人协作协议。

![三条路线：意图放在哪，完成由谁收口](../../_faq_on_digest/05_when-should-i-stop/figures/three-families.svg)

## 背后的判断

pstack 的起点不是"让 agent 更会写代码"，而是"能不能信任一次落地"。

这个起点决定了后面所有取舍：意图不冻结在一份 spec 里，而是压进 prompt、plan 和 kickoff；选择不交给模型的 description 匹配，而是收回到一个手动 router；完成不由作者自证，而是交给一个没写这份代码的 verifier；重复错误不靠再写一条规则，而是变成会失败的检查。

共同点只有一句：**把判断从执行者手里拿走一部分，交给一个不会替它说话的东西。**

## 7.1 不写 spec：code 是事实源

pstack 的 README 原话是 "the best spec is code"。它不要求先写一份 spec，意图被压进三个更靠近执行的位置：

- **prompt 的五项。** 一次请求。
- **multi-phase plan。** 跨多个 PR 时，把这次工作切成可检查的段。
- **kickoff。** 一次委派的输入。

三者都不是 spec：它们不需要在实现之后继续维护，也不会和代码形成两份事实源。

**它买什么。** 没有第二份需要同步的意图工件；代码、测试、verdict 在同一层收口。

**它不买什么。** 需求歧义、需求可追溯、合规工件。如果你的返工主要是"做完了不是用户要的"，pstack 没有一套需求访谈；它只能靠产品岔口的提问和开工后的返工暴露。

源码：[`README.md`](../../README.md#why-are-there-no-planning-skills)；[`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)；[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)。

## 7.2 单一手动 router

pstack 只有一个 router 决定一次多步任务走哪条 playbook：`poteto-mode`。它读请求，匹配一个 playbook，把步骤复制进 todo；其余 skill 默认由人触发，不由模型按 description 自动挑。

**它买什么。** 顺序和可见性。步骤在开工前就进了 todo；选择发生在开工前，选错了可以打断或换 playbook，而不是等结果出来才发现。

**它不买什么。** 固定上下文成本；忘了 `/poteto-mode`，整套机制不会启动；只装一部分时，playbook 会点到不存在的 skill。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Playbooks；[`docs/guide/02-poteto-mode.md`](../../docs/guide/02-poteto-mode.md)。

## 7.3 非作者 verdict：为什么必须不是作者

pstack 把"落地"当成一个需要独立证据的事件。`shipping` 的三条：

1. 每个 PR 一个 verifier，由没写这份代码的 agent 跑；作者自证、绿 CI、bot approval 都不算。
2. 从最低未合并 PR 往上，只落地连续有 `PASS` 或 `PASS+NOTES` 的一段；第一个没有的 PR 就是停止点。
3. rebase 后用 `git patch-id` 复核旧 verdict 是否还覆盖当前 patch；补丁变了就重新验证。

**它买什么。** 两个容易被漏掉的洞：作者检查的是"我想建的东西"；栈中间缺一个 verdict，上面再绿也不能先合。

**它不买什么。** 每个 PR 一个 verifier 的成本；verifier 需要能跑起来的环境；默认 cloud verifier 的数据边界。

源码：[`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)。

## 7.4 拥有流程，但保留单点

pstack 拥有流程：mode 选 playbook，playbook 约束步骤。但它不要求每次都用完整 mode：单 skill 可以单独调，`figure-it-out` 为一次性工作现场设计流程。

**它买什么。** 多步工作有顺序和收口；小任务有退出通道，不必为一次改动启动整套协议。

**它不买什么。** 流程本身的成本。小、可逆、单文件的改动，任何重流程都像仪式；pstack 不判断"这件事值不值得走流程"，那是你的判断。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)；[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)。

## 7.5 一张表：买什么，不买什么

| 维度 | 买什么 | 不买什么 |
|---|---|---|
| 意图 | prompt 五项、plan、kickoff | spec 生命周期、需求访谈 |
| 顺序 | playbook 步骤进 todo、可打断 | 按 description 自动选路 |
| 完成 | 非作者 verdict、patch-id、连续段 | 作者自证、绿 CI、bot approval |
| 并行 | 写者分离、独立切片 | 组织级多人协作协议 |
| 落地 | verified landing | 部署、灰度、回滚、发布后监控 |
| 移植 | Cursor 原生 + 跨 harness 映射 | 跨 harness 原生支持 |

右列是 pstack 明确不覆盖的。要不要因此选它，是下一个问题。

## 7.6 和同类做法的差别

外面有三条常见路线：

- **spec-first。** 先把意图写成文档，再实现。
- **追问式。** 先通过访谈把需求问清。
- **evidence-first。** 先把完成条件和证据定下来，再实现。

pstack 选第三条。它赌的是：意图不需要冻结在一份文档里，代码是事实源；完成必须由独立的证据收口。

这个赌注的代价是：它不解决需求歧义，也不产出可追溯的合规工件。它修的是"不敢合"，不是"做错东西"。

判断你属于哪一种，看最近的返工：是漏了复现、跳了验证，还是做完了不是用户要的。前者是 pstack 修的，后者不是。

三条路线不是互斥的。你完全可以用 spec-first 的方式想清楚要什么，再用 pstack 的方式证明做对了。pstack 只是不替你做前半段。

源码：[`README.md`](../../README.md#why-are-there-no-planning-skills)；[`_digest/landscape/alternatives.md`](../../_digest/landscape/alternatives.md)。

## 代价与边界

### 它不解决什么

- **需求发现。** 它不访谈用户，不判断该不该做。
- **spec 生命周期与合规工件。** 它不维护需求文档，也不产出可追溯的工件。
- **部署、灰度、回滚、发布后监控。** 它停在 verified landing；部署只是 `Always pause` 里的一个不可逆动作。
- **多人协作协议。** 它只有 PR 流程和写者分离，没有组织级的角色与审批。
- **跨 harness 的原生支持。** 主路径是 Cursor；别的 harness 有映射，但要付成本。

## 源码

- [`README.md`](../../README.md#why-are-there-no-planning-skills)
- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)
- [`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)
- [`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)
- [`_digest/landscape/alternatives.md`](../../_digest/landscape/alternatives.md)
