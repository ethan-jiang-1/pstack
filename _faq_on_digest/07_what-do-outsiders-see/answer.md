# 外部回声：验证是瓶颈，它像管理方法，文档会过时

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：外部回声

## 直接回答

外面主要看到三件事：验证才是真正的瓶颈；pstack 更像一套管理方法，不是 prompt 包；文档和版本是它最容易被批评的地方。

推荐和保留都真实存在。最值得听的，不是"好用 / 不好用"，是"它在什么条件下好用"。

![外部回声：推荐与保留，各自看到了什么](./figures/outsiders.svg)

## 谁在推荐

| 声音 | 类型 | 看到了什么 | 局限 |
|---|---|---|---|
| Theo | 一手自述（评测者实测） | 花一周同时试 pstack 和 Matt Pocock 的 skills；说 pstack 是 underrated gem，自己更接近它 | 明确反对照单全收；版本较早 |
| Flavio Copes | 一手自述（长文实测） | 深度调查、对抗评审、真实运行时证据、需要可审计的自主工作，留 pstack；小改动用更短的 fstack 循环 | 有保留；写于官方 Claude Code 支持之前 |
| Damon Chen | 一手自述（单例） | 把 Core Web Vitals 截图丢进 Cursor，开 `/poteto-mode`，指标全绿 | 单例；版本较早 |
| kayvane | 一手自述（单例） | 两天约 12 个 PR，diff 在 3 到 200 行，targeted、well-documented、容易 review；最看重 `poteto-agent` 和可扩展的 principle 层 | 单例；当时是十五个 playbook、十九条 principle |
| Zenn | 二手教程 | 逐条解释当时的 2 个 subagent 和 四十多个 skill | 解释插件，不是使用报告；版本较早 |

共同点：他们夸的不是"生成得快"，是"改动小、有证据、能 review"。

## 谁在保留

| 声音 | 类型 | 保留什么 | 它在哪里成立 |
|---|---|---|---|
| Matt Pocock | 社区讨论（KOL） | 这类文档很容易过时；feature map 不维护会误导 agent | 成立，而且这是维护问题，不是设计问题 |
| Rob Shocks | 一手自述（实测） | 同一任务 1 小时 vs 30 分钟；结果更稳、多抓三条假声明，但小 UI 改动不需要这套 | 成立；他的结论是"重，但有效" |
| Hacker News | 社区讨论 | "I use this one and it's ok." | 单条短评，样本小 |
| V2EX | 社区讨论 | 营销味、前后说法矛盾；有人直接说"可以拉黑" | 也有人反驳：不 review PR 是目标，不是现状；两边都有立场 |
| 中文媒体 | 二手转述 | 2,500 PR / 月、信任曲线、从人肉传声筒到抽身 | 数字自报，未独立审计；文章可能付费墙 |

保留意见集中在两处：**成本**（小任务不值得）和**维护**（文档会过时）。这两条都不是"它没用"，是"别用错场景"。

## 他们是谁

- **Theo**：T3 Stack / create-t3-app 的作者，t3.gg 的开发者频道主。他的评价风格是先讲 tradeoff，再给结论；所以他说"underrated gem"时，后面紧跟的是"别照单全收"。
- **Flavio Copes**：意大利软件工程师，flaviocopes.com 的教程作者，写过《The JavaScript Handbook》。他不是 AI 工具博主，长年在写 Web 开发教程；他的保留意见来自实际项目，不是评测流量。
- **Damon Chen**：Testimonial（testimonial.to）的创始人/CEO，独立开发者。他的例子是单点：把 CWV 截图丢进 Cursor，开 `/poteto-mode`，指标全绿。
- **Kayvane**：kayvane.com 的技术博主，从"skill orchestration"的角度拆 pstack；他看重的是 shape（orchestrator / playbook / principle 三层）和 principle 层的可扩展性，而不是单个 skill。
- **Matt Pocock**：TypeScript 教育者，Total TypeScript 的作者；也做开发者访谈，访谈过 Poteto。他的保留意见针对"文档会过时"，不是说 pstack 的方法不对。
- **Rob Shocks**：做 agent skills 对比的 YouTube 创作者；他把 pstack 和 Matt Pocock、Addy Osmani 的 skills 放在一起比较，结论是"仪式要配风险"。
- **Zenn 作者（jnst）**：Zenn 上的开发者，写了 pstack 的逐条解读；那是教程，不是使用报告。
- **中文媒体**：香港经济日报专栏作者邓进一（RhinoX CTO）；V2EX 和 HN 是匿名社区讨论，身份不重要，立场和样本更重要。
- **Poteto（Lauren Tan）**：pstack 作者。仓库 README 自述在 Meta、Netflix、Cursor 工作，React core team；外部资料另有 xAI/SpaceX 说法，仓库没有确认。**用仓库，不用人物传记。**

## pstack 自己没强调、但外面先看到的三个洞察

1. **验证是限制步骤，不是并行。** README 最响的口号是 fearless parallelism；Poteto 自己的长文却说，验证才是 software development 的 limiting step。外部读者（Flavio、Rob）也是按这个标准决定什么时候用它：深度调查、对抗评审、真实运行时证据可以上；小改动不必。
2. **它是一套管理方法，不是 prompt 包。** Poteto 借 Andy Grove 的早餐工厂讲瓶颈、吞吐、质检和管理杠杆；外部 wiki 把它概括成"信任阶梯"和"厨房隐喻"。这些名字不是 pstack 的词，但它们指出了一个 repo 没放在首页的事实：你管的是一支 agent 团队，不是一段 prompt。
3. **每个重复失败都变成结构。** pstack 的起源不是"设计一个框架"，是"把每次反复出现的失败写成一个 skill"：先复现、再修；先写失败测试；先看 blast radius；先比较候选；先抓 before/after。外部读者（kayvane、Theo）最看重的往往也是这一层，而不是某个单点 skill。

还有一个对产品经理最重要的：**verification skill 让不写代码的人也能验证。** 这不是外部评价里的高频词，但它是 pstack 对非工程背景操作者最大的杠杆。

## 哪些是误读

**"2,500 个 PR / 月"不能当基准。** 这是自报数字，没有独立审计；Poteto 自己在 8 月说 1,000、9 月说 2,000，媒体和访谈里出现 2,500。数字在变，统计口径也不清楚；她还说过大部分是维护性改动。pstack 自己的 `principle-explain-the-number` 就是拦这类数字的规则。

**"SpaceX AI 工程师"是外部说法。** 仓库 README 写的是 Meta、Netflix、Cursor；外部 wiki / 媒体有别的雇主说法。**用仓库，不用人物传记。** 她的雇主不改变这套 skill 的行为。

**"trust ladder / 厨房隐喻"不是 pstack 的术语。** 它们是外部观察者的概括，能帮助理解，但不能当成 pstack 的机制名，也不该写进 prompt 里当命令。

**"四十多个 skill、十几个 playbook"是旧版本。** 当前是 60 个 skill、22 个 playbook；外部教程和移植大多停在更早的版本。读到数字先当它过时，以仓库当前状态为准。

## 怎么用这些回声

1. **用保留意见改文档，不要辩护。** "文档会过时"是维护问题；`maintain-verification-skill` 和 `check_docs.py` 就是答案。
2. **别照单全收。** Theo 的原话很重：盲目复制别人的 setup，就像花钱买一个代码模板。用 `automate-me`、`fork`、`correct` 改成你自己的。
3. **按任务选。** 深度调查、对抗评审、真实运行时证据、需要审计的长任务，值得上；小、可逆、单文件的改动，直接用单 skill 或手工做。

## 一句话

外部回声最有价值的地方，不是给 pstack 打分，是把它自己没放在首页的三个判断翻出来：验证是瓶颈，管理是框架，重复失败要变成结构。

## 继续阅读

- [pstack 的思考精髓是什么](../06_what-is-the-essence/answer.md)
- [外部回声：来源、强度与误读](../../_digest/landscape/pstack-reception.md)
- [反面的声音](../../_digest/landscape/critiques.md)
- [同类做法](../../_digest/landscape/alternatives.md)
- 源码：[`README.md`](../../README.md)、[`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)
