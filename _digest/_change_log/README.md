# Change Log / 上游同步记录

这个目录记录每次从上游同步 pstack 到本仓库的变更摘要，以及这些变更对消化层的影响。

## 与当前解读的边界

`_change_log/` 回答"从什么变成什么、为什么需要改解读"；[`_digest/system/`](../system/README.md)、[`_digest/patterns/`](../patterns/README.md)、[`_digest/skills/`](../skills/README.md) 只描述当前行为与当前结构。

版本对比、旧行为、同步批次和"新增/删除/改写"等时间性解释写在这里。同步完成后，当前解读页要改写成不依赖历史背景也能成立的说明。

## 为什么需要这个

pstack 以上游 PR 与版本号的形式持续演进：新增 skill、重写 playbook、改模型默认值、调整 harness 映射。这些变更会让 `_digest` 的解释过时，也会让 FAQ 的结论失效。没有一份同步记录，就不知道哪些页面需要复查。

## 每条记录包含

- 同步窗口（日期 + 上游版本号 + commit 跨度）
- 核心主题
- 按文件域的变更拆解（skills / playbooks / agents / docs / 配置）
- 对 `_digest` 的影响评估（🟢🟡🔴）
- 对 `_faq_on_digest` 的影响评估
- 对 `_handbook_for_agent_engineering` 的影响评估
- 优先级建议

## 命名约定

```text
NNNN-{descriptor}.md
```

- `NNNN`：递增序号，4 位补零。
- `descriptor`：简短、kebab-case，描述这次同步的主题或版本。
- 补充的执行计划用下划线前缀，例如 `_plan-N-{描述}.md`；只有影响面很大时才单独建文件。

## 已有记录

| 编号 | 内容 |
|---|---|
| [0001](./0001-baseline.md) | 消化层建立时的上游基线（`0.15.25` 的形状与第一版结构） |
| [0002](./0002-0.15.25-validation.md) | 0.15.25 消化层自检：结构重复、死引用、计数与脚本漏检的修复记录 |
| [0003](./0003-external-corroboration.md) | 首次引入外部材料：立 `_digest/landscape/` 一层，登记来源与强度，三棵树同步补外部对照 |
| [0004](./0004-review-fixes.md) | 26 个未推送提交的全量 review 修复：幻影引用、跨页矛盾、分级对齐、文件名遗留、脚本 bug |
| [0005](./0005-coverage-and-guard.md) | 覆盖检查与守卫加固：三组集合等式进脚本；手册入口补与 `docs/guide/` 的分工 |
| [0006](./0006-faq-review-and-figures.md) | FAQ 全量审查：六处计数/指代修正，七张条目本地图，脚本支持 `NN_slug/figures/` |
| [0007](./0007-faq-structure.md) | FAQ 结构复查：首页补结论列与新手入口，17 条答案补概念手册链接 |
| [0008](./0008-faq-completeness.md) | 补数据与隐私、团队试点两条 FAQ；09/10/11 复用 digest 图；05 补语言说明 |
| [0009](./0009-spec-driven-landscape.md) | 重写 FAQ 17：SpecKit / OpenSpec / grill-me / Superpowers / BMAD 的对比图景与来源登记 |
| [0010](./0010-strength-series.md) | 把 pstack 的擅长场景拆成七个单页，每页一图；补适用信号与两周试用 |
| [0011](./0011-handbook-positioning.md) | 手册新增第 7 章「定位与取舍」；入口、PLAN、PROVENANCE 同步到七章 |
| [0012](./0012-self-contained-trees.md) | 三个下划线目录改为各自自说明；跨目录链接只作延伸阅读 |

## 目录结构

```text
_change_log/
├── README.md
├── _TEMPLATE.md
├── 0001-baseline.md               # 消化层建立时的上游基线
├── 0002-0.15.25-validation.md     # 0.15.25 消化层自检
├── 0003-external-corroboration.md # 外部材料与来源登记处
├── 0004-review-fixes.md           # 未推送批次的全量 review 修复
├── 0005-coverage-and-guard.md     # 覆盖检查、守卫 NUL 分隔、手册与 guide 的分工
├── 0006-faq-review-and-figures.md # FAQ 全量审查与条目本地图
├── 0007-faq-structure.md          # FAQ 结构复查与新手入口
├── 0008-faq-completeness.md       # 数据边界、团队试点与复用图
├── 0009-spec-driven-landscape.md  # spec-first 同类框架对比图景
├── 0010-strength-series.md        # pstack 擅长场景的七个单页
├── 0011-handbook-positioning.md   # 手册第 7 章：定位与取舍
├── 0012-self-contained-trees.md   # 三个目录各自自说明
└── 后续每次同步按编号递增
```

## 每次同步的流程

1. 更新同步线：

   ```bash
   git switch main
   git pull --ff-only origin main
   ```

2. 记录旧位置，方便写跨度：

   ```bash
   git log --oneline -1 main
   git diff --stat <上次同步的短 SHA>..main
   ```

3. 并入消化层：

   ```bash
   git switch ethan
   git merge main
   ```

4. 读上游 diff，按 [`_TEMPLATE.md`](./_TEMPLATE.md) 写新一条记录，编号递增。

5. 按影响矩阵更新 `_digest/`、`_faq_on_digest/`、`_handbook_for_agent_engineering/`。先改索引与路由页，再改单页。

6. 一致性检查，跑一次脚本而不是逐页目测：

   ```bash
   python3 _digest/tools/check_docs.py
   ```

   它检查九类：下划线守卫、链接（含引用式）、锚点、计数、事实（模型 slug、role line 取值、brief 字段、playbook 骨架计数）、页面契约（含 `landscape/` 页）、手册禁止词、跨树连线（孤儿页、图引用、FAQ 编号）、覆盖（非 principle skill 与单页，playbook / principle 与索引行）。退出码 0 才能提交。

7. 提交并推送：

   ```bash
   git push origin main ethan
   ```

## 写作要求

- 变更记录可以引用 PR、commit、版本号；当前解读页不要依赖这些。
- 影响矩阵里每个 🔴/🟡 都要写"需要改什么"，不能只标颜色。
- 不涉及也要写"核对过哪里"，避免下次重复判断。
- 删除或重命名的 skill，要在影响矩阵里单独列一行，并检查所有 `../<name>/SKILL.md` 引用。
- 没有上游变更、只改消化层的批次（例如 `0002`）也写一条记录：写清改了什么规则、为什么，避免下一个人重新推导。
