# `_for_coding_agents/` — 面向外部 Coding Agent 的可拷走 pstack 思想包

> **定位**：[`_digested/`](../_digested/README.md)、[`_faq_on_digested/`](../_faq_on_digested/README.md)、[`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md) 三层写给**人类读者**；本目录写给**正在外部业务仓干活的 Coding Agent**（不论 Claude Code、Codex、Cursor、Antigravity 还是 Pi，无需安装 pstack、无需挂载整个本仓）。每个稳态包目录和每份 `focused-briefs/<slug>.md` 均 **100% 自包含可拷走、零越界本地链**，文末仅附带触发情境的公开上游 GitHub 深挖指针。

---

## 一、按工作形态选包（6 个可整目录拷走的稳态包）

| 稳态包 | 状态 | 适用什么工程任务 | 吸纳的 pstack 核心思想 | 给外部 Agent 的入口 |
|---|---|---|---|---|
| **[`01-design-and-execution/`](01-design-and-execution/README.md)** | `live-with-pending` | **日常理解、定形状、安全重构、实现、调试与去噪** | `sharpen` / `reframe` / `how` / `why` / `blast-radius` / `architect` / `prototype` vs `feature` / `refactoring` / `bug-fix` / `tdd` / `no-comments` / `unslop` / `experience-first` 等核心原则 | [`BRIEF.md`](01-design-and-execution/BRIEF.md) · [`深挖与追问`](01-design-and-execution/ideas-and-source-map.md) |
| **[`02-verification-and-trust/`](02-verification-and-trust/README.md)** | `live-with-pending` | **独立验证、实跑证伪评审、性能口诀与七问、PR 守护、栈合入与形式验证** | 非作者 verdict / `prove-it-works` / `create-verification-skill` 与 `feature map` / `interrogate` / 性能七口诀与 `explain-the-number` / `babysit` 评论防注入 / `shipping`（`git patch-id` 与底部连续段）/ 形式验证与 `statechart` | [`BRIEF.md`](02-verification-and-trust/BRIEF.md) · [`深挖与追问`](02-verification-and-trust/ideas-and-source-map.md) |
| **[`03-anti-entropy-and-harness/`](03-anti-entropy-and-harness/README.md)** | `live-with-pending` | **仓库长期防退化、根治重复错、瘦身 `AGENTS.md` / Skill、防泄题 Eval 与显式工作流** | `correct` 短视 Agent 公理与四阶升维 / `migrate-callers-then-delete-legacy-apis` / `no-prose` 注意力税与盲测消融 / `eval` 防泄题 / `reflect` / 显式路由与 `automate-me` | [`BRIEF.md`](03-anti-entropy-and-harness/BRIEF.md) · [`深挖与追问`](03-anti-entropy-and-harness/ideas-and-source-map.md) |
| **[`04-delegation-and-autonomy/`](04-delegation-and-autonomy/README.md)** | `live-with-pending` | **多子代理委派、三并发拓扑、长程/过夜容错、双记录上下文召回与交接** | `guard-the-context-window` / `never-block-on-the-human` / `separate-before-serializing-shared-state` / Fresh 反沉没锚定 / `worker.md` 反官僚 / `swarm`·`arena`·`interrogate` 三拓扑 / `autopilot-full`·`autopilot-stack` / `hillclimb` / `show-me-your-work` / `recall` | [`BRIEF.md`](04-delegation-and-autonomy/BRIEF.md) · [`深挖与追问`](04-delegation-and-autonomy/ideas-and-source-map.md) |
| **[`05-shape-data-and-evals/`](05-shape-data-and-evals/README.md)** | `live-with-pending` | **同时覆盖传统软件与智能体系统：围绕两头 Data/Schema 与验收做文章，放手中间的 How** | 传统软件边界 Schema 与构造式建模 + 智能体四类核心 Schema（派活回执/工具运行面/上下文指针与内容绑定/只追加轨迹） / 短视 Agent 防投毒与守卫合法性 / `build-the-lever` 确定性进脚本 / 命名原则反口号审计 / 赢得信任 4 条件 / 双编辑标尺与 `explain-the-number` / 零泄题 `eval` 与冻结谓词 | [`BRIEF.md`](05-shape-data-and-evals/BRIEF.md) · [`左头`](05-shape-data-and-evals/input-data-and-schema.md) · [`右头`](05-shape-data-and-evals/output-behavior-and-evals.md) · [`中间与状态`](05-shape-data-and-evals/delegation-and-state-schema.md) · [`深挖与追问`](05-shape-data-and-evals/ideas-and-source-map.md) |
| **[`06-progressive-disclosure-and-discoverability/`](06-progressive-disclosure-and-discoverability/README.md)** | `live-with-pending` | **渐进式披露、Fresh Agent 短路径发现、反重型 Spec 校准与抽象/目录扁平边界** | 四层按需装载与 Turn-0 防路由遮蔽（59/60 手动锁、`paths:`、`references/`、`scripts/`、主线程指针） / Poteto“代码即最优 Spec”源码校准与 `prototype`·`multi-phase-plan` 用完即删 / `/how`·`/why`·`/recall`·`session-pickup` 冷启动四短路径 / `verify-<app>` `feature map` 与形式验证同步 SHA 冷读活地图 / `minimize-reader-load` 30 秒溯源尺、反多余抽象与两层扁平索引边界 | [`BRIEF.md`](06-progressive-disclosure-and-discoverability/BRIEF.md) · [`渐进装载`](06-progressive-disclosure-and-discoverability/progressive-loading-and-harness.md) · [`反重型 Spec 与冷读地图`](06-progressive-disclosure-and-discoverability/code-over-spec-and-fresh-discovery.md) · [`抽象深度与布局`](06-progressive-disclosure-and-discoverability/abstraction-depth-and-layout.md) · [`深挖与追问`](06-progressive-disclosure-and-discoverability/ideas-and-source-map.md) |

---

## 二、单文件直取池：`focused-briefs/`（持续承接新内容的唯一索引入口）

只想解决一个高频尖锐问题、或只拷单个文件进目标仓时，从 **[`focused-briefs/README.md`](focused-briefs/README.md)** 按症状单挑 1 份即可（全部单页均零本地相对链；本页不重复抄全表以防漂移）。

---

## 三、怎么拷出去或递给外部仓库的 Coding Agent？

| 用法 | 适用场景 | 做法 |
|---|---|---|
| **用法 A · 整包拷贝到目标仓（推荐）** | 目标业务仓会反复遇到这一类工程问题 | 直接拷贝整个 `<包名>/` 目录（基础 3 个 MD + 可选同目录分支深挖页，零越界本地链）；告诉对方 Agent：先读 `BRIEF.md`，撞到具体分支再按指针拉同目录深挖页与 `ideas-and-source-map.md`。 |
| **用法 B · 单文件拷贝 / 粘贴** | 一次性单任务，不想引入多余上下文 | 直接拷贝或粘贴目标包的 `BRIEF.md`，或 `focused-briefs/<slug>.md`。正文直接进判断，零外部依赖。 |

### 复合任务的常见拼装（避免重叠灌噪声）

- **开发智能体或重塑数据/验收边界（戒掉抠中间 `How`）**：直接整包拷 `05-shape-data-and-evals/`；如还需仓库长期防退化，再配 `03-anti-entropy-and-harness/`。
- **给业务仓建低污染 Harness、砍掉重型 Spec 并让 Fresh Agent 短路径找准代码**：直接整包拷 `06-progressive-disclosure-and-discoverability/`；要做大刀阔斧的规则文档 3×3 盲测瘦身，再配 `03-anti-entropy-and-harness/`。
- **从零做高风险特性并安全合入**：拷 `01-design-and-execution/` + `02-verification-and-trust/`。
- **反复出同类 Bug 且规则文档发胖**：整仓系统治理只拷 `03-anti-entropy-and-harness/`；轻量单刀只拷 `focused-briefs/stop-recurring-agentic-bugs.md` + `focused-briefs/prune-bloated-agent-docs.md`（二选一，勿叠加）。
- **夜间多 PR 并行推进与栈落地**：拷 `04-delegation-and-autonomy/` + `02-verification-and-trust/`。
- **排查性能优化水分或 Eval 失真**：拷 `02-verification-and-trust/` + `03-anti-entropy-and-harness/`。

---

## 四、质量把控：宪章水准四把尺（收稿与打回标准）

后续不断往这里加新内容（默认先落 [`focused-briefs/`](focused-briefs/README.md)）时，用下面四把尺直接判收还是打回：

| 维度 | 过线标准（宪章水准） | 直接打回（反例） |
|---|---|---|
| **鲜明** | 开篇一句亮出锋利判断，敢直接点破精力错配与反常识取舍 | 四平八稳、“一方面…另一方面…因地制宜平衡”的端水腔 |
| **简洁** | 每句话都能改变外部 Agent 下一步的真实动作；零套话、零包装开场 | 重复模型默认常识（“写出高质量代码、做好测试”）、节间复述、照抄 `SKILL.md` |
| **有启发** | 给红灯诊断镜、真正刺痛盲区的反问刀与带触发情境的渐进深挖指针 | 一二三死板 SOP、机械勾选“我有没有…”问卷、文末堆一排裸链接 |
| **自包含与克制** | 拷走即用、零越界本地链，同时写清这套思想真正的失灵盲区 | 必须跳回本仓才能看懂，或把重武器包装成放之四海而皆准的银弹 |

- 完整落位、淘汰与门禁规则见 **[`AGENTS.md`](AGENTS.md)**；每次增改必跑 `python3 _digested/07_doc-checker/check_docs.py`（自动校验无越界本地链、公开上游 GitHub URL 与本地源码一致、无 frontmatter / 无 SVG、零禁词）。
