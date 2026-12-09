# 定位：pstack 为什么长成这样

> 本章 5 个单元 · [手册目录](./README.md) · [上一章：环境：`correct` 与 `reflect`](./evolve-the-environment.md)

## 这一章解决什么

前六章讲 pstack 怎么工作；这一章讲它为什么这样拆。它不重复完整流程，只把四个取舍摆出来：不写 spec、单一手动 router、非作者 verdict、拥有流程但保留单点。每个单元先回指机制所在的章节，再讲它买什么、不买什么；没读过也能看懂，细节以那一章为准。

本章的四个取舍在手册内讲完；[pstack 思路：路线与边界](../../_faq_on_digest/05_when-should-i-stop/answer.md#和同类做法的差别) 与 digest 的 [同类做法](../../_digest/landscape/alternatives.md) 只作延伸对照，不是理解本章的前提。

## 背后的判断：把信任放在落地，而不是规格

pstack 的起点不是"让 agent 更会写代码"，而是"能不能信任一次落地"。

`README.md` 的原话是：i don't believe in planning. the best spec is code. 这不是一句口号，它决定了后面所有取舍：意图不冻结在一份 spec 里，而是压进 prompt、plan 文件和 kickoff；选择不交给模型的 description 匹配，而是收回到一个手动 router；完成不由作者自证，而是交给一个没写这份代码的 verifier；重复错误不靠再写一条规则，而是变成会失败的检查。

共同点只有一句：**把判断从执行者手里拿走一部分，交给一个不会替它说话的东西。**

源码：[`README.md`](../../README.md#why-are-there-no-planning-skills)、[`shipping`](../../skills/poteto-mode/playbooks/shipping.md)、[`poteto-mode`](../../skills/poteto-mode/SKILL.md)、[`correct`](../../skills/correct/SKILL.md)。

### 它不解决什么

- **需求歧义。** pstack 没有一套需求访谈；它会在产品 / operator 岔口问，但不会替你把"到底要什么"问全。
- **需求可追溯与合规工件。** 它不维护 spec 生命周期，也不产出可审计的需求文档。
- **跨 harness 的原生支持。** 主路径是 Cursor；别的 harness 有映射，但要付成本。
- **小、可逆、单文件的改动。** 任何重流程在这里都像仪式；pstack 不替你判断"这件事值不值得走流程"。
- **部署、灰度、回滚、发布后监控。** 它停在 verified landing；部署只是 **Always pause** 里的一个不可逆动作。

源码：[`README.md`](../../README.md#why-are-there-no-planning-skills)、[`PLAN.md`](../PLAN.md) 的「明确不覆盖」、[`shipping`](../../skills/poteto-mode/playbooks/shipping.md) 第 6 步。

### 这一节的外部对照

外面有把意图先写成 spec 的做法，也有把流程做小、把控制权留给人的做法。本手册不展开它们，也不把外部方法映射成 pstack 的机制；只给一个可核对的判断：**同类做法的分歧不在功能多少，而在把意图放在哪、把完成交给谁。** pstack 的答案写在 7.1–7.4；具体对照、来源强度与"它在哪里不成立"，在 [pstack 思路：路线与边界](../../_faq_on_digest/05_when-should-i-stop/answer.md#和同类做法的差别) 与 [同类做法](../../_digest/landscape/alternatives.md)。

## 7.1 不写 spec：code 是事实源

机制已在 [1.4 kickoff 与 spec 边界](./define.md) 讲过；这里只讲为什么把意图放在 prompt、plan、kickoff 三处。

pstack 不要求先写一份 spec。`docs/guide/02` 直接写 "You don't write a spec."。意图被压进三个更靠近执行的位置：

- prompt 的五项：goal、done check、proof、what you already know、real constraints。
- `multi-phase-plan` 的 plan 文件：跨多个 PR 时，把这次工作切成可检查的段。
- 派 subagent 时的 kickoff：第一行读 worker.md，再把目标与验收写死。

三者都不是 spec：prompt 是一次请求，plan 是这次工作的切片，kickoff 是一次委派的输入。它们不需要在实现之后继续维护，也不会和代码形成两份事实源。

**它买什么。** 没有第二份需要同步的意图工件；代码、测试、verdict 在同一层收口。spec 不会在实现之后悄悄过期，也不需要"先改 spec 再改代码"的双写。

**它不买什么。** 需求歧义、需求可追溯、合规工件。如果你的返工主要是"做完了不是用户要的"，pstack 没有一套需求访谈来帮你把它问出来；它只能靠产品岔口的提问和开工后的返工暴露。见 [pstack 思路：它不解决什么](../../_faq_on_digest/05_when-should-i-stop/answer.md#它不解决什么)。

源码：[`README.md`](../../README.md#why-are-there-no-planning-skills)、[`docs/guide/02-poteto-mode.md`](../../docs/guide/02-poteto-mode.md)、[`multi-phase-plan`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)、[`worker.md` 的 kickoff 契约](../../skills/poteto-mode/worker.md)。

## 7.2 单一手动 router

机制已在 [1.2 mode、playbook 与 todo](./define.md) 讲过；这里只讲为什么把选择收回到人手里。

pstack 只有一个 router 决定一次多步任务走哪条 playbook：`poteto-mode`。它读请求，匹配 22 个 playbook 之一，把该 playbook 的步骤逐字复制进 todo；其余 skill 默认由人手动触发，不由模型按 description 自动挑。

**它买什么。** 顺序和可见性。步骤在开工前就进了 todo，跳过的步骤写 `skip: <reason>`；选择发生在开工前，选错了可以打断或换 playbook，而不是等结果出来才发现。

**它不买什么。** 固定上下文成本；忘了 `/poteto-mode`，整套机制不会启动；只装一部分时，playbook 会点到不存在的 skill。见 [分发与安装](../../_digest/system/distribution.md)。

源码：[`poteto-mode`](../../skills/poteto-mode/SKILL.md#playbooks) 的 Playbooks 与 Non-negotiables。

## 7.3 非作者 verdict：为什么必须不是作者

机制已在 [4.4 verdict、patch-id 与 contiguous run](./verify.md) 和 [5.3 shipping](./ship-run-and-evolve.md) 讲过；这里只讲为什么必须由作者之外的人给结论。

pstack 把"落地"当成一个需要独立证据的事件。`shipping` 的三步：

1. 每个 PR 一个 verifier，由没写这份代码的 agent 跑；作者自证、绿 CI、bot approval 都不算。
2. 从最低未合并 PR 往上，只落地连续有 `PASS` 或 `PASS+NOTES` 的一段；第一个没有的 PR 就是停止点。
3. rebase 后用 `git patch-id` 复核旧 verdict 是否还覆盖当前 head；补丁变了就重新验证（只有测试、文档或 lint 配置的差异、且 lane 在两边构建等价时例外）。

**它买什么。** 两个容易被漏掉的洞：作者检查的是"我想建的东西"；栈中间缺一个 verdict，上面再绿也不能先合。

**它不买什么。** 每个 PR 一个 verifier 的成本；verifier 需要能跑起来的环境；默认 cloud verifier 的数据边界。见 [pstack 思路：质量](../../_faq_on_digest/04_how-do-i-know-it-works/answer.md) 与 [执行与数据边界](../../_faq_on_digest/03_how-should-i-run-it/answer.md#数据边界)。

源码：[`shipping`](../../skills/poteto-mode/playbooks/shipping.md) 第 1–3 步。

## 7.4 拥有流程，但保留单点

机制已在 [1.2 mode、playbook 与 todo](./define.md) 和 [5.3 shipping](./ship-run-and-evolve.md) 讲过；这里只讲流程与单点的边界。

pstack 拥有流程：mode 选 playbook，playbook 约束步骤。但它不要求你每次都用完整 mode：单点 skill 可以单独调，`figure-it-out` 为一次性工作现场设计流程，`sharpen` 只做开工前的取舍。

**它买什么。** 多步工作有顺序和收口；小任务有退出通道，不必为一次改动启动整套协议。

**它不买什么。** 流程本身的成本。小、可逆、单文件的改动，任何重流程都像仪式；见 [pstack 思路：什么时候别用](../../_faq_on_digest/05_when-should-i-stop/answer.md#什么时候别用)。pstack 不判断"这件事值不值得走流程"，那是你的判断。

源码：[`poteto-mode`](../../skills/poteto-mode/SKILL.md)、[`figure-it-out`](../../skills/figure-it-out/SKILL.md)、[`sharpen`](../../skills/sharpen/SKILL.md)。

## 7.5 一张表：买什么，不买什么

| 维度 | pstack 买什么 | pstack 不买什么 | 源码 |
|---|---|---|---|
| 意图 | prompt 五项、plan 文件、kickoff | spec 生命周期、需求访谈 | [`guide/02`](../../docs/guide/02-poteto-mode.md)、[`multi-phase-plan`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)、[`worker.md`](../../skills/poteto-mode/worker.md) |
| 顺序 | playbook 步骤进 todo、`skip` 留痕 | 按 description 自动选路 | [`poteto-mode`](../../skills/poteto-mode/SKILL.md#playbooks) |
| 完成 | 非作者 verdict、patch-id、连续段 | 作者自证、绿 CI、bot approval | [`shipping`](../../skills/poteto-mode/playbooks/shipping.md) |
| 并行 | 写者分离（[`principle-separate-before-serializing-shared-state`](../../skills/principle-separate-before-serializing-shared-state/SKILL.md)）、`shipping` 的连续段 | 独立的多人协作协议 | [`shipping`](../../skills/poteto-mode/playbooks/shipping.md) |
| 落地 | verified landing | 部署、灰度、回滚、发布后监控 | [`README.md`](../../README.md#why-are-there-no-planning-skills)、[`PLAN.md`](../PLAN.md) |
| 移植 | Cursor 原生 + 跨 harness 映射 | 跨 harness 原生支持 | [harness 可移植性](../../_digest/system/harness-portability.md) |

右列是 pstack 明确不覆盖的；要不要因此选它，是 [pstack 思路：路线与边界](../../_faq_on_digest/05_when-should-i-stop/answer.md#和同类做法的差别) 的问题。这一章不引入外部方法名；它只把 pstack 自己的取舍摆在一起。

源码：[`shipping`](../../skills/poteto-mode/playbooks/shipping.md)、[`poteto-mode`](../../skills/poteto-mode/SKILL.md)、[`worker.md`](../../skills/poteto-mode/worker.md)、[`README.md`](../../README.md#why-are-there-no-planning-skills)。
