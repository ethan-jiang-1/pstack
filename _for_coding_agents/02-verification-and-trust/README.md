# 02-verification-and-trust/ — 独立验证、实跑证伪与安全合入

> **定位与可拷贝性**：本目录可直接整体拷贝到任意外部业务仓使用，**零外部本地路径依赖**（包内仅互链 `BRIEF.md` 与 `ideas-and-source-map.md`），不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：作者与裁判物理隔离、把真实运行面验证做成仓库基建、实跑证伪式对抗评审、性能七口诀与七问、PR 守护与评论防注入、基于 `git patch-id` 的栈式合入，以及高危不变量的低门槛形式验证。不覆盖日常代码形状设计（见 `01-design-and-execution`）、仓库规则升维与文档消融（见 `03-anti-entropy-and-harness`）、多子代理与过夜容错（见 `04-delegation-and-autonomy`）。

## 包内读物

| 文件 | 怎么用 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主读物（可单独复制粘贴）**：4 条信任公理 + 6 类验证/评审/性能/PR 守护/栈合入/形式验证状态下的心法与暗坑 + 跨 Harness 可搬运原语 + 主动留白与反面躲避 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **深挖与追问 companion（不重复 `BRIEF.md` 正文）**：§1 边角细则与可选上游源码直链 · §2 跨 Harness 降级损失 · §3 权衡张力轴与 5 个启发式追问 |

## 可选深挖：上游 pstack 源码参考（GitHub）

> 不点开以下链接，本包内容也已完整自包含；仅在想对照原始英文条款时按需查阅。

- 核心 Skill：[`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) · [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) · [`benchmark-checklist`](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md) · [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md) · [`maintain-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-formal-verification-skill/SKILL.md) · [`statechart`](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md)
- 核心 Playbook：[`shipping.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md) · [`babysit.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/babysit.md) · [`perf-issue.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/perf-issue.md) · [`visual-parity.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/visual-parity.md) · [`runtime-forensics.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) · [`trace-forensics.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/trace-forensics.md)
- 核心 Principle：[`prove-it-works`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) · [`explain-the-number`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md) · [`sequence-verifiable-units`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md)
