# 03-anti-entropy-and-harness/ — 仓库长期防退化、门禁升维与规则演进

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：面向“仓库越改越乱、同类 Bug 反复复发、`AGENTS.md`/Skill 膨胀失效、Eval 考场泄题自嗨、多步流程老被跳过”五类长期治理难题。不覆盖日常设计排障（见 `01-design-and-execution`）、单 PR 验证与栈合入（见 `02-verification-and-trust`）、多子代理与过夜容错（见 `04-delegation-and-autonomy`）。

## 包内读物

| 文件 | 角色 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主宪章简报（可单贴）**：短视 Agent 公理 + 四阶升维/消融/盲测硬动作 + 红灯诊断镜 + 真实失灵边界 + 渐进深挖指针 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion**：边角细则与触发深挖链 · 跨 Harness 降级损失 · 刺痛盲区的反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **要把反复出现的失误从文档升维成架构/类型/报错直指替代 API 的 Lint，或建《规则↔强制手段》表** → [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`encode-lessons-in-structure`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) · [`migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)
- **要逐条清理膨胀的 `AGENTS.md` / Rules / Skills，看安全红线豁免（§2.3）与 3×3 盲测消融淘汰细则** → [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md)
- **要搭零考场泄题的严谨 Eval（10 个禁词、pilot baseline、A/B 互换顺序平局与 transcript 审计）** → [`eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
- **要做会话后 transcript 提炼、编写新 Skill，或分清一次性大活与个人 `-mode` 风格沉淀** → [`reflect`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) · [`authoring-a-skill.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) · [`figure-it-out`](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md) · [`automate-me`](https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md)
