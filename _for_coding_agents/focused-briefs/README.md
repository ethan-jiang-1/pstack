# focused-briefs/ — 单任务高频专项单页（单文件可拷走 · 持续新增主入口）

> **定位**：面向外部 Coding Agent 的**单文件直取池**。每份单页均 **100% 自包含、零本地相对链接、无 YAML frontmatter、无 SVG**，开篇直接立判断、不写包装套话，文末附带触发情境的公开上游 GitHub 渐进深挖指针，可直接单个文件拷进任意外部业务仓使用。

## 现有专项单页

| 专项单页 | 状态 | 什么症状下只取这一页 | 核心深挖上游源码 |
|---|---|---|---|
| [`shape-data-and-evals-not-how.md`](shape-data-and-evals-not-how.md) | `live-with-pending` | 开发智能体时大量精力陷在抠中间的 `How`（长步骤 prompt、满屏 `if/else`、脆 Mock 测试），想把重心迁回两头的数据形状、Schema 边界与不可作弊的验收契约 | [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) |
| [`stop-recurring-agentic-bugs.md`](stop-recurring-agentic-bugs.md) | `live-with-pending` | 边角 Bug 修完又冒、反省总往文档补软提醒、确定性代码与 LLM 概率问题混为一锅 | [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`attack-the-premise`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · [`eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| [`prune-bloated-agent-docs.md`](prune-bloated-agent-docs.md) | `live-with-pending` | `AGENTS.md` / `CLAUDE.md` / Rules / Skills 越写越厚却不管用，想瘦身又怕误删运维/安全红线 | [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| [`falsification-code-review.md`](falsification-code-review.md) | `live-with-pending` | 要对重要 diff 或争议改动做高信噪比评审，彻底干掉风格嘴炮、想象风险与凑数 nitpick | [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) |
| [`build-real-surface-verification.md`](build-real-surface-verification.md) | `live-with-pending` | 业务仓只有假 Mock 单测，或验证脚本老在“端口监听 / dry-run / 清理吞证 / 缺 seed 凑绿”上造假 | [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`prove-it-works`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) |
| [`sharpen-and-reframe-before-coding.md`](sharpen-and-reframe-before-coding.md) | `live-with-pending` | 需求问浅了、被用户随口归因锚定、领域词叫不准，想在写第一行代码前把问题拉深（更深不更大） | [`sharpen`](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) · [`reframe`](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) · [`prototype.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md) |

## 如何在这里持续增加、晋级与淘汰内容

1. **新增（Add）**：按 [`../AGENTS.md`](../AGENTS.md) 宪章水准扁平新建 `<kebab-slug>.md`（**零本地相对链**、零包装套话、带红灯诊断镜与触发式渐进深挖指针），在本表补 1 行症状路由。
2. **晋级（Promote）**：在外部业务仓实跑走查并砍净无增益废话后，状态由 `live-with-pending` 改为 `live`；当 ≥3 篇正交于现有 4 包的同主题单页反复被同时投喂时，升格合并为新稳态包。
3. **淘汰（Retire）**：被新一代模型默认内化或上游删除且不再成立的条目，直接合并或删除；每次增改必跑 `python3 _digested/07_doc-checker/check_docs.py`（`0 finding(s)`）。
