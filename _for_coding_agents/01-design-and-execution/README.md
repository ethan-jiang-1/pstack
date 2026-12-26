# 01-design-and-execution/ — 日常理解、定形状、安全重构与去噪

> **定位与可拷贝性**：本目录可直接整体拷贝到任意外部业务仓使用，**零外部本地路径依赖**（包内仅互链 `BRIEF.md` 与 `ideas-and-source-map.md`），不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：动手前澄清与拉深问题、读码溯因与影响面证明、跨边界定形状与一次性原型决策、安全重构、科学排障与二连败打前提、最小 diff 实现、去坏注释与去 AI 腔。不覆盖独立验证基建与栈合入（见同套 `02-verification-and-trust`）、仓库长期规则升维与盲测消融（见 `03-anti-entropy-and-harness`）、多子代理与过夜容错（见 `04-delegation-and-autonomy`）。

## 包内读物

| 文件 | 怎么用 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主读物（可单独复制粘贴）**：4 条核心思考框架 + 6 类日常研发状态下的操作心法与暗坑 + 跨 Harness 可搬运原语 + 主动留白与反面躲避 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **深挖与追问 companion（不重复 `BRIEF.md` 正文）**：§1 边角细则与可选上游源码直链 · §2 跨 Harness 降级损失 · §3 权衡张力轴与 5 个启发式追问 |

## 可选深挖：上游 pstack 源码参考（GitHub）

> 不点开以下链接，本包内容也已完整自包含；仅在想对照原始英文条款时按需查阅。

- 核心 Skill：[`sharpen`](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) · [`reframe`](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) · [`how`](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md) · [`why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) · [`architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md) · [`tdd`](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) · [`no-comments`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) · [`unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) · [`technical-writing`](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md) · [`agents/comment-sicko.md`](https://github.com/cursor/plugins/blob/main/pstack/agents/comment-sicko.md)
- 核心 Playbook：[`bug-fix.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md) · [`feature.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md) · [`refactoring.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md) · [`prototype.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md) · [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md)
- 核心 Principle：[`laziness-protocol`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md) · [`attack-the-premise`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`fix-root-causes`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md) · [`minimize-reader-load`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md)
