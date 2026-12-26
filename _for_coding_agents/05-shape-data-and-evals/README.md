# 05-shape-data-and-evals/ — 围绕两头数据、Schema 与验收做文章，放手中间的 How

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：`01`–`04` 按研发阶段分工，本包是正交的**高杠杆主脊**，**同时覆盖两类工程——传统软件开发与智能体系统开发**。两者遵从同一条公理，但在智能体里后果放大十倍：把 80% 精力迁离脆弱易折旧的中间 `How`（手写十步 prompt、多步散文编排、满屏防御判空、脆 Mock 单测），全部押在**左头（传统软件的边界 Schema 与构造式领域模型 + 智能体的派活/回执/工具/上下文指针/执行态 Schema）**、**中间底座（确定性进脚本、判断靠命名原则审计、放手前过 4 条信任前置）**与**右头（双编辑行为契约、`explain-the-number`、零泄题 Eval 与冻结谓词）**。不替代日常重构/排障全流（见 `01-design-and-execution`）、栈式 PR 合入（见 `02-verification-and-trust`）、文档盲测消融（见 `03-anti-entropy-and-harness`）或过夜多 PR 并发编排（见 `04-delegation-and-autonomy`）。

## 包内读物（按分支渐进披露）

| 文件 | 角色 | 什么时候读这份 |
|---|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主宪章简报（常驻/单贴入口）** | 每次任务先读：4 条立场、**传统软件 vs 智能体双对照表**、**删掉中间 `How` 后的 6 项精准迁徙表**、实现 How vs 验收防作弊硬分界、6 个红灯诊断镜与三笔定价账 |
| **[`input-data-and-schema.md`](input-data-and-schema.md)** | **左头深挖：传统软件数据建模 × 智能体四类核心 Schema 边界** | 写传统软件接外部脏数据/定 `named data shape`/构造式类型/状态机/幂等写，或开发智能体时锁死派活回执、工具运行面、上下文指针/身份绑定与只追加轨迹 Schema 时读 |
| **[`output-behavior-and-evals.md`](output-behavior-and-evals.md)** | **右头深挖：传统软件行为契约 × 智能体语义防胡说 Eval** | 写或删双编辑行为测试（宁要真命令不要坏单测）、给“Schema 合法但语义可能胡说”的智能体搭零泄题 Eval、审 `explain-the-number` 分数、或冻住循环退出谓词时读 |
| **[`delegation-and-state-schema.md`](delegation-and-state-schema.md)** | **中间底座与执行态：脚本杠杆、去 How 派活、命名原则审计与只追加日志** | 把确定性活抽成脚本、写 5 放 3 删派活与反官僚子代理 kickoff、检验“赢得信任 4 条件”、选探索退路、或搭 `decisions.tsv` 审计轨时读 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion** | 查源码级边角细则、动态语言/单厂商/无 transcript 的跨 Harness 降级补救、核心张力与 3 把动刀前反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **要核对短视 Agent 公理、守卫合法性判据、构造式 TS 范例与派码前先定 `named data shape`** → [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`fix-root-causes`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md) · [`playbooks/feature.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md) · [`typescript-best-practices/references/patterns.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/references/patterns.md)
- **要查确定性脚本杠杆、派活 5 放 3 删、反官僚子代理、命名原则转向与放手前 4 条信任前置** → [`build-the-lever`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md) · [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md) · [`docs/guide/07-overnight.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) · [`docs/guide/08-principles.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md)
- **要核对双编辑行为测、宁要真命令不凑坏单测、`explain-the-number` 管 Eval 分数、盲测 Eval 与只追加 `decisions.tsv`** → [`test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · [`tdd`](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) · [`explain-the-number`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md) · [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) · [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
