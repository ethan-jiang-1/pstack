# 同类做法

## 一句话

外面不是一条赛道，而是三条：**spec-first**（先把意图冻结成工件）、**对话 / 可组合**（先追问或先计划，再让 skills 自己跑）、**evidence-first**（不写 spec，用独立证据收口）。它们解决不同的不确定性，不是同一张排行榜上的选手。

## 先说清楚这一页的可信度

这一页开始引入 pstack 之外的具名框架。规则不变：**pstack 那一列可以逐条落回 `skills/`；外面那几列是别人的自述、评测或社区讨论，不是本仓库的断言。**

来源强度与 URL 统一登记在 [`_change_log/local/0009-spec-driven-landscape.md`](../_change_log/local/0009-spec-driven-landscape.md)。读的时候先看强度：官方文档只能证明"它声称如此"，独立评测只能证明"在这个版本、这个任务上如此"，社区讨论只能证明"有人在吵这个"。

## 一张矩阵

| 做法 | 意图放在哪 | 流程谁拥有 | 完成怎么收口 | 跨 harness | 主要代价 |
|---|---|---|---|---|---|
| **pstack** | prompt、brief、代码 | router + playbook | 非作者 verdict、patch-id、连续验证段 | 否，Cursor 原生 | 重、无 spec、需求歧义不解决 |
| **SpecKit** | constitution、spec、plan、tasks | 框架（可扩展） | converge / verify / test | 是，几十个集成 | Markdown 审阅、阶段重、spec 漂移 |
| **OpenSpec** | proposal、specs、design、tasks | 框架（自称 fluid） | apply / verify / archive | 是，30 多个工具 | 仍是 spec 层、需要人审 |
| **grill-me** | 对话里的设计树 | 人 | 人说"对齐了" + 测试 / 评审 | 是 | 无持久工件、访谈疲劳 |
| **Superpowers** | 对话、计划、子代理 | 可组合方法论 | TDD、code review、阶段退出 | 是 | 自动触发、流程开销 |
| **BMAD** | brief、spec、architecture | 右尺寸流程 | 评审、阶段、学习回路 | 是 | 模块多、流程宽 |
| **Kiro / Tessl** | requirements/design/tasks 或 spec-as-source | IDE / 工具链 | 阶段 / 生成 | 工具绑定 | 早期形态、迁移成本 |

矩阵是倾向，不是评分。比如 Superpowers 也有计划与评审，SpecKit 也能只跑 bug fix；把它们压成一格会丢细节，下面分开说。

## 路线一：spec-first

共同点：**先让意图变成一个可评审的工件，再实现；验证是流程里的一个阶段。**

### SpecKit

现在的 SpecKit 不是"一条 SDD 流水线"，更像一个**流程宿主**：SDD、bug fix、idea assessment 是三个独立入口，外面再套 extension / preset / workflow / bundle。SDD 的核心是 constitution → specify → plan → tasks → implement → converge。

两个容易被忽略的事实：

- 它**不规定 spec 之后怎么维护**。官方把 flow-back、flow-forward、living spec 三种模型摆出来，让团队自己选；这等于承认"spec 会不会漂移"没有统一答案。
- bug fix 有 `verified` / `partial` / `failed` 的结论，但那是 test 阶段的结论，文档没有要求由没写代码的 agent 给出。它记录证据，不是独立裁决。

**它在哪里不成立**：官方文档能证明流程存在，不能证明它适合你的任务大小；扩展生态越大，选型和维护成本越高。

### OpenSpec

OpenSpec 打的是"更轻、更 brownfield"的位置：explore → propose → apply → archive，一个 change 一个文件夹，里面是 proposal、specs、design、tasks。它支持 30 多个工具，Stores（跨仓库共享 spec）还在 beta。

它对 SpecKit 的"thorough but heavyweight、rigid phase gates、lots of Markdown"评价，是**它自己的对比**，不是独立结论；但"更轻"这个方向是清楚的：它不要求你一次把所有阶段走完，change 可以随时改。

**它在哪里不成立**：它仍然是 spec 层，仍然要人审 Markdown；"fluid"不等于没有 ceremony，只是把 ceremony 分散到每次 change。

### Kiro / Tessl / BMAD

- **Kiro** 把 requirements → design → tasks 做进 IDE，用 steering 当 memory bank。2025 年 10 月的独立评测里，它被描述为三者中最轻、但也最绑 IDE 的一个；之后产品形态已经变化，旧结论要打折。
- **Tessl** 走到 spec-as-source：spec 是主文件，代码由它生成，文件头写 "GENERATED FROM SPEC - DO NOT EDIT"。这是整条光谱的极端，也是 MDD 的历史回声；评测时还在 beta。
- **BMAD** 是"右尺寸流程"：小改动直接 build，大改动才展开 plan / architecture；把 brief、spec、architecture 当 durable context，用多 agent 讨论。它比 pstack 更宽；从公开文档看，收口仍是评审与阶段。

**它们共同缺的那一格**：本轮读到的文档里，没有一家把"没写代码的 verifier 给 verdict"写成落地前的硬门。这是 pstack 的窄优势，不是 spec 家族的通用能力。

## 路线二：对话 / 可组合

### grill-me

grill-me 不产出 spec，它产出**对齐**。它把计划拆成一棵设计树，一轮只问前提已经满足的那批问题；事实由 agent 去查，决定由人来答；问到 frontier 为空，才允许开工。它没有持久工件，也不要求先写规格。

它最适合的失败模式是：**你还没想清要什么，agent 已经开始写了。** 这时 spec 工具也能帮忙，但 grill-me 更便宜：不建工件，只做访谈。

**它在哪里不成立**：访谈质量取决于回答的人；没有持久工件，事后无法审计"当时为什么这么定"。

### Superpowers

Superpowers 是"可组合 skills + 一套方法论"：brainstorming → worktrees → plans → subagent 开发 → TDD → code review。它跨很多 harness，强调 evidence over claims，也明确说自己的 skills 是"small, easy to adapt, composable"。

但从公开文档看，它的收口仍是任务级 review 与测试，没有 pstack 那种"每个 PR 一个非作者 verdict + patch-id + 连续段"的落地门。它和 pstack 的差别不在"有没有流程"，而在**流程把信任放在哪**。

### Matt 的那条批评

Matt Pocock 在 skills 仓库里直接说：SpecKit、BMAD、GSD 这类做法"try to help by owning the process"，代价是拿走控制权，流程本身出 bug 很难修。他选的是小而可组合的 skills，加上开工前的 grilling。

这条批评对 pstack **部分成立**：pstack 也拥有流程。它的辩解只能是：流程可选、单 skill 可用、且以证据为中心；不能说"pstack 没有流程"。

## 路线三：evidence-first

![三种技能选路哲学对照及实验结论](./figures/router-philosophies.svg)

> **读图判断：** 别迷信“把 description 写好就能自动发现”——实测互换描述依然 `0/10` 选错，顺序决定成败的工程流程只能把方向盘抢回人手里。

pstack 的四个定义性选择：

1. **单一手动 router。** 不让模型按 description 猜；`poteto-mode` 选 playbook，叶子全部手动。代价是固定上下文成本，忘了入口就什么都没有。
2. **独立的判断层。** 24 条 principle 是可点名的判断词汇，流程里只点名，并要求说明它改变了哪个决定。
3. **验证由非作者收口。** 每个 PR 一个没写代码的 verifier，给 `PASS` / `PASS+NOTES` / `FAIL`；rebase 后用 patch-id 判断旧 verdict 是否还覆盖当前 head；只落地从最低未合并 PR 开始连续通过的那一段。
4. **Cursor 原生。** 插件清单、粘性 mode、`Task` 工具、`~/.cursor/rules` 都用 Cursor 机制；跨 harness 有映射，但主路径不变。

它明确不做的：spec 生命周期、需求可追溯、多仓库 spec store、合规工件、需求访谈。它停在 verified landing；部署、灰度、回滚不在范围内。

**它在哪里不成立**：需求歧义它不解决；流程本身重；换 harness 要付映射成本（跨工具边界见 [FAQ 03：不用 Cursor 怎么偷师？](../../_faq_on_digested/03_how-to-steal-in-10-minutes/answer.md)）。

## 社区在吵什么

| 批评 | 来源强度 | 具体说法 | 对 pstack 成立吗 |
|---|---|---|---|
| **瀑布回魂** | 独立评测 + 实践批评 | 小 bug 被扩成多份 Markdown；审文档比审代码累；false sense of control | **部分成立**：pstack 也重，也要求先走协议；但它不写 spec，省掉 spec 审阅与漂移 |
| **spec 漂移 / 假控制** | 官方文档 + 社区讨论 | agent 不一定按 spec 做；spec 和代码会分叉；SpecKit 自己把持久化留给团队 | **不适用**：pstack 没有 spec 可漂移；代价是没有可追溯的需求工件 |
| **流程所有权** | KOL 自述 | 框架拥有流程，就拿走控制权；流程出 bug 难修 | **部分成立**：pstack 也拥有流程；它的辩解是流程可选、以证据为中心 |
| **代码仍是事实源** | 社区讨论 | 要让 spec 成为源，得愿意让 AI 随时从零重建代码库；现在没人敢 | **同向**：pstack 的 "the best spec is code" 站在这条线上，但那是作者的赌注，不是定理 |

这些批评都不构成"别用"的结论，只构成"别用错层"的提醒。真正被反复验证的只有一条：**任务越小、越可逆，任何重流程都越像仪式。**

## 所以"选哪个"其实是一个问题

不是"哪个更强"，是：**你的返工在哪一层？**

- 需求没想清、做完总不是用户要的 → grill-me、SpecKit、OpenSpec。
- 顺序乱、做完不敢合、合了才发现漏 → pstack。
- 要跨 harness、要轻、要自己掌控 → Matt 的 skills、Superpowers、SpecKit / OpenSpec。
- 要可追溯、合规、多团队共享需求 → SpecKit 的 spec 工件，或 OpenSpec 的 spec / Stores。
- 只是改一行字 → 直接单 skill 或 plan mode；见 [FAQ 01：红绿灯自测](../../_faq_on_digested/01_is-it-over-engineered/answer.md#三直接拿走的干货30-秒红绿灯自测--避坑清单)。

组合是可行的，但胶水自己写：grill-me / to-spec 的结论要压成 prompt 或 brief；SpecKit / OpenSpec 的 spec 要另存一份，pstack 不读它。组合的成本是双份记账，不是安装。

## 一条诚实的补充

同类多，说明需求真实，**不说明 pstack 是其中最好的**。pstack 的特殊性不在功能，在取舍：它把"能不能信任一个不看代码的合并"当成唯一要解决的问题，为此愿意牺牲可移植性、上下文预算和上手时间。

如果你的问题不是这个，它会显得非常重。这不是它失败，是它没在解决你的问题。

## 继续阅读

- [共鸣与分歧](./corroboration.md)：六个赌注各自的外部印证与裂缝。
- [反面的声音](./critiques.md)："太重"这条批评到底成立在哪。
- [harness 可移植性](../01_system-architecture/harness-portability.md)：绑死一个 harness 的真实代价。
- [FAQ 01：60 个 Skill 是真本事还是过度设计？](../../_faq_on_digested/01_is-it-over-engineered/answer.md)：按“错了能不能兜住”做的红绿灯决策版。

## 来源

- pstack 那一列：`skills/poteto-mode/SKILL.md`、`skills/arena/SKILL.md`、`skills/interrogate/SKILL.md`、`skills/poteto-mode/playbooks/shipping.md`、`README.md#why-are-there-no-planning-skills`。
- 外部来源的 URL、强度与"它在哪里不成立"，统一登记在 [`_change_log/local/0009-spec-driven-landscape.md`](../_change_log/local/0009-spec-driven-landscape.md)。
