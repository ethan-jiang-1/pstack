# 02-verification-and-trust/ — 独立验证、实跑证伪与安全合入

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：作者与裁判隔离、真表面验证基建、实跑证伪评审、性能七口诀与七问、PR 守护与评论防注入、`git patch-id` 栈式合入与形式验证。不覆盖日常设计排障（见 `01-design-and-execution`）、仓库规则升维与盲测消融（见 `03-anti-entropy-and-harness`）、多子代理与过夜容错（见 `04-delegation-and-autonomy`）。

## 包内读物

| 文件 | 角色 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主宪章简报（可单贴）**：信任立场 + 各状态硬动作与精确命令 + 红灯诊断镜 + 真实失灵边界 + 渐进深挖指针 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion**：边角细则与触发深挖链 · 跨 Harness 降级损失 · 刺痛盲区的反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **要从零给陌生应用建冷启动 `verify-<app>` 与 `feature map`（含替身环境未验证步骤标注规则）** → [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md)
- **要跑多模型实跑证伪评审，或查单承重事实的五级确信脚本规范** → [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md)
- **要拿性能七口诀完整顺序、七问基准审计细则与 `explain-the-number` 噪底判定** → [`perf-issue.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/perf-issue.md) · [`benchmark-checklist`](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md) · [`explain-the-number`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md)
- **要查 `babysit` 三模式/bot 评论防注入命令，或 `shipping` 的 `git patch-id` 去噪构建等价与回读状态机** → [`babysit.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/babysit.md) · [`shipping.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md)
- **要给并发竞态/状态机建低门槛形式验证、同步漂移四态判定与 Mermaid 状态图翻译** → [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md) · [`maintain-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-formal-verification-skill/SKILL.md) · [`statechart`](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md)
