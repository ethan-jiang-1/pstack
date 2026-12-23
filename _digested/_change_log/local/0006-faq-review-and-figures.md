# 本地修订 0006: FAQ 全量审查与配图

**日期**: 2026-10-22

**上游版本**: `0.15.25`（`plugin.json`），未变化

**上游位置**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批只改三个下划线目录

## 核心主题

通读 17 条 FAQ 的 `question.md` 与 `answer.md`，逐条对照源码和相邻条目。结论：结论层没有发现方向性错误，缺陷集中在**计数与表行对不上**、**同一段里两个分类混用**，以及**外部数字没有就近出处**。另给七个决策型条目配了本地 SVG，并把图的存放规则写进检查脚本。

## 修复清单

| 位置 | 问题 | 修法 |
|---|---|---|
| `10_ask-or-decide` | 正文说"只有两类真的在等人"，但五类表里有两类要问、两类只能等 | 改为"一类不用问，两类要问人，两类只能等（有授权也要等）" |
| `11_when-to-delegate` | 正文说"三种情况"，表和图都是四种 | 补上"可以切成片的粗活"，改为四种 |
| `12_why-the-writing-rules` | 标题"三种文字面，三种规则"，表有四行 | 改为"四类文字，四条规则" |
| `14_adapting-pstack` | 正文与 `question.md` 说"四条路径"，表有五条；`figure-it-out` 不是改造路径 | 表收敛为四条；`figure-it-out` 移到表前，作为"不要改造"的出口 |
| `17_why-not-another-framework` | "第一种派生的第四种"指代错位，第四行是移植 | 改为"由它派生的验证问题" |
| `15_is-it-over-engineered` | 30 分钟 / 1 小时的对比没有就近出处 | 补链到 [`landscape/critiques.md`](../../06_comparisons-and-critiques/critiques.md) |

## 新增图

七张图都放在各自的 `NN_slug/figures/`，不共用 `_digest/figures/`：

| 条目 | 文件 | 画什么 |
|---|---|---|
| 01 | `01_mode-or-single-skill/figures/mode-or-single-skill.svg` | 有顺序走 mode；没有顺序直接调 skill；拿不准用 mode |
| 05 | `05_which-skills-to-install/figures/install-layers.svg` | 五层能力、最小集合与依赖 |
| 06 | `06_how-much-autonomy-is-safe/figures/autonomy-ladder.svg` | 渐进授权四级，以及不随授权移动的门 |
| 13 | `13_context-running-out/figures/context-triage.svg` | 分派、暂停、接手三种情况 |
| 14 | `14_adapting-pstack/figures/adaptation-paths.svg` | 四条改造路径；一次性走 figure-it-out |
| 15 | `15_is-it-over-engineered/figures/risk-scale.svg` | 先问能不能兜住，再看三份成本与减法顺序 |
| 17 | `17_why-not-another-framework/figures/bottleneck-map.svg` | 四层瓶颈与各自的框架需求 |

选择标准：已有 digest 图覆盖的决策（岔口分类、委派、证据漏斗、模型面板）不再重画；FAQ 只补它自己的切面。

## 检查脚本

| 改动 | 为什么 |
|---|---|
| 抽 `check_figures()` | 原先图检查埋在其他检查里，既难读也难测 |
| 允许 `_faq_on_digest/NN_slug/figures/*.svg` | FAQ 条目持有自己的图；路径深度由脚本约束 |
| 报未引用图、允许目录外的已存在 SVG | 防止图放了没人用，或绕过 `figures/` 目录散落 |

## 对 `_digest/` 的影响

| 子目录 / 文件 | 影响程度 | 说明 |
|---|---|---|
| `tools/check_docs.py` | 🔴 已改 | 新增 `check_figures()`，支持 FAQ 本地图 |
| `MAINTAINING.md` | 🟡 已改 | FAQ 页面契约补一句图的存放规则 |
| 其余页面 | 🟢 不涉及 | 核对过：没有机制解释变化 |

## 对 `_faq_on_digest/` 的影响

| FAQ 条目 | 影响程度 | 说明 |
|---|---|---|
| 01、05、06、13、14、15、17 | 🔴 已改 | 六处计数/指代修正，七张新图 |
| 02、03、04、07、08、09、10、11、12、16 | 🟢 不涉及或仅改一句 | 10 的五类表述、11 的四种情况、12 的标题；其余逐条核对过，不改 |

## 对 `_handbook_for_agent_engineering/` 的影响

| 变更条目 | 手册层涉及位置 | 结论 | 说明 |
|---|---|---|---|
| 图的位置 | `PLAN.md` 的结构约束 | 🟡 已改 | 图不只在 digest 的 `figures/`，FAQ 条目也可能有本地图 |

## 优先级建议

1. **第一优先**: 无。本批不改任何决策结论。
2. **第二优先**: 无。
3. **可选**: 以后新增 FAQ 图时，先读 `MAINTAINING.md` 的 FAQ 页契约，再跑脚本。

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 七张 SVG 均通过 XML 解析，并用 `rsvg-convert` 渲染后逐张检查版式
- [x] 在临时副本验证：未引用图会报 `figure is not referenced`；FAQ 图放在错误深度会报 `outside ...`
- [x] 三个下划线目录以外无改动（脚本 `guard`）
