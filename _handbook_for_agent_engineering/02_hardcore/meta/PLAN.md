# pstack 手册：结构

> 一本以 pstack 为解剖样本的 Agent Engineering 手册。先用总纲提炼核心思想与正反取舍（正面继承、反面躲避），再用教程跑通一次端到端主线，手册按机制深挖规则与代价，硬核附录给源码级细节与门禁。
>
> 每条行为断言必须能落回上游源码；外部实证与社区争议统一溯源至 `_digested/06_comparisons-and-critiques/`。写作约束见 [`STYLE.md`](./STYLE.md)，术语见 [`CONTEXT.md`](./CONTEXT.md)，逐页源码映射见 [`PROVENANCE.md`](./PROVENANCE.md)。

## 双轨结构（顶层仅 2 个子目录，其余全进孙目录）

| 轨道 / 目录 | 读者 | 回答什么 | 规模 |
|---|---|---|---|
| **顶层入口** [`README.md`](../../README.md) | 所有人 | 分众导流 + 全手册 17 张图索引 + 关联 `_change_log/` 最近随记 | 1 页 |
| **轨道 1 · 领人入门** [`01_getting_started/`](../../01_getting_started/README.md) | 首次接触与动手实践者 | [`CORE_IDEAS.md`](../../01_getting_started/CORE_IDEAS.md)（7 条第一性原理 + 正反账本）+ [`tutorial/`](../../01_getting_started/tutorial/README.md)（10 页端到端实战） | 1 + 10 页，10 张图 |
| **轨道 2 · 硬核深潜** [`02_hardcore/`](../README.md) | 架构借鉴、改造与审计者 | [`manual/`](../manual/README.md)（7 章深度机制与取舍）+ [`audit/`](../audit/source.md)（源码精确核对与 11 道门禁）+ [`meta/`](./CONTEXT.md)（术语/蓝图/映射/写作契约） | 7 + 2 + 4 页，7 张图 |

## 核心总纲：1 页

- [`CORE_IDEAS.md`](../../01_getting_started/CORE_IDEAS.md)：提炼 7 条剥离 Cursor 外壳仍成立的 Agent Engineering 核心支柱（验证长杆、确定性路由反转、生产/裁判物理隔离、实跑证伪与补丁指纹、反散文升维与盲测消融、不可靠分布式节点容错、可审计判断词汇），配正反面继承/躲避总表、信任架构全景图与 ROI 四象限图。

## 教程：10 页

| 页 | 讲什么 | 你会拿到 |
|---|---|---|
| 00 | 先把"什么算对"说清楚：prompt 的五个位置 | 一条能进 mode 的 prompt |
| 01 | 选入口：`/poteto-mode` 还是单 skill | 一个入口决定 |
| 02 | 把顺序摆出来：playbook 步骤进 todo | 一个开工前就能看见的路线 |
| 03 | 先给数据一个形状 | 输入、输出、失败出口 |
| 04 | 先画形状再写代码：`architect`、`prototype`、`arena` | 两个候选形状，或一个可比较的原型 |
| 05 | 切成可验证的单元 | 四个 checkpoint，或一个 multi-phase plan |
| 06 | 把工作交出去：kickoff 与 `worker.md` | 一份能独立执行的 brief |
| 07 | 用证据收口：`tdd`、真实产物、非作者 verdict | 一条能打开看的证据 |
| 08 | 落地：连续段、patch-id、`babysit` | 一段 verified run |
| 09 | 把经验写回环境：`correct`、`reflect`、`automate-me` | 一条会失败的检查，或一次环境改动 |

## 手册：7 章

| 章 | 主题 | 主要源码 |
|---|---|---|
| 1 | 意图与入口：prompt、显式路由、步骤锁、反 spec 取舍 | `docs/guide/02`、`poteto-mode`、`feature` |
| 2 | 设计、拓扑与切片：data shape、`architect`、`prototype`、`hillclimb`、三类 fan-out、`multi-phase-plan` | `architect`、`arena`、`swarm`、`interrogate`、`prototype`、`hillclimb`、`feature` |
| 3 | 委派与容错自主：`worker.md`、fresh、九行角色、授权、`autopilot-full` 分布式容错 | `poteto-mode`、`worker.md`、`setup-pstack`、`autopilot-full` |
| 4 | 验证、证据与落地：四道防线、`verify-*`、`benchmark-checklist`、verdict、patch-id、`show-me-your-work` | `tdd`、`create-verification-skill`、`benchmark-checklist`、`shipping`、`show-me-your-work` |
| 5 | 对抗与形式验证：`interrogate`、`blast-radius`、`no-comments`、TLA+/Lean4 + `statechart`、`babysit` | `interrogate`、`blast-radius`、`no-comments`、`create-formal-verification-skill`、`statechart`、`babysit` |
| 6 | 环境、反散文与复利：`correct` 短视 Agent 公理、`no-prose` 盲测消融、`eval` 盲评纪律、`reflect`、团队 | `correct`、`no-prose`、`eval`、`reflect`、`automate-me` |
| 7 | 定位、争议与边界：三条路线、七条外部批评、ROI 四象限与三道自检题 | `README.md`、`shipping`、`_digested/06_comparisons-and-critiques/*` |

## 硬核附录：2 页

| 页 | 回答什么 |
|---|---|
| A 源码级机制 | 60 个 skill 里谁会被模型触发、22 份 playbook 骨架、verdict 与 patch-id 精确规则、九行角色、跨 Harness 映射 |
| B 检查器与维护 | `check_docs.py` 十项门禁、页面契约、SVG 空间隐喻与渲染核查、新增页面清单 |

## 明确不覆盖

pstack 不写 spec，不做需求发现，不做发布 / 灰度 / 回滚 / 发布后监控，也没有组织级多人协作审批链。它止步于 verified landing；部署只是 **Always pause** 里的一个不可逆动作。

## 结构约束

1. **术语锚定源码。** 禁用旧版自造框架黑话（见 [`STYLE.md`](./STYLE.md)），不给 pstack 之外的虚构步骤起名；允许做清晰的第一性原理抽象，但每条抽象必须能落回真实源码或 `_digested/06_comparisons-and-critiques/`。
2. **SVG 必须有空间隐喻，且随正文就近存放。** 图放在对应主题目录的 `figures/` 孙目录（如 [`01_getting_started/figures/`](../../01_getting_started/figures/)、`tutorial/figures/`、`manual/figures/`、`audit/figures/`）；拒绝纯文字色块拼盘，每张图表达明确的系统边界、状态机、防线漏斗、拓扑或决策象限，改图后用 `rsvg-convert` 渲染复核零溢出。
3. **每页开头一句话。** 先给核心判断，再展开；手册章固定含 `## 背后的判断`、`## 代价与边界`、`### 它不解决什么`、`## 源码`。
4. **门禁 0 findings。** 提交前必须跑 [`_digested/07_doc-checker/check_docs.py`](../../../_digested/07_doc-checker/check_docs.py) 并以退出码 0 通过。
5. **不写历史。** 页面只描述当前行为；上游演进留给 `_digested/_change_log/`。
