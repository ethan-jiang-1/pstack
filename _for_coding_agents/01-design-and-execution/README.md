# 01-design-and-execution/ — 日常理解、定形状、安全重构与去噪

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：动手前拉深问题、读码溯因与影响面证明、跨边界定形状与一次性原型、安全重构、科学排障与打前提、去坏注释与去 AI 腔。不覆盖独立验证与栈合入（见 `02-verification-and-trust`）、仓库长期升维与消融（见 `03-anti-entropy-and-harness`）、多子代理与过夜容错（见 `04-delegation-and-autonomy`）。

## 包内读物

| 文件 | 角色 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主宪章简报（可单贴）**：锋利立场 + 各状态硬动作 + 红灯诊断镜 + 真实失灵边界 + 渐进深挖指针 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion**：边角细则与触发深挖链 · 跨 Harness 降级损失 · 刺痛盲区的反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **需求问浅或词不达意，想看完整的四问拉深与邻域借词核链协议** → [`sharpen`](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) · [`reframe`](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) · [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md)
- **要核对双形状架构、状态机建模、边界解析与体验优先的原始硬规则** → [`architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`experience-first`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-experience-first/SKILL.md)
- **要跑一次性多变体原型、安全重构顺序提交，或科学排障与二连败打前提** → [`prototype.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md) · [`refactoring.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md) · [`bug-fix.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md) · [`attack-the-premise`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md)
- **要追历史动机、证明改动安全依赖的单条承重事实，或严苛清理坏注释与 AI 腔** → [`why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) · [`no-comments`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) · [`agents/comment-sicko.md`](https://github.com/cursor/plugins/blob/main/pstack/agents/comment-sicko.md) · [`unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md)
