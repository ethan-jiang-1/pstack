# Sync 0005: 覆盖检查与守卫加固

**日期**: 2026-10-22

**上游版本**: `0.15.25`（`plugin.json`），未变化

**同步窗口**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批只改三个下划线目录

## 核心主题

把「跟随上游」里两处依赖记性的地方变成脚本信号：上游新增或删除非 principle skill、playbook、principle 时，`coverage` 检查必须逼出对应的页面或索引行；守卫改用 NUL 分隔读取路径，修掉含空格路径被拆成两条的误报（0004 已记为盲区）。另在手册入口补一节，说明它与上游 `docs/guide/` 的分工。

## 按文件域拆解

### `_digest/tools/check_docs.py`

| 改动 | 为什么 |
|---|---|
| 新增 `coverage` 检查 | 此前只有反向的孤儿检查（页面必须有人链）；计数只拦写死的数字，把「30 个」改成「31 个」之后仍然全绿 |
| 守卫改用 `git ... -z` + NUL 切分 | `--name-only` 的空白切分让含空格路径误报（0004 盲区） |

`coverage` 断言三组集合相等：

- `skills/*/`（不含 `principle-*`）↔ `_digest/skills/*.md`（不含 `README.md`）
- `skills/poteto-mode/playbooks/*.md` ↔ `_digest/playbooks/README.md` 的链接
- `skills/principle-*/` ↔ `_digest/principles/README.md` 的链接

### `_handbook_for_agent_engineering/README.md`

| 改动 | 为什么 |
|---|---|
| 新增「与 `docs/guide/` 的分工」 | 手册和上游英文操作教程都叫「教程」；入口页此前没有说明读者、分工与冲突时的优先级 |

## 对 `_digest/` 的影响

| 子目录 / 文件 | 影响程度 | 说明 |
|---|---|---|
| `tools/check_docs.py` | 🔴 已改 | 新增 `coverage`；守卫 NUL 分隔 |
| `system/`、`patterns/`、`skills/`、`playbooks/`、`principles/`、`landscape/` | 🟢 不涉及 | 核对过：三组覆盖等式上线时均成立，无页面内容变化 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 全部 | 🟢 不涉及 | 核对过：FAQ 不承载 skill / playbook / principle 的覆盖清单 |

## 对 `_handbook_for_agent_engineering/` 的影响

| 变更条目 | 手册层涉及位置 | 结论 | 说明 |
|---|---|---|---|
| guide 分工 | `README.md` 的「两种读法」之后 | 🔴 已改 | 说明两份教程的读者、分工，以及冲突时以源码和 guide 为准 |
| 其余章节 | 全部 | 🟢 不涉及 | 核对过：本批不改任何机制解释 |

## 优先级建议

1. **第一优先**: 无。本批收紧维护规则，不改变任何解读结论。
2. **第二优先**: 无。
3. **可选**: 上游新增或删除 skill / playbook / principle 时，先补页面或索引行，再跑脚本；脚本会指出缺哪一项。

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 在临时副本删除 `_digest/skills/tdd.md`，`coverage` 报「no page」，链接检查同时报索引断链
- [x] 在临时副本新增 `_digest/skills/nope.md`，`coverage` 报「page has no upstream skill」
- [x] 在临时副本删掉 playbook / principle 索引行，`coverage` 分别报出缺失项
- [x] 在临时副本新增 `docs/foo bar.md`，`guard` 报一条完整路径，未按空格拆成两条
- [x] 三个下划线目录以外无改动（脚本 `guard`）
