# `_for_coding_agents/` — 面向外部 Coding Agent 的可拷走 pstack 思想包

> **为什么单设第 4 个下划线目录，且按“可整包 / 单文件直接拷走”设计**：
> - [`_digested/`](../_digested/README.md)、[`_faq_on_digested/`](../_faq_on_digested/README.md)、[`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md) 三层面向**人类读者**（带大量 SVG 图解与站内互链）；
> - **`_for_coding_agents/`** 面向**外部业务仓里的 Coding Agent**（无论 Claude Code、Codex、Cursor、Antigravity 还是 Pi，**无需安装 pstack，无需挂载整个本仓**）。
> - **核心设计原则——宪章水准 × 100% 自包含可拷走**：
>   1. **宪章水准（鲜明、简洁、有启发，严禁四平八稳）**：本目录不收面面俱到的教科书总结，也不收谁都不得罪的“既要又要”废话——每篇都直接亮出鲜明立场、指出最痛的反模式红灯、给出可反问自己的诊断刀与硬边界，只留能实质改变 Coding Agent 下一步动作的高密度信号。
>   2. **100% 自包含可拷走**：每个稳态包目录（`01-*` ~ `04-*`）和每份 `focused-briefs/<slug>.md` 都可以**直接拷贝到任意其他仓库或上下文中使用**，内部不留会断裂的 `../` 本地依赖；所有关键机理、边角规则、跨 harness 落地法与克制边界都在包内/页内写深写透，仅在可选深挖处附公开上游 GitHub URL。

---

## 一、按工作形态选包（4 个可整目录拷走的稳态包）

| 稳态包 | 状态 | 适用什么工程任务 | 吸纳的 pstack 核心思想 | 给外部 Agent 的入口 |
|---|---|---|---|---|
| **[`01-design-and-execution/`](01-design-and-execution/README.md)** | `live-with-pending` | **日常理解、定形状、安全重构、实现、调试与去噪** | `sharpen` / `reframe` / `how` / `why` / `blast-radius` / `architect` / `prototype` vs `feature` / `refactoring` / `bug-fix` / `tdd` / `no-comments` / `unslop` / 核心 `principle-*` | [`BRIEF.md`](01-design-and-execution/BRIEF.md) · [`深挖与追问`](01-design-and-execution/ideas-and-source-map.md) |
| **[`02-verification-and-trust/`](02-verification-and-trust/README.md)** | `live-with-pending` | **独立验证、实跑证伪评审、性能口诀与七问、PR 守护、栈合入与形式验证** | 非作者 verdict / `prove-it-works` / `create-verification-skill` 与 `feature map` / `interrogate` / 性能七口诀与 `benchmark-checklist` / `babysit` 评论防注入 / `shipping`（`git patch-id` 与底部连续段）/ 形式验证与 `statechart` | [`BRIEF.md`](02-verification-and-trust/BRIEF.md) · [`深挖与追问`](02-verification-and-trust/ideas-and-source-map.md) |
| **[`03-anti-entropy-and-harness/`](03-anti-entropy-and-harness/README.md)** | `live-with-pending` | **仓库长期防退化、根治重复错、瘦身 `AGENTS.md` / Skill、防泄题 Eval 与显式工作流** | `correct` 短视 Agent 公理与四阶升维 / `encode-lessons-in-structure` / `migrate-callers-then-delete-legacy-apis` / `no-prose` 盲测消融 / `eval` 防泄题 / `reflect` / 显式路由与 `automate-me` | [`BRIEF.md`](03-anti-entropy-and-harness/BRIEF.md) · [`深挖与追问`](03-anti-entropy-and-harness/ideas-and-source-map.md) |
| **[`04-delegation-and-autonomy/`](04-delegation-and-autonomy/README.md)** | `live-with-pending` | **多子代理委派、三并发拓扑、长程/过夜容错、双记录上下文召回与交接** | `guard-the-context-window` / `never-block-on-the-human` / `separate-before-serializing-shared-state` / Fresh 优先 / `worker.md` 零私加 bar / `swarm`·`arena`·`interrogate` 三拓扑 / `autopilot-full`·`autopilot-stack` / `autonomous-run` / `hillclimb` / `show-me-your-work` / `recall` | [`BRIEF.md`](04-delegation-and-autonomy/BRIEF.md) · [`深挖与追问`](04-delegation-and-autonomy/ideas-and-source-map.md) |

---

## 二、单文件直取池：`focused-briefs/`（持续承接新内容的唯一索引入口）

当你只想解决某一个高频尖锐问题、或想把单份文件直接拷进目标仓时，从 **[`focused-briefs/README.md`](focused-briefs/README.md)** 按症状单挑 1 份单页即可。

- **单一真相索引**：所有单页均零本地相对链、可单文件拷走；全部专项单页（含未来持续新增的新内容）统一只在 [`focused-briefs/README.md`](focused-briefs/README.md) 登记维护，本页不重复抄表以防漂移。

---

## 三、怎么拷出去或递给外部仓库的 Coding Agent？

| 用法 | 适用场景 | 做法 |
|---|---|---|
| **用法 A · 整包拷贝到目标仓（推荐）** | 目标业务仓会反复遇到这一类工程问题 | 直接拷贝整个 `<包名>/` 目录（3 个 MD，零越界本地链）；告诉对方 Agent：`BRIEF.md` 是快速思考与状态对策，`ideas-and-source-map.md` 是边角细则、降级损失与启发式追问，按当前任务自主取用。 |
| **用法 B · 单文件拷贝 / 粘贴** | 一次性单任务，不想引入多余上下文 | 直接拷贝或粘贴目标包的 `BRIEF.md`，或 `focused-briefs/<slug>.md`。单页自包含全部关键原则、操作定义与克制边界，无需外部依赖。 |

### 复合任务的常见拼装（避免把重叠内容重复喂进去）

- **从零做高风险特性并安全合入**：拷 `01-design-and-execution/` + `02-verification-and-trust/`。
- **反复出同类 Bug 且规则文档发胖**：整仓系统治理只拷 `03-anti-entropy-and-harness/`；轻量单刀则只拷 `focused-briefs/stop-recurring-agentic-bugs.md` + `focused-briefs/prune-bloated-agent-docs.md`（两者二选一，勿叠加浪费上下文）。
- **夜间多 PR 并行推进与栈落地**：拷 `04-delegation-and-autonomy/` + `02-verification-and-trust/`。
- **排查性能优化水分或 Eval 失真**：拷 `02-verification-and-trust/` + `03-anti-entropy-and-harness/`。

---

## 四、把控质量与持续演进（收稿四把尺）

后续不断往这里加新内容（默认先落 [`focused-briefs/`](focused-briefs/README.md)）时，用下面四把尺直接判收还是打回：

| 维度 | 过线标准（宪章水准） | 直接打回（反例） |
|---|---|---|
| **鲜明** | 开篇一句亮出锋利判断，敢直接点破常见精力错配与反常识取舍 | 四平八稳、“一方面…另一方面…需因地制宜平衡”的端水腔 |
| **简洁** | 每句话都能改变外部 Agent 下一步的真实动作；零套话、零填充 | 重复模型默认常识（“写出高质量代码、做好测试”）、照抄 `SKILL.md` 原文 |
| **有启发** | 给出可照镜子的红灯信号、权衡张力轴或动刀前反问刀，能迁移到陌生仓 | 写成一二三死板 SOP、机械交卷模板或只贴清单不讲分界 |
| **自包含与克制** | 拷走即用、零越界本地链，同时写清这套思想何时失灵、何时不该用 | 必须跳回本仓才能看懂，或把重武器包装成放之四海而皆准的银弹 |

- 完整落位、淘汰与门禁规则见薄门禁卡 **[`AGENTS.md`](AGENTS.md)**；每次增改必跑 `python3 _digested/07_doc-checker/check_docs.py`（自动校验无越界本地链、公开上游 GitHub URL 与本地源码一致、无 frontmatter / 无 SVG、零禁词）。
