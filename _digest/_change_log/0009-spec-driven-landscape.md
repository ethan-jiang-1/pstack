# Sync 0009: spec-first 与同类框架的对比图景

**日期**: 2026-10-22

**上游版本**: `0.15.25`（`plugin.json`），未变化

**同步窗口**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批只改三个下划线目录

## 核心主题

重写 FAQ 17，并给 `_digest/landscape/alternatives.md` 补一层具名对比：SpecKit、OpenSpec、Kiro、Tessl、BMAD、Matt Pocock 的 grill-me、Superpowers。结论不是"pstack 更好"，而是三条路线解决不同的不确定性：spec-first 买意图，追问式买对齐，pstack 买落地收口。

## 结论骨架

| 路线 | 意图放在哪 | 完成怎么收口 | 代表 |
|---|---|---|---|
| spec-first | spec / plan / tasks | 阶段退出、converge、测试 | SpecKit、OpenSpec、Kiro、Tessl、BMAD |
| 对话 / 可组合 | 设计树、计划、子代理 | 对齐 + TDD / code review | grill-me、Superpowers |
| evidence-first | prompt、brief、代码 | 非作者 verdict、patch-id、连续验证段 | pstack |

左上角"spec + 独立 verdict"没有现成工具同时占住：spec 工具不要求非作者裁决，pstack 不消费 spec。要两者兼得，胶水自己写。

## 来源登记

> 规则：只登记本轮实际读过的材料；URL 只在本文件出现；每条都写"它在哪里不成立"。

| 材料 | URL | 类型与强度 | 用来支撑什么 | 它在哪里不成立 |
|---|---|---|---|---|
| SpecKit 文档首页 | https://github.github.io/spec-kit/index.html | 一手规范（官方文档，页面标注 2026-09-28） | SDD / bug fix / idea assessment 三个入口；converge；集成与扩展规模 | 厂商自述；星数、扩展数是自报，不能证明采用质量 |
| SpecKit README | https://github.com/github/spec-kit | 一手规范 | 三条流程与安装方式；SDD 五步 | 同上；README 会随版本变化 |
| SpecKit：What is SDD | https://github.github.io/spec-kit/concepts/sdd.html | 一手规范 | "specifications become executable"；不规定 spec 持久化 | 只证明设计意图，不证明实际效果 |
| SpecKit：Spec Persistence | https://github.github.io/spec-kit/concepts/spec-persistence.html | 一手规范 | flow-back / flow-forward / living spec 三种模型；团队自选 | 三种模型是选项，不是已证实的实践 |
| SpecKit：Bug Fixing | https://github.github.io/spec-kit/guides/bugfix.html | 一手规范 | assess → fix → test；verified / partial / failed；记录证据 | 文档没有要求非作者 verifier；不能据此说它"没有验证" |
| OpenSpec README | https://github.com/Fission-AI/OpenSpec | 厂商自述 | explore / propose / apply / archive；brownfield；30+ 工具；Stores beta；对 SpecKit 的对比 | "更轻"是自我定位，没有独立测量；对比是厂商视角 |
| Matt Pocock skills README | https://github.com/mattpocock/skills | 一手自述（KOL） | 小而可组合；批评 SpecKit / BMAD / GSD "own the process"；grill-me / grill-with-docs / to-spec / implement-spec | 立场鲜明，没有结果数据；他的 skills 也有自己的流程主张 |
| Matt：grilling SKILL | https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md | 一手规范（skill 正文） | 设计树、rounds、frontier；事实 agent 查、决定用户做；frontier 空才开工 | 描述方法，不证明访谈一定带来更好结果 |
| Superpowers README | https://github.com/obra/superpowers | 维护者自述 | 可组合 skills + 方法论；brainstorming → plan → subagent → TDD → review；跨 harness；evidence over claims | 维护者自述；没有独立评测；自动触发也有误触发代价 |
| BMAD README | https://github.com/bmad-code-org/BMAD-METHOD | 维护者自述 | 右尺寸流程；clarify / plan / build / learn；durable context；多 agent；v6 稳定 / v7 alpha | 维护者自述；模块与版本复杂，实际负担未测 |
| Thoughtworks：Understanding SDD | https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html | 独立评测（Birgitta Böckeler，2025-10-15） | Kiro / spec-kit / Tessl 的形态；小 bug 过重；审 Markdown；false sense of control；MDD 类比 | 三个工具、作者有限次试用；不是统计样本；工具之后已变化 |
| Marmelab：Waterfall Strikes Back | https://marmelab.com/blog/2025/11/12/spec-driven-development-waterfall-strikes-back.html | 一手实践批评（2025-11-12） | 瀑布回魂；Markdown madness；double review；false security；brownfield 递减 | 咨询公司立场文；例子来自其团队，带修辞 |
| HN：Spec Kit 讨论 | https://news.ycombinator.com/item?id=45798473 | 社区讨论（42 comments） | "代码仍是事实源"；"决定是做到一半才发现的"；spec-as-source 不现实；TDD 类比 | 匿名/单例居多；不是证据，只代表有人在这样想 |

**未采用/未验证**：Kiro 与 Tessl 的当前形态（官方页面抓取不完整，只用 2025-10 的独立评测，并已在页面标注时间）；SpecKit 的星数与扩展数（只作背景，不写进结论）；任何"某框架提升交付质量"的因果说法。

## 改动清单

| 位置 | 改动 |
|---|---|
| `_faq_on_digest/17.../answer.md` | 重写为三条路线 + 四个瓶颈 + 组合成本 + 代价 |
| `_faq_on_digest/17.../question.md` | 范围改为 spec-first / 追问式 / evidence-first |
| `_faq_on_digest/17.../figures/three-families.svg` | 新图：意图载体 × 完成收口 |
| `_faq_on_digest/README.md` | 17 的结论与边界摘要 |
| `_digest/landscape/alternatives.md` | 具名矩阵、三条路线、社区批评、来源指针 |

## 对 `_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| `landscape/alternatives.md` | 🔴 已改 | 从"四条路线"扩成三条具名路线与对比矩阵 |
| `_change_log/` | 🟡 已改 | 本记录与索引 |

## 对 `_faq_on_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 17 | 🔴 已改 | 结论从"找瓶颈"改为"做错东西 vs 不敢合" |
| README | 🟡 已改 | 17 的结论与边界 |

## 对 `_handbook_for_agent_engineering/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 全部 | 🟢 不涉及 | 手册不引入外部方法 |

## 优先级建议

1. **第一优先**: 无。17 已能回答"为什么不选别的"。
2. **第二优先**: 若以后要写"组合用法"，先确认 pstack 是否愿意消费 spec；目前它不读 spec，组合只能靠 prompt / brief 转译。
3. **可选**: Kiro / Tessl 的当前形态值得在下一个上游周期重查，避免 2025 结论过期。

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 新图通过 XML 解析，并用 `rsvg-convert` 渲染检查
- [x] 外部 URL 只出现在本文件；FAQ 与 landscape 只留判断与指针
- [x] 三个下划线目录以外无改动（脚本 `guard`）
