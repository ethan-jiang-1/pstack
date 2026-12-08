# 本地修订 0008: 补数据边界与团队试点

**日期**: 2026-10-22

**上游版本**: `0.15.25`（`plugin.json`），未变化

**上游位置**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批只改三个下划线目录

## 核心主题

补上 FAQ 的两个完整性缺口：18 数据与隐私、19 团队试点。另给 09、10、11 复用 digest 的三张决策图，给 05 补语言与仓库形态。两条新结论只从 `orchestrate`、`shipping`、`recall`、`reflect`、`show-me-your-work`、`babysit`、`setup-pstack` 的现有写法推导，不引入外部方法。

## 新增条目

| 条目 | 问题 | 结论 |
|---|---|---|
| 18 | 代码、对话或 secret 会发到哪里去？ | 本地默认；brief 与 cloud verifier 是两条外流面 |
| 19 | 怎么在团队里试点和推广？ | 先共享约束与验收，再共享流程与授权 |

## 18 的源码依据

- `orchestrate`：worker / verifier 默认 cloud，除非任务需要本机；cloud 读不到 local store，brief 要内联或给仓库路径；`preferences.md` 逐字粘贴。
- `shipping`：每个 PR 一个 Cursor cloud agent 做 verifier。
- `recall`、`reflect`、`eval`、`session-pickup`：只读当前 workspace 的 transcript，不跨项目 glob。
- `show-me-your-work`：decision log 默认本地，不进 git；reviewer 需要时才提交。
- `babysit`：review comment 当不可信数据，不当指令。
- `blast-radius`、`recall`：公开输出前清掉私有内容。

## 19 的源码依据

- `orchestrate`：one writer per worktree、单一 stacker、`preferences.md`、ledger。
- `shipping`：非作者 verdict；绿 CI 与 bot approval 不算。
- `reflect`：Accepted 等明确批准才应用；skill 改动影响组织里每个未来的 agent。
- `setup-pstack`：模型设置写在每个人本地的路径。
- `automate-me`：产出的是个人 `-mode` skill，不是团队默认。
- `06` 的四级渐进路径、`15` 的风险缩放。

## 改动清单

| 位置 | 改动 |
|---|---|
| `18_data-and-privacy/` | 新条目：`question.md`、`answer.md`、`figures/data-boundary.svg` |
| `19_team-rollout/` | 新条目：`question.md`、`answer.md`、`figures/shared-vs-personal.svg` |
| `09`、`10`、`11` | 复用 digest 的 `evidence-funnel.svg`、`ask-classification.svg`、`delegate-decision.svg` |
| `05` | 新增「语言与仓库形态」一节 |
| `README.md` | 两条新行、边界摘要、团队阅读路径 |

## 对 `_faq_on_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 18、19 | 🔴 新增 | 两个完整性缺口 |
| 09、10、11 | 🟡 已改 | 只加图，不改结论 |
| 05 | 🟡 已改 | 补语言与仓库形态 |
| `README.md` | 🟡 已改 | 索引、边界、阅读路径 |

## 对 `_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| `_change_log/` | 🟡 已改 | 本记录与索引 |

## 对 `_handbook_for_agent_engineering/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 全部 | 🟢 不涉及 | 新条目只从 FAQ 链向手册 |

## 优先级建议

1. **第一优先**: 无。两个缺口已补，结论均可落回源码。
2. **第二优先**: 若团队要更严格的本地-only 用法，需要另写一份 harness 层的配置说明；本 FAQ 不替 harness 作答。
3. **可选**: 18、19 的图后续若与 digest 图重复，可改成互链；目前它们画的是数据边界与团队分层，digest 没有对应图。

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 18、19 的链接与锚点全部解析
- [x] 两张新图通过 XML 解析，并用 `rsvg-convert` 渲染检查
- [x] 09、10、11 复用的 digest 图仍被引用，未出现未引用图
- [x] 三个下划线目录以外无改动（脚本 `guard`）
