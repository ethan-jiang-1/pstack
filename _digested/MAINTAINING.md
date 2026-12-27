# 维护约定

这份约定管的是本仓库的**消化层**：`_digested/`、`_faq_on_digested/`、`_handbook_for_agent_engineering/`、`_for_coding_agents/`。它不描述 pstack 本身的行为，只描述这些解释与迁移材料怎样与上游同步、怎样保持不自相矛盾。

## 一句话

源码说当前行为，digest 说结构与理由，FAQ 说人类操作者的判断与动作，handbook 说 pstack 的概念与用法，`_for_coding_agents/` 把好思想敞开给外部 Coding Agent 自主取用，change log 说历史。六者不能互相冒充。

## 只改下划线目录

**非 `_` 内容必须与 `origin/main` 一致。** `README.md`、`MIRROR.md`、`skills/`、`agents/`、`docs/`、`plugin.json` 等都属于上游内容，不改。本仓库只拥有四个下划线目录：

- `_digested/`
- `_faq_on_digested/`
- `_handbook_for_agent_engineering/`
- `_for_coding_agents/`

需要入口说明时，写进下划线目录内，不要改根 `README.md`。改动一律由 `07_doc-checker/check_docs.py` 的守卫检查：任何下划线目录以外的路径与 `origin/main` 不一致就报错。

## 六层边界

| 位置 | 回答什么 | 事实来源 | 允许写时间性内容 |
|---|---|---|---|
| `skills/**/SKILL.md`、`skills/poteto-mode/playbooks/`、`agents/`、`docs/guide/` | 今天实际会怎样 | 它们自己 | 只在自身的 CHANGELOG/历史里 |
| [`_digested/`](./README.md) | 系统怎样组织、为什么这样拆 | 以上源码 | 否，只写当前态 |
| [`_faq_on_digested/`](../_faq_on_digested/README.md) | 人类操作者该怎么想、怎么做 | 判断对齐源码 | 否，只写当前态 |
| [`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md) | pstack 的概念、用法与源码级细节 | pstack 源码，逐页映射 | 否，只写当前态 |
| [`_for_coding_agents/`](../_for_coding_agents/README.md) | 外部 Coding Agent 在不同工作状态下怎么吸纳 pstack 思想与跨 harness 落地 | 上游源码为主，消化层为辅 | 否，只写当前态 |
| [`_change_log/`](./_change_log/README.md) | 上游从什么变成什么、为什么 | 上游 diff 与 PR | 是，历史只在这里；只记上游变化，本地修订不占号 |

一条硬规则：**digest 与源码冲突时，改 digest，不改源码。** 如果源码本身可疑，在 `_change_log` 或 FAQ 里记为观察，不要把它写成"设计意图"。

## 分支拓扑

本仓库当前只有两条线，**`upstream` 分支不存在**（`git branch -a` 只有 `main` 与 `ethan`）。上游内容通过提交进入 `main`：

```text
origin/main          上游镜像线：Cursor 的 pstack 内容 + 镜像侧编辑
        │
        ├── main        本仓库的同步线，跟随 origin/main
        │
        └── ethan       main + 四个下划线目录（digest / FAQ / handbook / for_coding_agents）
```

> [`MIRROR.md`](../MIRROR.md) 仍按 `upstream` 分支写同步步骤，那是它设计时的拓扑，与现在仓库里的分支不符。读它的**规则**（不要直接把上游文件覆盖到 `main`、冲突时保留上游新语义再重放本地措辞、刷新 `comment-sicko` 后再扫一遍 Cursor-only 指令），不要照抄其中的 `git switch upstream`。实际做法是本仓库 `main` 上的同步提交。

- `main` 上不写消化层。它要能随时快进或合并到上游的新版本。
- `ethan` 上不直接抄上游文件。上游更新一律先落到 `main`，再 merge 进 `ethan`。
- 冲突的含义是：上游改了本地也改过的同一行。保留上游的新语义，再按本仓库的措辞重放本地编辑。

## 每次同步的流程

0. 先确认上游真的变了再动手。本仓库的"上游"指 [`cursor/plugins` 的 `pstack/` 子目录](https://github.com/cursor/plugins/tree/main/pstack)，不是 GitHub fork 关系里的 `backnotprop/pstack`；三层镜像拓扑、remotes 与核查命令见 [`_change_log/README.md`](./_change_log/README.md)。

1. 更新同步线。

   ```bash
   git switch main
   git pull --ff-only origin main
   ```

2. 看清这次变了什么。

   ```bash
   git log --oneline <上次同步的短 SHA>..main
   git diff --stat <上次同步的短 SHA>..main
   ```

   重点看 `skills/**/SKILL.md`、`skills/poteto-mode/playbooks/`、`docs/guide/`、`plugin.json` 的版本号。新增或删除 skill、改 frontmatter、改 playbook 步骤，都会影响解读。另外按 [`MIRROR.md`](../MIRROR.md) 的**第 3 步**刷新 `skills/no-comments/references/comment-sicko.md`，并扫描上游 diff 里新增的 Cursor-only 指令。

3. 并入消化层。

   ```bash
   git switch ethan
   git merge main
   ```

4. 写一条变更记录。只有上游确实变了才有这一步：编号 = 第几次同步，本地修订不占号、不写进 change log（规则变化写进本文件或对应目录的说明）。复制 [`_change_log/_TEMPLATE.md`](./_change_log/_TEMPLATE.md)，填四张影响矩阵：`_digested`、`_faq_on_digested`、`_handbook_*`、`_for_coding_agents`。

5. 按影响矩阵改页面。先改索引（`05_skill-reference/README.md`、`03_workflow-playbooks/README.md`、`04_engineering-principles/README.md`）和路由相关页（`01_system-architecture/mode-and-playbooks.md`），再改单页。

6. 做一致性检查，跑脚本而不是逐页目测：

   ```bash
   python3 _digested/07_doc-checker/check_docs.py
   ```

   退出码 0 才能提交。脚本检查十一项：下划线守卫、链接（含引用式）、锚点、计数、图与 SVG 有效性、事实（模型 slug 与 role line 取值）、页面必备小节（含 `_for_coding_agents/` 薄门禁卡/核心三文件与可选包内深挖页/无 frontmatter/无 SVG/源码锚定校验）、手册禁止词、跨层连线与索引完整性、树间事实隔离（外树散文不得镜像他树内部清单与计数，跨树链接不受限）、覆盖（非 principle skill ↔ 单页，playbook / principle ↔ 索引行）。`--no-git` 会跳过守卫并以退出码 2 结束，避免"跳过了守卫"被误当成通过。详见 [`_change_log/local/0002-0.15.25-validation.md`](./_change_log/local/0002-0.15.25-validation.md#新增的检查脚本)。

7. 提交并推送两条线。

   ```bash
   git push origin main ethan
   ```

## 页面契约

### 系统页与机制页

`01_system-architecture/` 与 `02_core-mechanisms/` 两处分工，**同一张表、同一份清单只在一个地方维护**：

| 目录 | 回答什么 | 写什么 | 不写什么 |
|---|---|---|---|
| `01_system-architecture/` | 系统由哪些部分组成 | 每个部件的范围、边界、代价、源码位置 | 逐项对照表、字段清单、机制推演 |
| `02_core-mechanisms/` | 这个机制为什么这样设计 | 机制怎样运作、为什么这样拆、逐项表格 | 与 `01_system-architecture/` 页重复的范围描述 |
| `06_comparisons-and-critiques/` | 外面怎么看、有没有独立证据 | 来源分级、赌注与印证、同类做法、成立得住的批评 | 解释 pstack 是什么、复制 `01_system-architecture/`/`02_core-mechanisms/` 的机制描述 |

判定方法：如果两个页面会给出同一张表或同一份清单，选一个当维护点，另一个只留链接和判断。已经在两处写过的，删掉非维护点的那份。

两处都固定回答四件事，顺序可以变：

1. **一句话**：这一页的核心判断。
2. **机制**：它实际怎样运转，尽量引用源码位置。
3. **边界**：什么时候不成立、代价是什么、容易误读什么。
4. **关键洞察**：这一节最容易被忽略的源码事实。

`01_system-architecture/` 页另加一节 `## 源码`，列出这一页断言对应的文件。

### `06_comparisons-and-critiques/` 页

`06_comparisons-and-critiques/` 是**唯一**允许引用外部来源的一层，因此它有额外的规矩：

```markdown
# <主题>

## 一句话
## <主题的展开，标题自拟，可多节>
## 继续阅读
## 来源
```

- `一句话` 后面紧跟一段说清这一页管到哪、不管什么。它不解释 pstack；要解释就链到 `system/` 或 `patterns/`。
- 每条外部结论都要标出**来源强度**：可复现实验 / 独立重建 / 论文 / 生产实践 / 一手自述 / 社区讨论 / 二手转述（分级表在 [`landscape/README.md`](./06_comparisons-and-critiques/README.md) 维护）。只写"有人说"不算。
- 每条外部结论后面要跟一句**它在哪里不成立**。只列印证不列裂缝的页面按维护缺陷处理。
- `来源` 一节只给判断和指向 [`_change_log/local/0003-external-corroboration.md`](_change_log/local/0003-external-corroboration.md) 的链接；**外部 URL 只登记在那份 change log 里**，不散落到正文。链接失效时改一处即可。
- 外部材料与源码冲突时，源码优先，并在页面上写清冲突点，不要悄悄按外部材料改。

### 单 skill 页

单 skill 页按功能归入 `_digested/05_skill-reference/01_*` ~ `06_*` 六个分类子目录下，到仓库根的相对深度是 `../../../`。页面标题行之下先给源码、调用身份和索引三行（方括号里写 `<skill-name>`，建页时替换成真实目录名）：

```markdown
# `skill-name`

> 源码：`skills/skill-name/SKILL.md`（相对链接 `../../../skills/skill-name/SKILL.md`）
> 调用：**U**（只有人能触发）｜**M**（模型也能触发）
> 索引：[技能索引](../README.md)

## 一句话
## 它解决什么
## 核心机制
## 设计意图
## 依赖关系
## 使用边界
## 关键洞察
```

`值得注意` 一节只在确有代价时添加，例如 Cursor 绑定、依赖物理路径、与其他 skill 重叠。不要为了显得客观而每页都加。

### FAQ 页

`_faq_on_digested/` 聚焦真实读者与一线 Agent 开发者最关心的**高频硬问题**，编号连续、一问一目录：`question.md` 写边界，`answer.md` 给直给结论、配图与可立刻抄走的干货；`README.md` 提供总索引与速选入口。

每问固定有 `## 直接回答` 与 `## 继续阅读`；`question.md` 固定有 `## 问题要解决什么`。`answer.md` 末尾的 `## 继续阅读` 要链回相邻问题与源码。图放在 `NN_slug/figures/`，每张至少被本条目引用一次；路径由 `07_doc-checker/check_docs.py` 验。

保持克制，不为了凑数盲目扩充目录：只有出现真实的高频硬问题（且无法并入现有条目）时才新建 `NN_slug/`。

### 手册章

每个 `_handbook_for_agent_engineering/02_hardcore/manual/*.md`（`README.md` 除外）必须有 `## 背后的判断`、`## 代价与边界`、`### 它不解决什么`、`## 源码`。教程页（`01_getting_started/tutorial/`）不强制这四节，但每页至少有一句话判断、一个例子、一个动作和源码位置；硬核附录（`02_hardcore/audit/`）按页自定，但每页至少有一张图和源码位置。手册顶层只保留两个子目录（`01_getting_started/` 与 `02_hardcore/`），其余内容与 `figures/` 一律下沉至孙目录。

### `_for_coding_agents/` 页

`_for_coding_agents/` 是面向**外部业务仓 Coding Agent** 的可整包/单页拷走的自包含消费层，本身不放 SVG 图、不加 YAML frontmatter、不写成死板 SOP。为保证把任意稳态包目录或 `focused-briefs/<slug>.md` 直接拷贝到外部仓库后零断链，可拷贝包内严禁出现越界本地相对路径，单页 `focused-briefs/<slug>.md` 严禁任何本地相对路径；可选深挖溯源统一指向公开上游 GitHub URL，并由 `07_doc-checker/check_docs.py` 自动反查对应源码文件存在性。具体边界与持续生长契约见 [`_for_coding_agents/AGENTS.md`](../_for_coding_agents/AGENTS.md)。

## 写作约定

- 正文以中文为主。关键术语第一次出现写作 `English（中文）`，例如 `verdict（结论）`；同页重复不再加注。pstack 自带的 skill、playbook、角色名和命令保留原写法，不加翻译。
- 允许批评，但批评必须指向具体机制或代价，并给出证据位置。不写"感觉""可能不太好"。
- 不复制 pstack 的行为规则。解释"为什么这样定"，规则本身让读者去读 `SKILL.md`。
- 不把会变的东西写成永恒事实：skill 数、模型 slug、默认预算、上游版本都要带日期或版本号。**计数的权威值由脚本现算**：索引页写带基线的数字；机制页只有在数字本身是论点时才写（例如"60 个 skill 对 22 个 playbook"），否则写"多个"或指向索引页。任何写出的数字都会被 `07_doc-checker/check_docs.py` 对源码重数，不一致即失败。
- **四层各自自说明。** 每个下划线目录必须能独立回答自己的问题；同一目录内部可以自由连接。跨目录链接只能作为延伸阅读，不能成为理解本页的前提。手册讲概念、用法与取舍，硬核附录给源码级细节，`_for_coding_agents/` 提供可离线单贴或联仓按需探索的 Agent 简报与地图；读者要知道"为什么会这样"或"我现在该怎么办"时可以有路可走，但不能只有那条路。
- 引用来源优先用相对链接指向源码文件；行号会漂移，页码内用小节名定位。
- 外部来源只进 `_digested/06_comparisons-and-critiques/` 与 `_change_log/`。FAQ 与手册提到外部结论时写一句判断并链过去，不写 URL、不复制来源清单；`system/` 与 `patterns/` 同理，最多一句。

## 不变量

1. 每个解释页都有指回源码的链接。
2. 历史只写在 `_change_log`；当前页改写后要能脱离历史独立成立。
3. FAQ 与 digest 不互相抄结论：FAQ 负责判断与动作，digest 负责机制。
4. handbook 只讲 pstack 自身的概念，不引入外部方法。
5. 新增或删除非 principle 的 pstack skill 时，三处必须同时改：`_digested/05_skill-reference/README.md`、对应单页、`_change_log` 的最新记录；`principle-*` 没有单页，改 `_digested/04_engineering-principles/README.md` 和 change-log 计数。
6. 所有相对链接与锚点在提交前由 `07_doc-checker/check_docs.py` 验过，不靠人工点开。系统页要有"一句话 / 边界 / 关键洞察 / 源码"，机制页要有"代价（或边界）/ 关键洞察"，脚本会拦。
7. 手册的入口页（`README.md`、`01_getting_started/README.md`、`01_getting_started/tutorial/README.md`、`02_hardcore/README.md`、`02_hardcore/manual/README.md`）至少各有一条指向 `_digested` 或 `_faq_on_digested` 的**延伸阅读**链接；它不是理解入口页的前提。
8. 页面只描述当前状态，不写"某日已完成""评审已修正"这类写作过程记录；过程放 `_change_log`。
9. `system/` 与 `patterns/` 的每句断言都要能落回 `skills/**/SKILL.md`；外部评价、同类对比、反面意见一律放 `landscape/`，不混进机制页。
10. `landscape/` 每页每条结论都要标明来源强度并写出它在哪里不成立；外部 URL 只在 `_change_log` 的登记表里出现一次。
