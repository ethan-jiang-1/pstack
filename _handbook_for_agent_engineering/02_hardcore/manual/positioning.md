# 7 定位、争议与边界：什么时候值，什么时候立刻躲开

> 硬核手册 · 第 7 章 ｜ 上一章：[第 6 章：环境、反散文与复利](./environment.md) ｜ 下一章：[硬核附录 A：源码级机制](../audit/source.md) ｜ 入门对应：[核心思想与正反取舍](../../01_getting_started/CORE_IDEAS.md)

> **一句话：** pstack 把全部赌注押在“可信落地”而非“写 spec”。社区对它的称赞和批评同样锋利且真实——分歧不在它有没有用，在**你的返工到底发生在哪一层、以及你付不付得起三笔隐性成本**。

![ROI 适用边界四象限与正反面取舍账本](../../01_getting_started/figures/inherit-vs-avoid.svg)

> **读图判断：** 看清右下角红框——小、可逆、单文件的改动强行套 `/poteto-mode`，不是严谨，是过度设计。

## 背后的判断

把市面上所有 Agent 工程框架摆在同一张排行榜上打分是错的。它们解决的是**不同层面的不确定性**（完整对照见 [同类做法](../../../_digested/06_comparisons-and-critiques/alternatives.md)）：

![三条路线：意图放在哪，完成由谁收口](../../../_faq_on_digested/05_when-should-i-stop/figures/three-families.svg)

- **spec-first（SpecKit / OpenSpec / Kiro / Tessl）：** 先把意图冻结成可评审文档，再生成/实现；痛点是审 Markdown 累、spec 与代码分叉漂移。
- **追问 / 可组合（`grill-me` / Superpowers）：** 先通过设计树访谈对齐需求，再用轻量化可组合 skills 推进；痛点是无持久工件、缺乏 PR 栈级的独立落地门。
- **evidence-first（pstack）：** 放弃 spec，赌“代码是事实源”，把全部工程重器砸在**顺序锁、真实产物、非作者 verdict、patch-id 和反散文升维**上。

**一句话分水岭：pstack 修的是“不敢合”，不是“做错需求”。**

## 7.1 四个定义性取舍：买什么，放弃什么

| 维度 | pstack 押的赌注（买什么） | 硬代价与明确不买的东西 |
|---|---|---|
| **意图载体** | prompt 五格、plan、kickoff；无第二份需同步的 spec | 不做需求访谈，不产合规可追溯工件 |
| **流程路由** | 59/60 手动触发 + 唯一 `/poteto-mode` + 原样进 todo | 固定上下文税；忘了敲入口静默失效；流程本身出 bug 难排障 |
| **完成收口** | 非作者 verdict + `git patch-id` + 底部连续验证段 | 每个 PR 一名 verifier 慢且贵；`shipping` 不强制跨厂商模型 |
| **生态移植** | Cursor 原生深度集成（cloud agent / `/loop` / `team-kit`） | 跨 harness 需走映射并承担能力折损；第三方移植常滞后旧版 |
| **交付边界** | 严格止步于 Verified Landing | 不覆盖部署、灰度、回滚、发布后监控与组织级审批链 |

## 7.2 听懂外部最锋利的七条批评（哪些成立，哪些是误读）

外部批评比赞美更有营养，因为它们几乎全部精准命中了真实定价（来源分级与细节见 [反面的声音](../../../_digested/06_comparisons-and-critiques/critiques.md) 与 [外部回声](../../../_digested/06_comparisons-and-critiques/pstack-reception.md)）：

1. **“太重了，是过度设计” → 成立，这是定价不是反驳。** Rob Shocks 实测同一任务不用它约 30 分钟、用它约 1 小时，但多抓出 3 条 Agent 编造的假声明。深度调查和复杂改动赚翻了；改一行文案或小 UI 样式纯属亏本。Flavio Copes 的做法最务实：**深活留 pstack，小活走轻量短循环。**
2. **“三笔隐性成本被严重低估” → 成立。** 成本不止 token 钱包，还包括**前置验证基建时间**（写并维护 `verify-*`、lint、快速失败路径）和**心智注意力**（理解 22 份 playbook 与 24 条原则）。Poteto 本人在访谈里直言：“我在一个 token 不用算钱的实验室里工作，所以不能说这套东西适合所有人照搬。”
3. **“月合 2,500 PR、不看代码没审计过” → 成立，必须用 pstack 自己的刀反审它。** 口径随时间变化（1,000 → 2,000 → 2,500），均系自报且大量是维护性改动；作者本人也澄清她**看**已合入 trunk 的代码，并非真的不看。拿它自己的 `principle-explain-the-number` 一照就清：**学它的机制，绝不把 2,500 当 KPI。**
4. **“验证文档与 feature map 会过时反噬” → 成立（Matt Pocock）。** 这是持续维护债，不是一次性建设；没有 owner 跑 `maintain-verification-skill`，物化记忆就会变成误导源。
5. **“单模型时 verifier 独立性缩水” → 成立（Hashnode 追问）。** `shipping` 只要求非作者、不强制换厂商；同模型家族共享盲区，高危变更需补跨厂商 `interrogate`。
6. **“它要 Agent 懂 poteto，不是懂我；框架接管流程后难控” → 部分成立（HN / Matt Pocock / Theo）。** 盲目照单全收别人配置是反模式；正确用法是把 pstack 当参考架构，用 `automate-me` / `correct` / fork 削出你自己的最小刀。
7. **“金融/医疗等不可回滚、强合规场景无答案” → 成立。** 事后看 trunk 替代不了事前审批链；这类领域不在 pstack 覆盖范围内。

**两条常见误读（不成立）：** ①“24 条 principle 太多背不下来”——它是反记忆的，按需加载 leaf，靠引用义务防空喊；②“它会让 Agent 更啰嗦”——恰恰相反，`unslop` + `no-prose` + `no-comments` 是一整套强硬的减法文字纪律。

## 7.3 上场前先跑三道自检题

别靠感觉决定要不要上 pstack，拿你最近两周的真实工程经历回答三题：

1. **瓶颈检验：** 最近的返工主要是“做完了不是用户要的”（→ 选 `grill-me` / SpecKit / OpenSpec），还是“顺序乱、测试假绿、合完才发现坏了”（→ pstack 的主战场）？
2. **独立性检验：** 你现有的交付流程里，有没有“没写代码的人/Agent 驱动真实表面给结论”这一环？如果全是作者自证，至少立刻把这一条独立继承走。
3. **成本检验：** 挑一件小活走一遍全流程计时，再挑一件跨模块重构走一遍——自己划出团队的**风险分级红线**（什么级别才允许进 `/poteto-mode`）。

三条路线并不互斥：完全可以先用追问式或轻 spec 把需求想清，再把执行与落地交给 pstack 的证据闭环——代价只是自己管好两层之间的交接，不搞双份记账。

## 代价与边界

### 它不解决什么

- **需求发现与产品判断。** 它不替你访谈用户，也不判断功能该不该做。
- **spec 生命周期与合规工件。** 它不维护持久化需求文档与审计签名链。
- **部署、灰度、回滚与发布后监控。** 它严格止步于 verified landing；部署只是 **Always pause** 里的不可逆停机点。
- **非工程前提下的零门槛使用。** 它默认操作者理解回归测试、lint、rebase 与补丁差异；社区反馈已证明纯非技术背景会被挡在门外（除非已有成熟 `verify-*` 供其复核产物）。
- **跨 harness 的无损原生体验。** 主路径始终是 Cursor；其他工具可行，但必须接受映射成本与功能裁剪。

## 源码

- [`README.md`](../../../README.md#why-are-there-no-planning-skills)
- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md)
- [`skills/poteto-mode/playbooks/shipping.md`](../../../skills/poteto-mode/playbooks/shipping.md)
- [`skills/figure-it-out/SKILL.md`](../../../skills/figure-it-out/SKILL.md)
- [`skills/principle-explain-the-number/SKILL.md`](../../../skills/principle-explain-the-number/SKILL.md)
- 延伸对照：[同类做法](../../../_digested/06_comparisons-and-critiques/alternatives.md)、[反面的声音](../../../_digested/06_comparisons-and-critiques/critiques.md)、[外部回声](../../../_digested/06_comparisons-and-critiques/pstack-reception.md)、[共鸣与分歧](../../../_digested/06_comparisons-and-critiques/corroboration.md)
