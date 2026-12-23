# pstack 的外部回声

## 一句话

外面的人主要从三个角度看 pstack：验证才是真正的瓶颈；它更像一套管理方法，不是 prompt 包；文档和版本是它最容易被批评的地方。推荐和保留都真实存在，分歧不在功能多少，在"什么任务值得上"。

## 为什么单开一页

[共鸣与分歧](./corroboration.md) 关心六个设计赌注有没有独立印证；[反面的声音](./critiques.md) 收批评；这一页只收 KOL、社区和媒体对 pstack 的"使用判断"：谁在推荐、谁在保留、他们看到了什么、哪些数字和人物说法不能直接信。

## 谁在推荐

外部评价该打几折、哪些数字需挤水分，一图速览见 [FAQ 01：外部回声](../../_faq_on_digested/01_is-it-over-engineered/answer.md#二听听外面的冷水别被2500-pr月忽悠了)；本页只记来源强度。

| 声音 | 来源强度 | 看到了什么 | 局限 |
|---|---|---|---|
| Theo | 一手自述（评测者实测） | 花一周同时试 pstack 和 Matt Pocock 的 skills；称 pstack 是 underrated gem，自己更接近它 | 明确反对照单全收；版本较早 |
| Flavio Copes | 一手自述（长文实测） | 深度调查、对抗评审、真实运行时证据、需要可审计的自主工作，留 pstack；小改动用更短的 fstack 循环 | 有保留；写于官方 Claude Code 支持之前 |
| Damon Chen | 一手自述（单例） | 把 Core Web Vitals 截图丢进 Cursor，开 `/poteto-mode`，指标全绿 | 单例；版本较早 |
| kayvane | 一手自述（单例） | 两天约 12 个 PR，diff 在 3 到 200 行，targeted、well-documented、容易 review；最看重 `poteto-agent` 和可扩展的 principle 层 | 单例；当时是 十五个 playbook、十九条 principle |
| Zenn | 二手教程 | 逐条解释当时的 两个 subagent 和四十多个 skill | 解释插件，不是使用报告；版本较早 |

共同点：他们夸的不是"生成得快"，是"改动小、有证据、能 review"。

## 谁在保留

| 声音 | 来源强度 | 保留什么 | 它在哪里成立 |
|---|---|---|---|
| Matt Pocock | 社区讨论（KOL） | 这类文档很容易过时；feature map 不维护会误导 agent | 成立，而且这是维护问题，不是设计问题 |
| Rob Shocks | 一手自述（实测） | 同一任务 1 小时 vs 30 分钟；结果更稳、多抓三条假声明，但小 UI 改动不需要这套 | 成立；他的结论是"重，但有效" |
| Hacker News | 社区讨论 | "I use this one and it's ok." | 单条短评，样本小 |
| V2EX | 社区讨论 | 营销味、前后说法矛盾；有人直接说"可以拉黑" | 也有人反驳：不 review PR 是目标，不是现状；两边都有立场 |
| 中文媒体 | 二手转述 | 2,500 PR / 月、信任曲线、从人肉传声筒到抽身 | 数字自报，未独立审计；文章可能付费墙 |

保留意见集中在两处：**成本**（小任务不值得）和**维护**（文档会过时）。这两条都不是"它没用"，是"别用错场景"。

## 数字

Poteto 自己在不同时间给过三个数字：

- 2026-08-19：上个月 1,000 个 PR，并说这个月有望翻倍。
- 2026-09-01：《The Complete Guide to pstack Pt. 1》里说每月 2,000 个 PR。
- 之后访谈和媒体里出现 2,500。

这三个数字都是自报，没有独立审计；她还说过其中大部分是维护性改动。**不要拿 2,500 当基准**。pstack 后来加的 `principle-explain-the-number` 就是拦这类数字的规则：先说清限制因素，再谈收益。

## 外部观察者先看到的

1. **验证是限制步骤，不是并行。** README 最响的口号是 fearless parallelism；Poteto 自己的长文却说，验证才是 software development 的 limiting step。外部读者（Flavio、Rob）也是按这个标准决定什么时候用它：深度调查、对抗评审、真实运行时证据可以上；小改动不必。
2. **它是一套管理方法，不是 prompt 包。** Poteto 借 Andy Grove 的早餐工厂讲瓶颈、吞吐、质检和管理杠杆；外部 wiki 把它概括成"信任阶梯"和"厨房隐喻"。这些名字不是 pstack 的词，但它们指出了一个 repo 没放在首页的事实：你管的是一支 agent 团队，不是一段 prompt。
3. **每个重复失败都变成结构。** pstack 的起源不是"设计一个框架"，是"把每次反复出现的失败写成一个 skill"：先复现、再修；先写失败测试；先看 blast radius；先比较候选；先抓 before/after。外部读者（kayvane、Theo）最看重的往往也是这一层，而不是某个单点 skill。
4. **verification skill 让不写代码的人也能验证。** 这不是外部评价里的高频词，但它是 pstack 对非工程背景操作者最大的杠杆。

## 它在哪里不成立

- **推荐多是单例或旧版本。** Theo 一周、Rob 一个任务、Damon 一次 CWV、kayvane 两天；不是对照实验。它们能说明"有人用出了结果"，不能说明"普遍更好"。
- **数字是自报且会变。** 1,000 → 2,000 → 2,500，口径不清；没有审计。
- **人物背景是外部说法。** 仓库 README 写的是 Meta、Netflix、Cursor；外部 wiki / 媒体有别的雇主说法。用仓库，不用人物传记。
- **外部概念名不是 pstack 术语。** "trust ladder"、"厨房隐喻"、"verification CLI / determinism split" 是外部观察者的概括；能帮助理解，但不能当 pstack 的机制名写进 prompt。
- **移植仓库不等于质量证据。** Claude Code、Codex、OpenCode、Antigravity、Pi、Hermes 都有社区移植，说明需求真实；它们大多 pin 在较早版本，不能拿来证明当前版本的行为。
- **最锋利的批评是维护。** "文档会过时"成立；`check_docs.py` 和 `maintain-verification-skill` 能降低风险，但不能保证。

## 继续阅读

- [FAQ 01：60 个 Skill 是真本事还是过度设计？](../../_faq_on_digested/01_is-it-over-engineered/answer.md)
- [FAQ 02：凭什么她的 Skill 能逼出超级发挥？](../../_faq_on_digested/02_why-does-it-beat-my-prompts/answer.md)
- [共鸣与分歧](./corroboration.md)
- [反面的声音](./critiques.md)
- [同类做法](./alternatives.md)

## 来源

- 来源清单、URL、类型与局限见 [`_change_log/local/0003-external-corroboration.md`](../_change_log/local/0003-external-corroboration.md) 的登记表。
- 本页只给判断，不复制原文；引用时以来源清单里的原始链接为准。
