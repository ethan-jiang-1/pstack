# SKILL.md 结构

## 一句话

一个 skill 是 `skills/<name>/` 目录：`SKILL.md` 定义 frontmatter 和执行协议，可选 `references/`、`playbooks/`、`scripts/`。`agents/` 在仓库根目录，放 subagent 定义。没有额外的 Codex 元数据文件；harness 差异集中在 `poteto-mode/SKILL.md` 的 **Harness** 段里（个别 skill 如 `automate-me` 以条目补充）。

## 为什么形态是"一份文本"

因为 skill 是写给 agent 读的，不是给编译器读的。

这决定了它的约束方式。代码可以靠类型系统和测试强制，文本不能——所以 pstack 把能强制的东西挪到结构里：`description` 决定它什么时候会被读到，frontmatter 的 `disable-model-invocation` 决定谁能触发它，目录里的 `references/` 决定大块材料按需加载而不是常驻。

同一条推理也解释了它没有的东西。没有构建步骤、没有元数据清单、没有版本字段——因为任何"编译期"机制都需要一个知道自己在读什么的东西，而读它的是一次对话。代价是拼错、断链、缺字段都不会在提交时被拦住；这一层只能靠外部检查补（本仓库的做法是 `07_doc-checker/check_docs.py`，但那检查的是解读，不是上游 skill）。

## 目录

```text
skills/<name>/
├── SKILL.md
├── references/     # 按需加载的 prompt、模板、评分表
├── playbooks/      # 只有 poteto-mode 有：22 个流程分支
└── scripts/        # 可执行工具
```

`agents/poteto-agent.md` 和 `agents/comment-sicko.md` 是 subagent 定义，由 harness 注册，不在 skill 目录里。

## Frontmatter

```yaml
---
name: poteto-mode
description: poteto's agent style for concise, detailed responses, ...
disable-model-invocation: true
icon: crown
color: yellow
---
```

| 字段 | 作用 |
|---|---|
| `name` | 调用名，必须与目录名一致（kebab-case） |
| `description` | 面向人的识别文本，也写触发条件 |
| `disable-model-invocation` | 默认值，表示只有人能触发；59 / 60 写了它，只有 `setup-pstack` 省略 |
| `icon` / `color` | Cursor 的 UI 装饰，`poteto-mode` 使用 |
| `paths` | 按文件类型限定，`typescript-best-practices` 用 `["**/*.ts", "**/*.tsx"]` |

没有 `agents/openai.yaml`，也没有 `argument-hint`。frontmatter 没有提交时校验器。

## 正文里有什么

正文没有固定模板，常见的有：

- **编号步骤。** playbook 和大多数 skill 用编号步骤推进状态，步骤带完成条件与失败出口。例：`bug-fix` step 1 在 matching surface 上复现；`shipping` step 1 要独立 verdict；`babysit` step 1 先声明 mode。
- **Phase 名。** `arena` 用 Phase A–F，`swarm` 用 Phase A–D，`interrogate` 用 Frame / Fan out / Verify / Output；阶段名本身就是进度状态。
- **规则表。** `unslop`、`typescript-best-practices`、`benchmark-checklist` 是规则表，不推进状态，只约束判断。`unslop` 的编号是稳定 id，删一条要留空号，别处会引用 "unslop rule 14"。
- **`Reply:` 行。** 规定交付文本必须包含什么。`bug-fix` 要求 what was broken、root cause、fix、how you verified，并逐字粘贴失败到通过的输出。

## references

| Skill | 按需材料（0.15.51 真实目录） | 何时读 |
|---|---|---|
| `poteto-mode` | `bugbot-triage.md` | 审查与分诊 Bugbot 评论 |
| `poteto-help` | `prompting.md`、`recipes.md` | 教用户写 prompt 或给常见任务配方 |
| `no-comments` | `comment-sicko.md` | 派 Comment Sicko 审查注释 |
| `create-verification-skill` | `feature-map-example/` | 生成项目本地 feature map |
| `show-me-your-work` | `decision-log-template.tsv` | 初始化 decision trail 表头 |
| `statechart` | `render.md` | 把 TLA+/Lean4 中间表示渲染为 Mermaid 与反例路径 |
| `typescript-best-practices` | `patterns.md` | 深入 TypeScript 类型与边界模式 |

（旧版 `architect`、`how`、`why`、`interrogate`、`reflect` 拆出的 `references/*.md` 在 0.15.51 已全部收拢或删除，协议直接收进各自精简后的 `SKILL.md`。）

pointer 通常写成"读 `references/x.md`，把它逐字作为 prompt"，并说明触发条件。这比"详见"更强，因为模型知道何时该读、读了要做什么。

## scripts

pstack 把一部分协议做成脚本，而不是散文：

- `show-me-your-work/scripts/log.sh`：追加一行 TSV，处理表头、转义和公式注入。
- `poteto-mode/scripts/watch-pr/`、`worktree-audit.sh`、`bootstrap.ts`：GitHub PR 队列监听、worktree 盘点审计与初始化。
- `statechart/scripts/`：完整的 TypeScript 管道（`frontends` → `ir.ts` → `passes` → `backends`），直接解析 TLA+ 与 Lean 4 产出状态图与最短反例。

脚本是可重跑的证据，对应 `build-the-lever` 原则：能让脚本每次同样执行的事，不要靠手。

## 边界

- **harness 映射集中在 `poteto-mode` 的 Harness 一节。** 各 skill 正文仍按 Cursor 写，换 harness 时按那一节映射；上游另有一份 `docs/harness/claude-code.md` 适配层，二者要人工保持同步。
- **物理路径引用。** 正文用 `../<name>/SKILL.md` 引用兄弟 skill，目录一动就断。
- **没有格式校验器。** frontmatter 拼错、description 缺引号、相对链接失效，都不会在提交时被拦住。
- **`disable-model-invocation` 在各 harness 的执行方式仓库没有说明。** 见 [调用模型](./invocation-model.md)。

## 关键洞察

1. 身份在 frontmatter，行为在正文，深度在 reference；三者对应不同的加载时机。
2. 步骤推进状态，规则表约束判断；混在一起会让协议失去可检查性。
3. `Reply:` 也是协议的一部分。规定交付文本的形状，是防止"完成了"空口无凭的低成本手段。
4. 稳定 id 比漂亮编号重要。`unslop` 的规则号被别处引用，就不能重排。

## 源码

- [`skills/`](../../skills/) 下的 `SKILL.md`、frontmatter、`references/` 与 `scripts/`
- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)
- [`skills/show-me-your-work/scripts/log.sh`](../../skills/show-me-your-work/scripts/log.sh)
- [`agents/poteto-agent.md`](../../agents/poteto-agent.md)、[`agents/comment-sicko.md`](../../agents/comment-sicko.md)
