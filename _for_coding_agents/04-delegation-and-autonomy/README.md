# 04-delegation-and-autonomy/ — 子代理委派、并发拓扑与长程容错

> **定位与可拷贝性**：本目录可直接整体拷贝到任意外部业务仓使用，**零外部本地路径依赖**（包内仅互链 `BRIEF.md` 与 `ideas-and-source-map.md`），不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：组织多子代理协作、并行分片/竞优/证伪三拓扑、长程指标冲刺与无人值守过夜容错、双记录上下文召回、安全暂停与跨会话接手，以及只追加 `decisions.tsv` 审计轨。不覆盖单线程日常设计排障（见 `01-design-and-execution`）、单 PR 真表面验证与栈合入（见 `02-verification-and-trust`）、仓库规则升维与消融（见 `03-anti-entropy-and-harness`）。

## 包内读物

| 文件 | 怎么用 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主读物（可单独复制粘贴）**：4 条分布式节点公理 + 5 类委派/并发/长程/交接状态下的心法与暗坑 + 跨 Harness 可搬运原语 + 主动留白与反面躲避 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **深挖与追问 companion（不重复 `BRIEF.md` 正文）**：§1 边角细则与可选上游源码直链 · §2 跨 Harness 降级损失 · §3 权衡张力轴与 5 个启发式追问 |

## 可选深挖：上游 pstack 源码参考（GitHub）

> 不点开以下链接，本包内容也已完整自包含；仅在想对照原始英文条款时按需查阅。

- 核心 Skill：[`poteto-mode`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) · [`worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md) · [`swarm`](https://github.com/cursor/plugins/blob/main/pstack/skills/swarm/SKILL.md) · [`arena`](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md) · [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) · [`recall`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md) · [`ketchup`](https://github.com/cursor/plugins/blob/main/pstack/skills/ketchup/SKILL.md)
- 核心 Playbook：[`autonomous-run.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md) · [`autopilot-full.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-full.md) · [`autopilot-stack.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) · [`hillclimb.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md) · [`pause-safely.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/pause-safely.md) · [`session-pickup.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/session-pickup.md)
- 核心 Principle：[`guard-the-context-window`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md) · [`never-block-on-the-human`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-never-block-on-the-human/SKILL.md) · [`separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) · [`make-operations-idempotent`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md)
