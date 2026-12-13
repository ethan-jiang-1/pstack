# 本地修订 0011: 手册第 7 章「定位与取舍」

**日期**: 2026-10-22

**上游版本**: `0.15.25`（`plugin.json`），未变化

**上游位置**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本批只改三个下划线目录

## 核心主题

给手册补第 7 章「定位：pstack 为什么长成这样」。前六章讲 pstack 怎么工作；这一章用 pstack 自己的术语讲它为什么这样拆：不写 spec、单一手动 router、非作者 verdict、拥有流程但保留单点。外部框架的对照仍留在 FAQ 17 与 digest 的同类做法，手册只给判断和链接；第 7 章不做采用决定，采用判断仍回 FAQ 17。每个单元先回指前面讲机制的章节，再讲取舍，避免变成“第二课程”。

## 章节结构

| 单元 | 讲的取舍 | 源码 |
|---|---|---|
| 7.1 | 不写 spec；prompt 五项、plan 文件、brief 三处意图 | `README.md#why-are-there-no-planning-skills`、`docs/guide/02`、`multi-phase-plan`、`orchestrate#The brief` |
| 7.2 | 单一手动 router；步骤进 todo；`skip` | `poteto-mode#Playbooks`、`#Non-negotiables` |
| 7.3 | 非作者 verdict、patch-id、连续段 | `shipping` 第 1–3 步 |
| 7.4 | 拥有流程但保留单点：mode、`figure-it-out`、`sharpen` | 对应 SKILL.md |
| 7.5 | 买什么 / 不买什么 | 7.1–7.4 的源码 + harness 可移植性 |

章首保留手册的三层：`## 背后的判断`、`### 它不解决什么`、`### 这一节的外部对照`；7.1–7.4 分别回指 1.4、1.2、4.4/5.3、1.2/5.3。不引入外部方法名，也不放外部 URL。

## 改动清单

| 位置 | 改动 |
|---|---|
| `manual/positioning.md` | 新增第 7 章正文 |
| `manual/README.md` | 卡点表加两条；「六章」→「七章」；章节列表加第 7 章 |
| `README.md` | 手册列表加第 7 章；范围加“取舍与边界”；“手册不管什么”改为“不比较外部方法、不替读者做采用决定”；“读完了还缺什么”加定位入口 |
| `PLAN.md` | 手册 6 章 → 7 章；加第 7 章单元与源码 |
| `PROVENANCE.md` | 补 7.1–7.5 的映射；更新“明确不覆盖”的 spec 说明 |
| `tutorial/after-tutorial.md` | 六种 → 七种；加定位卡点；六章 → 七章 |
| `tutorial/README.md`、`tutorial/11-improve-the-environment.md` | 六章 → 七章 |
| `manual/define.md`、`verify.md`、`ship-run-and-evolve.md` | 从机制章加一条指向第 7 章的链接 |
| `_digest/README.md` | 手册 6 章 → 7 章 |

## 对 `_handbook_for_agent_engineering/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| `manual/positioning.md` | 🔴 新增 | 定位与取舍 |
| 入口与映射 | 🟡 已改 | 章节计数、卡点表、源码映射 |
| 其余章节 | 🟢 不涉及 | 机制解释不变 |

## 对 `_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| `README.md` | 🟡 已改 | 手册章数 6 → 7 |
| `_change_log/` | 🟡 已改 | 本记录与索引 |

## 对 `_faq_on_digest/` 的影响

| 位置 | 影响程度 | 说明 |
|---|---|---|
| 全部 | 🟢 不涉及 | 手册只从 FAQ 17 取判断与链接 |

## 核对记录

- [x] `python3 _digest/tools/check_docs.py` 退出码 0
- [x] 第 7 章有 `## 背后的判断`、`### 它不解决什么`、`### 这一节的外部对照`
- [x] 章节内没有外部框架名、外部 URL；外部对照只给判断与链接
- [x] 第 7 章不做采用决定；采用判断回 FAQ 17
- [x] 第 7 章回指 1.2/1.4/4.4/5.3；对应机制章也回链第 7 章
- [x] 六章 → 七章的引用全部更新
- [x] 三个下划线目录以外无改动（脚本 `guard`）
