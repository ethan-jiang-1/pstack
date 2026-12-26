# 03-anti-entropy-and-harness/ — 仓库长期防退化、门禁升维与规则演进

> **定位与可拷贝性**：本目录可直接整体拷贝到任意外部业务仓使用，**零外部本地路径依赖**（包内仅互链 `BRIEF.md` 与 `ideas-and-source-map.md`），不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：面向“仓库越改越乱、同类 Bug 反复复发、`AGENTS.md` / Skill 膨胀失效、Eval 考场泄题自嗨、多步关键流程老被跳过”五类长期治理难题。不覆盖单次日常设计排障（见 `01-design-and-execution`）、单 PR 真表面验证与栈合入（见 `02-verification-and-trust`）、多子代理并发与过夜容错（见 `04-delegation-and-autonomy`）。

## 包内读物

| 文件 | 怎么用 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主读物（可单独复制粘贴）**：4 条反退化公理 + 5 类治理状态下的心法与暗坑 + 跨 Harness 可搬运原语 + 主动留白与反面躲避 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **深挖与追问 companion（不重复 `BRIEF.md` 正文）**：§1 边角细则与可选上游源码直链 · §2 跨 Harness 降级损失 · §3 权衡张力轴与 5 个启发式追问 |

## 可选深挖：上游 pstack 源码参考（GitHub）

> 不点开以下链接，本包内容也已完整自包含；仅在想对照原始英文条款时按需查阅。

- 核心 Skill：[`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) · [`automate-me`](https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md) · [`figure-it-out`](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md) · [`poteto-mode`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md)
- 核心 Playbook：[`eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) · [`authoring-a-skill.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md)
- 核心 Principle：[`encode-lessons-in-structure`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) · [`migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · [`attack-the-premise`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md)
