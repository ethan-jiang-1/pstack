# Sync 0010: pstack 擅长场景的系列页

**日期**: 2026-10-22

**上游版本**: `0.15.25`（`plugin.json`），未变化

**同步窗口**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批只改三个下划线目录

## 核心主题

把原本写成一页的强项清单拆成一组同前缀的单页：`strength-00-index.md` 做索引，`strength-01…07` 每个只讲一个擅长局面，各配一张图。另加 `when-it-pays.md`，用五个信号、五个不适合、两周试用回答"什么时候才划算"。

这不是采用率调查。每个局面都从 `skills/` 里的 gate 反推，页面内给源码；没有把"别人用了都说好"写成事实。

## 系列结构

| 文件 | 擅长的事 | 图 |
|---|---|---|
| `strength-00-index.md` | 系列索引与共同模式 | 无 |
| `strength-01-verified-landing.md` | 只落地连续通过的那一段 | `contiguous-run.svg` |
| `strength-02-visible-omission.md` | 省略要留痕 | `visible-skip.svg` |
| `strength-03-independent-verdict.md` | 完成不由作者自证 | `non-author-verdict.svg` |
| `strength-04-parallel-ownership.md` | 并行先分所有权 | `parallel-ownership.svg` |
| `strength-05-safe-autonomy.md` | 授权不覆盖不可逆写入 | `autonomy-gates.svg` |
| `strength-06-environment-hardening.md` | 把重复错误变成会失败的检查 | `correct-ladder.svg` |
| `strength-07-auditable-trail.md` | 长任务留下可审计的轨迹 | `decision-trail.svg` |
| `when-it-pays.md` | 五个信号、五个不适合、两周试用 | 无 |

统一结构：一句话 → 局面 → pstack 怎么做 → 一个具体走法 → 没有它会怎样 → 谁会被救到 → 边界 → 源码。每页顶部有系列导航。

## 改动清单

| 位置 | 改动 |
|---|---|
| `17.../strength-00-index.md` | 新增：系列索引、共同模式、阅读顺序 |
| `17.../strength-01…07` | 新增：七张单页 |
| `17.../when-it-pays.md` | 新增：适用信号与试用方案 |
| `17.../figures/*.svg` | 新增七张图：contiguous-run、visible-skip、non-author-verdict、parallel-ownership、autonomy-gates、correct-ladder、decision-trail |
| `17.../answer.md`、`when-it-pays.md` | 链接从合并稿改为系列索引 |
| 合并稿 | 拆进七页，不进入 git 历史 |

## 对 `_faq_on_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 17 | 🔴 已改 | 新增系列页与图，合并稿拆掉 |
| README | 🟢 不涉及 | 首页只索引 17 主答案 |

## 对 `_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| `_change_log/` | 🟡 已改 | 本记录与索引 |

## 对 `_handbook_for_agent_engineering/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 全部 | 🟢 不涉及 | 只从 FAQ 链向源码 |

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 七张图均通过 XML 解析，并用 `rsvg-convert` 渲染检查
- [x] 每页一个图、统一七节结构；系列导航首尾相接
- [x] 合并稿没有残留引用（系列页与索引链接全部解析）
- [x] 三个下划线目录以外无改动（脚本 `guard`）
