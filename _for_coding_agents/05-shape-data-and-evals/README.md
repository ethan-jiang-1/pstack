# 05-shape-data-and-evals/ — 围绕两头数据、Schema 与验收做文章，放手中间的 How

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：专门治理“开发智能体或业务系统时，把 80% 精力砸在抠中间 `How`（长步骤 prompt、满屏 `if/else` 判空、脆 Mock 单测、人工逐行盯梢），却放任两头漏风”的根因问题——把精力全部迁回**左头（边界解析、权威 Schema、构造式数据建模、并发隔离与幂等收敛）**、**右头（双编辑行为契约、防作弊验收、零泄题 Eval 与冻结谓词闭环）**以及**中间的去 How 派活与只追加执行态 Schema**。不替代日常重构/排障全流（见 `01-design-and-execution`）、栈式 PR 合入与性能七口诀（见 `02-verification-and-trust`）、仓库文档消融（见 `03-anti-entropy-and-harness`）或过夜多 PR 编排（见 `04-delegation-and-autonomy`）。

## 包内读物（按分支渐进披露）

| 文件 | 角色 | 什么时候读这份 |
|---|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主宪章简报（常驻/单贴入口）** | 每次任务先读：4 条鲜明立场、5 类状态硬动作、实现 How vs 验收防作弊硬分界、6 个红灯诊断镜与 3 道真实失灵边界 |
| **[`input-data-and-schema.md`](input-data-and-schema.md)** | **左头深挖：边界、Schema 与构造式建模** | 接外部脏数据（LLM JSON / Tool / RPC / CLI / DB）、设计领域类型与状态机、消掉内部判空与 `if/else`、处理并发共享写与幂等收敛时读 |
| **[`output-behavior-and-evals.md`](output-behavior-and-evals.md)** | **右头深挖：双编辑标尺、防作弊 Eval 与冻结谓词** | 写或删单测/集成测、搭建零考场泄题的 Agent/Prompt Eval、或给 `hillclimb` / `autonomous-run` 冻住退出谓词与灵敏度校验脚本时读 |
| **[`delegation-and-state-schema.md`](delegation-and-state-schema.md)** | **中间层与执行态：去 How 派活、探索退路与只追加日志** | 写给 Agent/子代理的 prompt 与 kickoff、反制子代理私加门禁、判断何时该先跑 `prototype` / `arena`、或搭 `decisions.tsv` 审计轨时读 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion** | 查源码级边角细则、动态语言（Python/JS）或单厂商模型的跨 Harness 降级补救、核心张力与 3 把动刀前反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **要核对派活“5 项必放 / 3 项必删”与子代理 9 条反官僚纪律的原话** → [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md)
- **要查边界解析、构造式类型、Schema 单源派生、并发隔离与幂等收敛的原始条款与 TS 代码范例** → [`boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`type-system-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`typescript-best-practices/references/patterns.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/references/patterns.md) · [`make-operations-idempotent`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md)
- **要核对双编辑行为测试、零泄题 Eval 盲法、冻结谓词循环与只追加 `decisions.tsv` 完整协议** → [`test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) · [`playbooks/hillclimb.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md) · [`playbooks/autonomous-run.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md) · [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
