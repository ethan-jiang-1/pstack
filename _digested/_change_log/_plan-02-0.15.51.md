# 计划 2：0.15.25 → 0.15.51 同步

**对应记录**: [`0002-0.15.25-to-0.15.51.md`](./0002-0.15.25-to-0.15.51.md)

**状态**: 进行中（W1–W9 已完成；W10 收尾）

**日期**: 2026-12-09

## 完成定义

1. `main` 上上游内容到 `ecaecf2`（pstack `0.15.51`），镜像侧编辑保留；`ethan` 已 merge。
2. 三个下划线目录对 0.15.51 的解释一致：6 个新 skill 有单页，22 个 playbook 的索引与解剖页对得上，模型角色与预算按新默认重写。
3. `python3 _digest/tools/check_docs.py` 退出码 0（推进期允许 `--no-git` 以避开尚未推送的 `origin/main` 差异）。
4. `0002` 记录与三张影响矩阵写完；本地提交完毕。

## 上游 delta

- 同步窗口 `e5136d8`（0.15.25）→ `ecaecf2`（0.15.51），50 个 commit 触及 `pstack/`；`plugin.json` 与 `.cursor-plugin/plugin.json` 同步到 0.15.51。
- skill 54 → 60：新增 `create-formal-verification-skill`、`maintain-formal-verification-skill`、`no-prose`、`reframe`、`statechart`（带 498 个文件的 TLA+ 编译器与测试语料，4.5 MB）、`ketchup-video`；principle 仍 24。
- playbook 23 → 22：删除 `orchestrate.md`；新增 `skills/poteto-mode/worker.md`；删除 `scripts/orch/` 与 `scripts/check-plan.mjs`。
- 模型换代：默认从"代码 Grok + 判断 Opus"改为 Opus-first（`claude-opus-5-5-xhigh-fast`），面板混 `claude-fable-5-2-high` 与 `gemini-4-neon-xhigh`；预算四档改三档，`unlimited` 退役；`# defaults: 3` 成为迁移标记。
- `how`、`why`、`reflect`、`architect`、`interrogate`、`swarm`、`arena`、`no-comments` 被整体重写（变短、删角色行、加"只跑一次"等约束）。
- `docs/guide/` 全部 11 页改写，新增 `docs/harness/claude-code.md`；`agents/comment-sicko.md` 与 `agents/poteto-agent.md` 更新。

## 镜像层决策

| 决策 | 理由 |
|---|---|
| harness 映射改为集中式 | 上游把 0.15.25 的长正文压短，并新增 `docs/harness/claude-code.md`；再逐 skill 内联会与上游方向相抵。镜像只在 `poteto-mode` 的 **Harness** 一节维护跨 harness 映射，并保留 `worker.md` 的 kickoff 契约。 |
| `orchestrate` 相关表述全部退役 | playbook 与 brief 九字段模板已删；相关机制改写为 `worker.md` + kickoff，长期项目路由到 `figure-it-out`。 |
| 计数重置 | 以脚本现算为准：60 / 24 / 36 / 22 / 59。旧页面的 54、53、30、23 全部改。 |
| 模型页重写 | 角色表、默认值、预算、降级规则都换了；旧 slug 与旧角色行（`how explorer` 等）不再出现在当前页。 |
| 检查脚本调整 | 删除 brief 字段检查（源模板消失）；harness 检查改为验证集中 Harness 一节存在且含四类映射。 |
| 历史存档不动 | `local/0002–0012` 是历史快照，不参与本轮计数与事实检查。 |

## 工作流与进度

| # | 工作 | 状态 |
|---|---|---|
| W1 | `main` 建临时 `upstream` 分支，rsync `ecaecf2` 快照并提交 | 完成（`b1c01e3`） |
| W2 | merge 进 `main`，解决 15 个冲突（保留镜像侧 harness 编辑），刷新 comment-sicko，提交 | 完成（`a4762c0`） |
| W3 | merge `main` → `ethan` | 完成（`b40915f`） |
| W4 | 更新 `check_docs.py`（brief 检查、harness 检查），计数/链接/playbook 索引第一轮 | 完成 |
| W5 | 6 个新 skill 单页 + 依赖关系 | 完成 |
| W6 | 重写 `how` / `why` / `reflect` / `architect` 四页 | 完成 |
| W7 | `model-panel`、`setup-pstack`、`arena` / `swarm` / `poteto-mode` 页的模型与机制更新；FAQ 04 重写 | 完成 |
| W8 | 手册：brief 九字段 → kickoff + `worker.md`；`orchestrate` 相关章节改写 | 完成 |
| W9 | FAQ：`orchestrate` 链接与计数、`brief 九个字段`、`reflect` lens 表、16 的断言 | 完成 |
| W10 | `skills/README.md` 补 6 行；全量 `check_docs`；`0002` 收尾；commit + push `main`/`ethan` | 进行中 |

## 验收

- [x] 上游内容落在 `main`，镜像编辑（README 顶部、Harness 一节、worktree-audit 的多 harness transcript 查找）保留
- [x] `ethan` 已包含新上游
- [x] 60 / 24 / 36 / 22 / 59 的计数在所有当前页一致
- [x] 6 个新 skill 各有单页，索引有行
- [x] 22 个 playbook 的索引、解剖页、选择表一致，无 `orchestrate`
- [x] 当前页无 `grok-4.7`、`how explorer`、`brief 九个字段` 等过期断言
- [x] `check_docs.py` 完整 guard 0 findings
- [ ] `0002` 的三张影响矩阵与核对记录写完
- [x] `main` 与 `ethan` 推送

## 风险与未决

- **`statechart` 体量大。** 498 个文件主要是编译器与测试语料；单页只解释机制与边界，不逐文件映射。
- **harness 策略是镜像自己的。** 上游只覆盖 Claude Code；OpenCode / Codex / Pi 的路径写在镜像的 Harness 一节，需随上游正文变化人工跟。
- **FAQ / 手册的 `orchestrate` 残留** 是 W8/W9 的主要工作量；判断标准是：讲"长期项目程序"的概念可以保留（改指 `figure-it-out`），讲具体 playbook 文件、角色行、九字段模板的必须删。
