# Sync 0004: 全量 review 修复批

**日期**: 2026-10-20

**上游版本**: `0.15.25`（`plugin.json`），未变化

**同步窗口**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批是对 `origin/ethan..ethan` 26 个提交的全量 review 修复，只改三个下划线目录

## 核心主题

按「忠实性 / 一致性 / 结构 / 文件名 / 检查脚本」五个维度复查了未推送的整批提交。结论：digest 页面对源码的忠实度高（role line 表、骨架计数、gate 断言、brief 字段、图内数字逐项核对通过），缺陷集中在四类：**幻影引用、跨页描述互相矛盾、旧大纲遗留的文件名、检查脚本自身的 bug 与盲区**。

## 修复清单

### 内容错误（digest 与源码对不上）

| 位置 | 问题 | 修法 |
|---|---|---|
| `playbooks/why-playbooks.md`、`FAQ 07` | 把 `audit` 当作 pstack skill 引用；源码无此 skill（`audit` 只是英文词） | 示例改为 `unslop`、`tdd`、`blast-radius` |
| `FAQ 09` | 两道落地门都标注「shipping.md 第 2 步」；patch-id 实为第 3 步 | 改为「第 2–3 步」 |
| `FAQ 11` | orchestrate 源码指针行连续重复两遍 | 删重复行 |
| `system/distribution.md` | `https://agentskills.io` 超链违反「外部 URL 只进登记表」（不变量 10） | 页面只留名字，URL 登记进 0003 来源表新行 |

### 跨页矛盾（三棵树之间对不上）

| 位置 | 问题 | 修法 |
|---|---|---|
| `system/autonomy-and-gates.md` | 「五个类别」标题下是六行表（混入 full grant、merge 授权两条授权规则），且与 FAQ 10 的五类口径不一致 | 重构为五类岔口表（含「跑一下就能观察的事实」）+「授权叠加在类别上」小节，与 `ask-classification.svg` 及 FAQ 10 对齐 |
| `patterns/evidence-first.md` | 「五个装置」标题紧挨「四种证据」的图；FAQ 09 与手册 verify.md 都说四种 | 图下补一句：漏斗画的是四种完成证据，第五装置 decision trail 审计的是过程 |
| `manual/README.md`、`PLAN.md`、`0003` | 同一组三小节的位置三种说法（「末尾」「层次单元之间」 vs 实际在章首紧跟「背后的判断」） | 统一为「章首 `## 背后的判断`，其后紧跟两个小节」 |
| `MAINTAINING.md`、`landscape/README.md`、`corroboration.md` | 来源分级三处不对齐：MAINTAINING 五级含「论文」，landscape 表没有论文行且标题写「四类」，corroboration 用的「实验/重建/双向」不在任何清单 | 统一为八行分级表（源码 / 可复现实验 / 独立重建 / 论文 / 生产实践 / 一手自述 / 社区讨论 / 二手转述，社区一档对应 0003 登记表里的社区提问/反馈/评论）；corroboration 强度列改用规范名（赌注 6 按登记表改为「二手 + 一手自述（双向）」）；critiques 七条批评逐条补强度标注；alternatives 声明处补「独立重建」 |
| `system/autonomy-and-gates.md`、`FAQ 10` | 同一分类在两页的计数口径打架：system 页原有「四种问题/三类之间」与「五个类别」标题互相矛盾；FAQ 10「前四类里的问都变成做+报告」与自身「named gate 有授权也要等」矛盾 | system 页去掉脆弱计数，改说「一类不是人的问题、四类涉及问或等」；FAQ 10 改为「第二、三类」 |
| `playbooks/README.md`、`principles/README.md` | 索引页计数无基线，违反 `patterns/README.md#读这些页时的约定` | 补「基线：pstack `0.15.25`，脚本现算」 |
| 0003 登记表「类型」列 | 与规范分级脱节：SDLC-wiki 被页面对标「独立重建」但登记表写「二手 + 源码阅读」；「一手评测」不在分级表内；agentskills 行未点名使用页 | SDLC-wiki 改「独立重建（只读源码的二手整理）」；Rob Shocks 改「一手自述（评测者实测）」，分级表「一手自述」行扩为「当事人自述（作者或评测者）」；表下加一句：登记表类型可更细，但对 pstack 下结论的来源必须能归级，纯参考物不强求 |
| `FAQ 17` | 直接链接 `figures/router-philosophies.svg` 而非 digest 页 | 改链 `landscape/alternatives.md` |

### 结构与文件名

| 位置 | 问题 | 修法 |
|---|---|---|
| `tutorial/02、03、04、06、10` | 文件名是旧大纲遗留（`give-words-a-home`、`make-a-promise-observable`、`design-a-testable-shape`、`build-a-feedback-loop`、`ship-observe-and-loop`），与重写后的主题（todo、data shape、public surface、tdd、落地）不符 | 重命名为 `02-playbook-steps-into-todo`、`03-name-the-data-shape`、`04-architect-the-public-surface`、`06-tdd-red-first`、`10-land-the-verified-run`，全树更新引用 |
| `patterns/harness-portability.md` | 与 `system/harness-portability.md` 同名不同页，grep/编辑易混 | 改名 `patterns/harness-mapping.md`（页题本来就是「poteto-mode 的 Harness」，内容就是映射） |
| `0002` | 记录的是中间状态：`patterns/playbooks-as-protocol.md` 等路径在终态不存在；行数停在中间提交 | 改写为终态路径（`playbooks/why-playbooks.md` 等）与终态行数，注明初稿位置 |
| `_change_log/README.md` | 检查类别描述与 MAINTAINING 的「八类」不一致 | 对齐为八类口径 |

### 检查脚本（`tools/check_docs.py`）

| 问题 | 修法 |
|---|---|
| 报错消息含字面 `'\u0000'` 而非匹配文本 | 改为 `{m.group(0).strip()}` |
| 多位中文数字（如「二十」）触发 `int()` `ValueError` 崩溃 | 与 brief 字段处同一安全写法：非单字且非数字返回 `None` |
| `anchors()` 不跳代码围栏：`model-panel.md` 设置示例里的 `# budget: …` 早已产生幻影锚点 | 围栏跟踪，围栏内不收集标题 |
| landscape 契约只要求「来源或继续阅读」其一 | 非 README 页两者都必须有（README 以「目录」充当继续阅读，仍只要求来源） |
| 死代码：`GENERATED` 未用、`_README_PLACEHOLDER_` 分支不可达、「只有 setup-pstack」正则无捕获组永不生效 | 全部删除 |
| 「N 个的 frontmatter 省略了它」（model-invoked=1）被拿去与 user-invoked（53）比对，正确写法会误报 | 两条模式各自比对 `expected[user_invoked]` / `expected[model_invoked]` |

## 已知未修的脚本盲区（记录在案，不阻塞本批）

- 来源强度标注与「它在哪里不成立」没有脚本校验（不变量 6 的「脚本会拦」目前只覆盖小节契约）。
- 孤儿页检查把 change log 里的链接也算作入链。
- role 名校验对全文做子串匹配，可能漏报近似名。
- 守卫用空白切分 `git diff --name-only`，路径含空格时会误报。

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 重命名后无残留旧引用（全树 grep 为 0）
- [x] `_change_log` 既有记录只修正过时的自描述（0002 停在中间状态的路经与行数、0003 对手册小节位置的措辞、「类型」列的归级），改名为注明现名，不改写当时发生的事实
- [x] 三个下划线目录以外无改动（脚本 `guard`）
- [x] 教程重命名后 `tutorial/README.md` 台阶清单、各页上一页/下一页、`PROVENANCE.md`、手册交叉链接全部更新
