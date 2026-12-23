# Change Log / 上游同步记录

这个目录**只记录上游同步**：每次把上游 [`cursor/plugins` 的 `pstack/`](https://github.com/cursor/plugins/tree/main/pstack) 拉到本仓库，就在这里记下变了什么、为什么需要改解读。上游没有变化，就没有记录，也不占编号。

> 本地对 `_digested/`、`_faq_on_digested/`、`_handbook_for_agent_engineering/` 的修订**不属于这里**。2026-10-19 至 10-23 期间按当时一条自相矛盾的规则写下的 11 条本地批次记录，已原样移入 [`local/`](./local/README.md) 存档；它们不代表上游变过。此后本地修订只留在 git 提交里。

## "upstream" 指哪儿：三层镜像拓扑

GitHub 上本仓库（`ethan-jiang-1/pstack`）是 **`backnotprop/pstack` 的 fork**，但这只是建仓方式。说"上游"时，永远指 [`cursor/plugins` 的 `pstack/` 子目录](https://github.com/cursor/plugins/tree/main/pstack)——Poteto（Lauren Tan）在 Cursor 维护的源头，上游 `plugin.json` 的 `homepage`/`repository` 也指向它。

```text
cursor/plugins（monorepo，源头）
   └─ pstack/                 ← "upstream" 就指这个路径
        │  backnotprop 每日核查同步，SYNC-LOG.md 记录
        ▼
backnotprop/pstack（独立分发镜像，非 fork）
        │  GitHub fork 关系：只是建仓来源，内容不再从它同步
        ▼
ethan-jiang-1/pstack（本仓库）
   ├─ main / origin/main    镜像线：cursor 的 pstack 内容 + 镜像侧编辑
   └─ ethan                 main + 三个下划线目录（本目录属于 ethan）
```

| 仓库 | 内容形态 | 判断"上游变了"时的角色 |
|---|---|---|
| [`cursor/plugins`](https://github.com/cursor/plugins) | monorepo 里的 `pstack/` 子目录 | **权威**。有且只有它的 `pstack/` 路径变了，才算上游变化 |
| [`backnotprop/pstack`](https://github.com/backnotprop/pstack) | 内容在仓库根；每日提交 "Sync log: …, no upstream change" | 旁证。它的 `SYNC-LOG.md` 可快速扫一眼，但镜像可能滞后，不作数 |
| 本仓库 | 同 backnotprop 布局 + 三个下划线目录 | 被同步方 |

### 为什么容易搞混

- GitHub API 里本仓库的 `parent`/`source` 都是 `backnotprop/pstack`，乍看"原始仓库"是 backnotprop；但 backnotprop 自己的 README 写明它是 cursor/plugins/pstack 的 mirror，也在追 cursor 同步。
- 只盯 backnotprop 的提交流，会把它每天的 "Sync log" 提交误当成上游变化。
- 一句话：**两层镜像，一个源头**。fork 关系回答"仓库从哪儿复制来"，不回答"内容从哪儿来"。

### 怎么查上游有没有更新

本机 remotes（2026-12 配置；换机器 clone 后需重加）：

```bash
git remote add upstream    https://github.com/cursor/plugins.git      # 权威上游
git remote add backnotprop https://github.com/backnotprop/pstack.git # 可选旁证
```

核查命令（`<同步点>` 取[已有记录](#已有记录)最新一条的上游短 SHA，当前是 `ecaecf2`，对应 `0.15.51`）：

```bash
git fetch upstream main
git log --oneline <同步点>..upstream/main -- pstack/
git diff --stat <同步点> upstream/main -- pstack/   # 双保险：内容级比对
```

- 输出为空 = 上游没变：不编号、不写记录。
- 有输出 = 上游变了：按 [`MIRROR.md`](../../MIRROR.md) 把快照导入 `main`，再走下面[每次同步的流程](#每次同步的流程)，编号取下一个同步序号。
- `plugin.json` 的 `version` 跳变是最直观的信号，但没有跳变不代表没变化，一切以 `pstack/` 路径的 diff 为准。
- 快速旁证：`git fetch backnotprop main && git show backnotprop/main:SYNC-LOG.md | head -20`。

## 与当前解读的边界

`_change_log/` 回答"上游从什么变成什么、为什么需要改解读"；[`_digested/system/`](../01_system-architecture/README.md)、[`_digested/patterns/`](../02_core-mechanisms/README.md)、[`_digested/skills/`](../05_skill-reference/README.md) 只描述当前行为与当前结构。

版本对比、旧行为、同步批次等时间性解释写在这里。同步完成后，当前解读页要改写成不依赖历史背景也能成立的说明。

## 编号就是同步次数

| 编号 | 含义 |
|---|---|
| `0001` | 消化层建立时的上游基线：`0.15.25`（`e5136d8`） |
| `0002` | 第二次同步：`0.15.25` → `0.15.51`（`e5136d8..ecaecf2`） |

下一个上游变化才轮得到 `0003`。批次、review、改错别字都不占号。

## 为什么需要这个

pstack 以上游 PR 与版本号的形式持续演进：新增 skill、重写 playbook、改模型默认值、调整 harness 映射。这些变更会让 `_digested` 的解释过时，也会让 FAQ 的结论失效。没有一份同步记录，就不知道哪些页面需要复查。

## 每条记录包含

- 同步窗口（日期 + 上游版本号 + commit 跨度）
- 核心主题
- 按文件域拆解（skills / playbooks / agents / docs / 配置）
- 对 `_digested` 的影响评估（🟢🟡🔴）
- 对 `_faq_on_digested` 的影响评估
- 对 `_handbook_for_agent_engineering/` 的影响评估
- 优先级建议

## 命名约定

```text
NNNN-{descriptor}.md
```

- `NNNN`：同步序号，4 位补零。第一次同步是基线 `0001`，此后每次上游变化递增。
- `descriptor`：简短、kebab-case，描述这次同步的主题或版本。
- 补充的执行计划用下划线前缀，例如 `_plan-NN-{描述}.md`（NN 与记录的同步序号对齐）；只有影响面很大时才单独建文件。
- [`local/`](./local/README.md) 里的编号是历史批次号，与这里的同步序号无关，也不再新增。

## 已有记录

| 编号 | 内容 |
|---|---|
| [0001](./0001-baseline.md) | 消化层建立时的上游基线（`0.15.25`，`e5136d8`） |
| [0002](./0002-0.15.25-to-0.15.51.md) | 第二次同步：`0.15.25` → `0.15.51`；60 skills / 22 playbooks / Opus-first；执行计划见 [`_plan-02`](./_plan-02-0.15.51.md) |

## 目录结构

```text
_change_log/
├── README.md
├── _TEMPLATE.md
├── 0001-baseline.md          # 第 1 次同步：0.15.25 基线
├── 0002-0.15.25-to-0.15.51.md # 第 2 次同步：0.15.51
├── _plan-02-0.15.51.md       # 0002 的执行计划
└── local/                    # 本地修订存档（不是同步记录，不再新增）
    ├── README.md
    ├── 0002-0.15.25-validation.md
    ├── 0003-external-corroboration.md
    └── …（0004–0012）
```

## 每次同步的流程

0. 前置：先按上文["怎么查上游有没有更新"](#怎么查上游有没有更新)确认 `pstack/` 有变化；没变化就整段流程都不用走，也不编号。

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

4. 读上游 diff，按 [`_TEMPLATE.md`](./_TEMPLATE.md) 写新一条记录，编号取下一个同步序号。

5. 按影响矩阵更新 `_digested/`、`_faq_on_digested/`、`_handbook_for_agent_engineering/`。先改索引与路由页，再改单页。

6. 一致性检查，跑一次脚本而不是逐页目测：

   ```bash
   python3 _digested/tools/check_docs.py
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
- 上游没变就不写、不编号。本地修订也不写：理由进 `MAINTAINING.md` 或对应目录的说明，成批的历史只留在 [`local/`](./local/README.md)。
