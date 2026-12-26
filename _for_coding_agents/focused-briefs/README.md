# focused-briefs/ — 单任务高频专项单页（可单文件拷走 · 持续新增主入口）

> **定位**：面向外部 Coding Agent 的**单文件直取池**。每份单页都是 **100% 自包含、零本地相对链接、无 YAML frontmatter、无 SVG** 的独立 Markdown 文件，可直接单个文件拷贝到任意外部业务仓或粘贴进上下文使用；文末仅附可选公开上游 GitHub URL 供深挖。同时，这里也是 `_for_coding_agents/` **持续吸纳新思想、新技法与新实战切片的默认落位区**。

## 现有专项单页

| 专项单页 | 状态 | 什么症状下只取这一页 | 可选深挖上游核心源码 |
|---|---|---|---|
| [`stop-recurring-agentic-bugs.md`](stop-recurring-agentic-bugs.md) | `live-with-pending` | 边角 Bug 修完又冒、Agent 反省总往文档补软提醒、确定性周边与 LLM 概率问题混为一锅 | [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`attack-the-premise`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · [`eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| [`prune-bloated-agent-docs.md`](prune-bloated-agent-docs.md) | `live-with-pending` | `AGENTS.md` / `CLAUDE.md` / Rules / Skills 越写越厚却不管用，想瘦身又怕误删运维/安全红线 | [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) |
| [`falsification-code-review.md`](falsification-code-review.md) | `live-with-pending` | 要对重要 diff 或争议设计做高信噪比评审，彻底摆脱风格嘴炮与模糊风险清单 | [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) · [`no-comments`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) |
| [`build-real-surface-verification.md`](build-real-surface-verification.md) | `live-with-pending` | 陌生仓库只有假 Mock 单测，需要从零建立冷启动 Agent 可一键驱动真实应用的验证基建与 `feature map` | [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`prove-it-works`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) · [`benchmark-checklist`](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md) |
| [`sharpen-and-reframe-before-coding.md`](sharpen-and-reframe-before-coding.md) | `live-with-pending` | 需求问浅了、领域术语叫不准、怕被抽象大词带进空泛演讲，想动手前先把问题拉深（更深不更大） | [`sharpen`](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) · [`reframe`](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) · [`prototype.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md) |
| [`shape-data-and-evals-not-how.md`](shape-data-and-evals-not-how.md) | `live-with-pending` | 开发智能体时大量精力陷在抠中间的 `How`（长步骤 prompt、满屏 `if/else`、脆 Mock 测试），想把重心迁回两头的数据形状、Schema 边界与不可作弊的验收契约 | [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) |

## 如何在这里持续增加、晋级与淘汰内容

1. **新增（Add）**：每提炼出一条跨仓高复用、面向外部 Coding Agent 的清晰思想，在此扁平新建 `<kebab-slug>.md`（**零本地相对链**、无 frontmatter、无 SVG、至少附 1 条公开上游 GitHub URL），并在上表补 1 行症状触发索引。
2. **晋级（Promote）**：在外部业务仓实跑走查并砍净无增益废话后，在本表将状态由 `live-with-pending` 改为 `live`；当 ≥3 篇正交于现有 4 包的同主题单页反复被同时投喂时，再合并升格为新稳态包。
3. **淘汰（Retire）**：当某条思想已被新一代模型默认内化，或上游已删除且不再成立时，直接合并或删除；每次增改必跑 `python3 _digested/07_doc-checker/check_docs.py`（`0 finding(s)`）。
