# 先看你的返工是"做错东西"，还是"不敢合"

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [同类做法](../../_digest/landscape/alternatives.md)

## 直接回答

先回答一个问题：你的返工主要来自**做错东西**，还是来自**做对了但不敢合、合了才发现漏**？

- 前者是意图问题：先用 spec-first（SpecKit、OpenSpec、Kiro）或追问式（grill-me）。
- 后者是收口问题：pstack 的强项在这里。

pstack 不是这些工具的超集，它甚至明确不写 spec。选错层，功能再多你也用不上。

**想看它具体擅长什么：** [七个局面](./strength-00-index.md) 把机制落到场景里；[什么时候划算](./when-it-pays.md) 给一个两周试用方案。

## 三种路线

| 路线 | 意图放在哪 | 完成怎么收口 | 代表 | 主要代价 |
|---|---|---|---|---|
| spec / 流程-first | 可评审的 spec / plan / tasks | 阶段退出、converge、测试 | SpecKit、OpenSpec、Kiro、Tessl；BMAD 偏这一侧 | Markdown 审阅、spec 漂移、小改动过重 |
| 对话 / 可组合 | 对话里的设计树、计划、子代理 | 人说"对齐了" + TDD / code review | grill-me、Superpowers | 没有持久工件、访谈疲劳、靠人判断 |
| evidence-first | prompt、brief、代码 | 非作者 verdict、patch-id、连续验证段 | pstack | 重、Cursor 原生、不解决需求歧义 |

![三种路线：意图载体与完成收口](./figures/three-families.svg)

图里最值得看的是**左上角**：spec + 独立 verdict 这一格没有现成工具同时占住。SpecKit / OpenSpec 产出 spec，但收口是阶段；pstack 做独立收口，但它不消费 spec。要两者兼得，胶水得自己写。

## 四个瓶颈，四种需求

| 你的返工长什么样 | 瓶颈在哪 | 该找什么样的 |
|---|---|---|
| 每次都从头摸，做完才发现漏了步骤、顺序每次都不一样 | 流程 | pstack、Superpowers、BMAD 这类有固定步骤的 |
| 东西做完了，但不是用户要的 | 需求 | SpecKit、OpenSpec、grill-me 这类先对齐意图的 |
| 上下文一加载就满了，光规则就吃掉一半预算 | 上下文 | 极简、按需加载的 skills |
| 半年换两次编辑器或 harness | 移植 | 明确跨 harness 的 |

pstack 只修第一种，以及由它派生的验证问题（"做完没人敢说它真做对了"）。别的三种它明确不管：它不写 spec，它的 router 是开工前就付的固定成本，它是 Cursor 原生的。

![四层瓶颈与各自的框架需求](./figures/bottleneck-map.svg)

## Spec 家族不是一块铁板

这几家常被放在一起说，实际分歧很大：

- **SpecKit** 已经不是"一条 SDD 流水线"。它把 SDD、bug fix、idea assessment 做成三个独立入口，外面再套 extension / preset / workflow / bundle。核心流程是 constitution → specify → plan → tasks → implement → converge。它**明确不规定 spec 之后怎么维护**，把 flow-back / flow-forward / living spec 三种模型留给团队选。bug fix 的 `verified` / `partial` / `failed` 是 test 阶段的结论，文档没有要求由没写代码的 agent 给出。
- **OpenSpec** 打的是"更轻、更 brownfield"的位置：explore → propose → apply → archive，一个 change 一个文件夹，里面是 proposal、specs、design、tasks。它支持 30 多个工具，Stores 还在 beta。它对 SpecKit 的"heavyweight、rigid phase gates"评价是**它自己的对比**，不是独立结论。
- **Kiro / Tessl** 代表另外两端：Kiro 把 requirements → design → tasks 做进 IDE；Tessl 走到 spec-as-source，把 spec 当成主文件。两者在 2025 年 10 月的独立评测里都还带着明显的工具绑定与早期形态，之后可能已经变了。
- **BMAD** 更像"右尺寸流程"：clarify / plan / build / learn，把 brief、spec、architecture 当 durable context，再用多 agent 讨论。它的流程比 pstack 更宽；从公开文档看，收口仍是评审与阶段，不是非作者裁决。

共同点只有一句：**先把意图冻结在一个可评审的工件里，再实现。** 验证是流程里的一个阶段，不是一个独立角色。

## grill-me 是另一种东西

grill-me 不产出 spec，它产出**对齐**。它把计划拆成一棵设计树，一轮只问"现在所有前提都满足"的那批问题；事实由 agent 自己去查，决定由人来答；问到 frontier 为空，才算对齐，然后才允许开工。它没有持久工件，也不要求你先写规格。

pstack 里离它最近的是三样，但都不是同一件事：

- `sharpen`：开工前问"专家会怎么做、用户真正要什么、任务是不是过粗或过细"，但它直接做，不回传一份访谈。
- `architect`：把设计画成 public surface，但它是设计，不是需求追问。
- `interrogate`：多模型对抗评审，但它评的是**已经写出来的 diff**，不是开工前的意图。

所以：**如果你还没想清要什么，grill-me 比 pstack 更对路。** pstack 假设意图已经能压进 prompt 五项或 kickoff 的目标与验收；压不进去时，它没有一套需求访谈来帮你把它问出来，只能靠 `sharpen`，或者等开工后用返工来暴露。

## Superpowers 与 BMAD 也在抢"流程"

- **Superpowers** 是"可组合 skills + 一套方法论"：brainstorming → worktrees → plans → subagent 开发 → TDD → code review。它跨很多 harness，强调 evidence over claims；从公开文档看，收口仍是任务级 review 与测试，没有 pstack 那种"每个 PR 一个非作者 verdict + patch-id"的落地门。
- **BMAD** 是"右尺寸流程 + durable context"：小改动直接 build，大改动才展开 plan / architecture；用多 agent 讨论，但不把判断交出去。

这两家和 pstack 的差别不在"有没有流程"，而在**流程把信任放在哪**：它们把信任放在计划、任务评审和测试上；pstack 把信任放在一个没写代码的 verifier 和一条可复核的落地区间上。代价也清楚：pstack 更重、更绑 Cursor。

## 社区在吵什么

三种批评反复出现，要分开看：

| 批评 | 谁在说 | 对 pstack 成立吗 |
|---|---|---|
| **这是瀑布回魂**：Markdown 太多、小改动用大锤、审文档比审代码累 | Thoughtworks 的独立评测、Marmelab 的实践批评 | **部分成立**：pstack 也重，也要求先走协议；但它不写 spec，省掉了 spec 审阅与漂移 |
| **假控制**：agent 不一定按 spec 做，spec 还会和代码分叉 | Thoughtworks、Hacker News 讨论；SpecKit 自己把持久化策略留给团队 | **不适用**：pstack 没有 spec 可漂移；代价是没有可追溯的需求工件 |
| **流程所有权**：SpecKit / BMAD / GSD 这类框架拿走控制权，流程本身出 bug 很难修 | Matt Pocock | **部分成立**：pstack 也拥有流程；它的辩解是流程可选、单 skill 可用、且以证据为中心，不是"没流程" |

社区里还有一条更硬的反驳：**代码仍是唯一精确到能当事实源的东西**。HN 上有人说得直接：要让 spec 成为源，你得愿意让 AI 随时从零重建整个代码库；现在没人敢。pstack 的"the best spec is code"就是站在这条线上，但它是作者的赌注，不是定理。

## 怎么选

1. **需求没想清、做完总不是用户要的** → 先 grill-me，或 SpecKit / OpenSpec。别先上 pstack。
2. **顺序乱、做完不敢合、合了才发现漏** → pstack。它买的就是这一段。
3. **要跨 harness、要轻、要自己掌控流程** → Matt 的 skills、Superpowers、SpecKit / OpenSpec。pstack 是 Cursor 原生，换 harness 要接受映射成本。
4. **要可追溯、合规、多团队共享需求** → SpecKit 的 spec 工件，或 OpenSpec 的 spec 与 Stores。pstack 明确不覆盖 spec 生命周期。
5. **只是改一行字** → 直接单 skill 或 plan mode；见 [15](../15_is-it-over-engineered/answer.md)。

## 组合是可行的，但胶水自己写

- **grill-me / to-spec → pstack**：把访谈或 spec 的结论压成 prompt 五项、plan 文件或 brief；pstack 不读 spec 文件。
- **SpecKit / OpenSpec → pstack**：spec 留档给人和审计，pstack 负责执行与落地；两套记录要同步，否则 spec 和 code 会各说各话。
- **pstack → SpecKit**：反过来没有意义；pstack 不产出 spec，只产出 decision trail 和 verdict。

组合的成本不是安装，是**双份记账**：一份意图工件、一份执行证据。团队小、改动可逆时，这份成本通常不值。

## pstack 明确不做

- spec 生命周期、需求可追溯、合规工件。
- 多仓库共享 spec store；OpenSpec Stores 在做这个。
- 需求访谈；那是 grill-me 的地盘。
- 它停在 verified landing；部署、灰度、回滚不在范围内。

## 代价

- **pstack**：重、Cursor 原生、没有需求追问、cloud verifier 依赖 harness（见 [18](../18_data-and-privacy/answer.md)）、token 成本高。
- **spec 家族**：Markdown 审阅、spec 漂移、小改动过重、工具链绑定。
- **grill-me**：访谈疲劳、没有持久工件、质量取决于回答的人。

## 继续阅读

- [七个具体局面](./strength-00-index.md)：pstack 到底替人挡了什么
- [什么时候划算](./when-it-pays.md)：五个信号、五个不适合、两周试用
- [同类做法](../../_digest/landscape/alternatives.md)：带来源强度的对比图景
- [反面的声音](../../_digest/landscape/critiques.md)：对 pstack 的七条批评
- [共鸣与分歧](../../_digest/landscape/corroboration.md)：六个赌注的外部印证
- [15：是不是过度设计](../15_is-it-over-engineered/answer.md)：什么规模才值得启动
- [18：数据与隐私边界](../18_data-and-privacy/answer.md)：cloud verifier 与 brief 的外流面
