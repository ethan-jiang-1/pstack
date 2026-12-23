# B 检查器与维护：新页怎么过

> **一句话：** 检查器把"文档说的"和"源码里的"对齐。新页不是写完就算，要过检查、进索引、有源码位置。

![检查器把文档和源码对齐](./figures/checker-flow.svg)

> **读图判断：** 标绿的 `#06 svg` 是新补齐的自动门禁——它直接解析三套目录下的全部 `.svg` 的 XML、禁用符号与关键计数，把旧盲区焊死了。

## B.1 怎么跑

```bash
python3 _digested/07_doc-checker/check_docs.py
```

退出码 0 才算通过。`--no-git` 会跳过 `guard` 检查，并以退出码 2 结束，避免"跳过了守卫"被当成通过。

## B.2 十项检查

| 检查 | 拦什么 |
|---|---|
| guard | 非下划线路径与 `origin/main` 不一致 |
| links | 相对链接指向不存在的文件 |
| anchors | `#fragment` 在目标页不存在 |
| counts | 文档里的 skill / principle / playbook 数字与源码不符 |
| figures | SVG 不在白名单目录，或没有被任何页面引用 |
| svg | SVG XML 合法性、禁止跨平台易崩 Unicode 符号（须用内联矢量图标）、校验内部 skill/playbook/principle 计数 |
| facts | 模型 slug 不存在、角色行与 `setup-pstack` 不一致、playbook 形状计数不符、harness 小节缺失 |
| contract | 页面缺必备小节（系统页、机制页、skill 页、FAQ、手册章） |
| terms | 命中 `STYLE.md` 的禁用术语 |
| cross | FAQ 编号断档 / 未进首页、playbook 选择表出现两份、`landscape/` 与 `_change_log/` 之外出现裸 URL |
| coverage | 非 principle skill 没有单页，playbook / principle 没进索引 |

源码：`_digested/07_doc-checker/check_docs.py:1-12`（脚本自述）与各检查函数。

## B.3 页面契约

### 手册章

每个 `_handbook_for_agent_engineering/02_hardcore/manual/*.md`（`README.md` 除外）必须有：

```text
## 背后的判断
## 代价与边界
### 它不解决什么
## 源码
```

### FAQ

- `_faq_on_digested/NN_slug/answer.md` 必须有 `## 直接回答` 与 `## 继续阅读`。
- `_faq_on_digested/NN_slug/question.md` 必须有 `## 问题要解决什么`。
- 编号从 01 开始连续，每个目录都要出现在 `_faq_on_digested/README.md`。

### 系统页 / 机制页 / skill 页

- `_digested/01_system-architecture/*.md`：`## 一句话`、`## 边界`、`## 关键洞察`、`## 源码`。
- `_digested/02_core-mechanisms/*.md`、`_digested/03_workflow-playbooks/*.md`、`_digested/04_engineering-principles/*.md`：`## 代价`（或 `## 边界`）、`## 关键洞察`。
- `_digested/05_skill-reference/*.md`：`## 一句话`、`## 它解决什么`、`## 核心机制`、`## 设计意图`、`## 依赖关系`、`## 使用边界`、`## 关键洞察`。

## B.4 图

允许三个归属模式（全部下沉到对应主题目录的 `figures/`，不再堆在顶层）：

- `_digested/<子目录>/figures/*.svg`：各主题子目录（`01_system-architecture/`、`02_core-mechanisms/`、`03_workflow-playbooks/`、`04_engineering-principles/`、`06_comparisons-and-critiques/` 等）自带的机制图，图旁即正文。
- `_faq_on_digested/NN_slug/figures/*.svg`：每条 FAQ 自己的图。
- `_handbook_for_agent_engineering/{01_getting_started,02_hardcore}/**/figures/*.svg`：手册双轨孙目录（`01_getting_started/figures/`、`01_getting_started/tutorial/figures/`、`02_hardcore/manual/figures/`、`02_hardcore/audit/figures/`）自带的教学与硬核图。手册顶层目录也由脚本强制锁死为且仅有两个子目录（`01_getting_started/` 与 `02_hardcore/`）。

规则：

1. 每张图至少被一个页面用相对路径引用；没被引用的图会被 `figures` 拦下。
2. 图不能放在别处；路径会按上面的模式校验。
3. 图必须表达清晰的空间隐喻（信任边界、防线漏斗、状态机、并发拓扑、升维金字塔或决策象限），拒绝纯文字色块拼盘；能复用 digest 或 FAQ 的图就复用，不复制。
4. `check_docs.py` 的 `svg` 检查自动校验 XML 合法性、禁用易变 Unicode 符号与关键计数；排版溢出、对比度与视觉张力仍须在修改 SVG 后用 `rsvg-convert` 转成 PNG 肉眼复核。

## B.5 计数

计数由脚本现算，不靠文档维护：

```text
60 skills, 24 principles, 36 non-principle, 1 model-invoked, 22 playbooks
```

文档里写数字时，用脚本当前输出；不要写"大约"或旧版本的数字。`counts` 检查会把文档里的数字和源码重数对一遍。

## B.6 新页清单

1. **放对位置。** 领人入门放 `01_getting_started/`（核心思想 + `tutorial/`），硬核深潜放 `02_hardcore/`（`manual/` 机制手册 + `audit/` 源码与门禁 + `meta/` 契约），系统解释放 `_digested/`，决策放 `_faq_on_digested/`。
2. **写必备小节。** 手册章按 B.3；FAQ 按 B.3；系统页按 B.3。
3. **进索引。** 教程进 `01_getting_started/tutorial/README.md`；手册章进 `02_hardcore/manual/README.md`；硬核附录进 `02_hardcore/README.md`；总览图登记进顶层 `README.md`；FAQ 进 `_faq_on_digested/README.md`。
4. **给源码。** 每一节末尾或页面末尾给相对路径；没有出处的断言删掉。
5. **配图。** 图放允许目录，页面里引用；一个关系一张图。
6. **跑检查。** `python3 _digested/07_doc-checker/check_docs.py`，修到 0 findings。
7. **不写历史。** 上游变化改当前页；过程记录放 `_digested/_change_log/`。

## B.7 常见坑

- **裸 URL。** `landscape/` 与 `_change_log/` 之外不允许 `http(s)://`；用相对链接或删掉。
- **两份 playbook 选择表。** 只能有一页维护；别处只留链接。
- **FAQ 编号断档。** 新增问题必须连续编号，并回到首页登记。
- **禁用术语。** `STYLE.md` 的禁用列表会命中正文；引用旧术语时用引号或源码位置标成"讨论它"，不要采用它。
- **手写计数。** 54 / 23 这类旧数字会被 `counts` 拦下。
- **改了标题没改锚点。** 链接里的 `#fragment` 会失效；`anchors` 会拦。

## 源码

- [`_digested/07_doc-checker/check_docs.py`](../../../_digested/07_doc-checker/check_docs.py)
- [`_digested/MAINTAINING.md`](../../../_digested/MAINTAINING.md)
- [`_handbook_for_agent_engineering/PLAN.md`](../meta/PLAN.md)
- [`_handbook_for_agent_engineering/STYLE.md`](../meta/STYLE.md)
