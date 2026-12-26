# Agent Engineering 手册（以 pstack 为解剖样本）

这是一本以 pstack 为真实工程样本、面向实践者的 Agent Engineering 手册。它不做 `SKILL.md` 的机械翻译，而是先**抽干 pstack 最鲜明的七条核心思想与正反取舍（正面继承、反面躲避）**，再按两条明确分众的阅读轨道展开——**全目录只留两个子目录，谁该进哪扇门一眼看清**：

![手册双轨分众阅读路线](./01_getting_started/figures/handbook-arc.svg)

> **读图判断：** 别把整本手册从头啃到尾。先按你的目标二选一：第一次上手走左轨 [`01_getting_started/`](./01_getting_started/README.md)，造系统或查源码走右轨 [`02_hardcore/`](./02_hardcore/README.md)。

---

## 一、先对号入座：不同的人走哪条道

| 你现在的状态 | 直接进这扇门 | 推荐阅读顺序 | 你会带走什么 |
|---|---|---|---|
| **刚听说土豆姐 / pstack**，想 15 分钟抓灵魂、再跑通第一次任务 | [**`01_getting_started/`（领人入门）**](./01_getting_started/README.md) | 1. [核心思想与正反取舍](./01_getting_started/CORE_IDEAS.md)<br>2. [10 页实战教程（00–09）](./01_getting_started/tutorial/README.md) | 7 条跨框架原则、正反继承/躲避账本、一条可执行的 prompt 与端到端落地闭环 |
| **正在搭自己的 Agent 工程体系**，想抄硬核机制、Fork 改造或做源码审计 | [**`02_hardcore/`（硬核深潜）**](./02_hardcore/README.md) | 1. [7 章深度机制手册](./02_hardcore/manual/README.md)<br>2. [源码级精确核对](./02_hardcore/audit/source.md) & [自动门禁](./02_hardcore/audit/checker.md)<br>3. [术语 / 映射 / 契约](./02_hardcore/meta/CONTEXT.md) | 分布式容错、四道防线、Patch-ID 状态机、`no-prose` 盲测消融、跨 Harness 映射与 11 道自动门禁 |
| **想把 pstack 的好思想直接递给外部业务仓 Coding Agent 自主取用** | [**`_for_coding_agents/`（面向 Coding Agent）**](../_for_coding_agents/README.md) | 按工作形态选 4 个稳态包，或按单任务直投 `focused-briefs/` | 无 SVG、脱离 Cursor 绑定的思考框架、状态对策、跨 harness 原语与克制边界 |
| **刚刷到土豆姐，或正苦于 Agentic 边角 Bug 复发、想看高频硬问与图文解析** | [**`_faq_on_digested/`（6 个高频硬问）**](../_faq_on_digested/README.md) | 01 值不值 · 02 凭什么猛 · 03 怎么抄 · 04 根治重复 Bug · 05 熵与信噪比 · 06 高阶提示词 | 6 个真实硬问题的直给结论 + 图解 + 可跨仓库直接投喂的干货协议 |
| **想查单个 skill 拆解、系统部件或外部实验印证** | [**`_digested/`（体系解剖）**](../_digested/README.md) | [系统总览](../_digested/01_system-architecture/README.md) · [外部图景](../_digested/06_comparisons-and-critiques/README.md) · [36 个单 skill](../_digested/05_skill-reference/README.md) | 每个部件的源码锚点、外部实验强度分级与反面批评（所有图解已按主题散入各子目录 `figures/`） |

---

## 二、目录结构：2 个子目录 + 孙目录，零杂乱

```text
_handbook_for_agent_engineering/
├── README.md                          ← 你在这里（分众总入口 + 全图速查 + 最近随记关联）
├── 01_getting_started/                ← 子目录 1：领人入门（新手与首次实战）
│   ├── README.md                      · 入门路线与打卡顺序
│   ├── CORE_IDEAS.md                  · 第一读物：7 条核心思想 + 正反取舍账本
│   ├── figures/                       · 全景图：阅读路线 / 信任架构 / ROI 四象限
│   └── tutorial/                      · 孙目录：10 页连贯实战教程（00–09 + tutorial/figures/）
└── 02_hardcore/                       ← 子目录 2：硬核深潜（架构借鉴、改造与审计）
    ├── README.md                      · 硬核导航与按工程卡点直达
    ├── manual/                        · 孙目录：7 章深度机制与取舍（+ manual/figures/）
    ├── audit/                         · 孙目录：源码级精确机制与 11 道门禁（+ audit/figures/）
    └── meta/                          · 孙目录：术语表 / 全书蓝图 / 源码映射 / 写作契约
```

---

## 三、按图索骥：全手册 21 张视觉图 ↔ 对应正文

先看图、再点对应正文，效率最高。每张 SVG 都放在解释它的目录里的 `figures/` 旁边：

### 入门轨道（`01_getting_started/` · 13 张）

| 图解 | 一眼结论 | 对应正文 |
|---|---|---|
| [`handbook-arc.svg`](./01_getting_started/figures/handbook-arc.svg) | 双轨分众路线：左入门、右硬核 | [本页](./README.md) · [入门导航](./01_getting_started/README.md) |
| [`trust-architecture.svg`](./01_getting_started/figures/trust-architecture.svg) | 红墙 `NO SELF`：生产平面与裁判平面物理隔离 | [核心思想与正反取舍](./01_getting_started/CORE_IDEAS.md) |
| [`inherit-vs-avoid.svg`](./01_getting_started/figures/inherit-vs-avoid.svg) | ROI 四象限：哪些正面继承、哪些反面躲避 | [核心思想](./01_getting_started/CORE_IDEAS.md) · [第 7 章定位](./02_hardcore/manual/positioning.md) |
| [`00-five-slots.svg`](./01_getting_started/tutorial/figures/00-five-slots.svg) | 五格 prompt 压实：`done check` 与 `proof` 承重 | [教程 00](./01_getting_started/tutorial/00-start-here.md) · [第 1 章意图](./02_hardcore/manual/intent.md) |
| [`01-entry.svg`](./01_getting_started/tutorial/figures/01-entry.svg) | 放弃自动猜路由：59/60 手动前门换确定性 | [教程 01](./01_getting_started/tutorial/01-choose-entry.md) · [第 1 章意图](./02_hardcore/manual/intent.md) |
| [`02-order.svg`](./01_getting_started/tutorial/figures/02-order.svg) | 步骤原样复制进 todo，禁止概括偷步 | [教程 02](./01_getting_started/tutorial/02-order.md) · [第 1 章意图](./02_hardcore/manual/intent.md) |
| [`03-shape.svg`](./01_getting_started/tutorial/figures/03-shape.svg) | 先定输入/输出/失败出口，消灭散落 `if` 补丁 | [教程 03](./01_getting_started/tutorial/03-shape.md) · [第 2 章设计](./02_hardcore/manual/design.md) |
| [`04-design.svg`](./01_getting_started/tutorial/figures/04-design.svg) | 跨边界按代价升级：`architect` → `prototype` → `arena` | [教程 04](./01_getting_started/tutorial/04-design.md) · [第 2 章设计](./02_hardcore/manual/design.md) |
| [`05-slice.svg`](./01_getting_started/tutorial/figures/05-slice.svg) | 四道切片闸门：先消除共享写入再并发 | [教程 05](./01_getting_started/tutorial/05-slice.md) · [第 2 章设计](./02_hardcore/manual/design.md) |
| [`06-delegate.svg`](./01_getting_started/tutorial/figures/06-delegate.svg) | 派活只写五件事，别把主线程炸了 | [教程 06](./01_getting_started/tutorial/06-delegate.md) · [第 3 章委派](./02_hardcore/manual/delegate.md) |
| [`07-evidence.svg`](./01_getting_started/tutorial/figures/07-evidence.svg) | 四道证据防线（绿 CI 基线 + 三层真正证据） | [教程 07](./01_getting_started/tutorial/07-evidence.md) · [第 4 章验证](./02_hardcore/manual/verify.md) |
| [`08-land.svg`](./01_getting_started/tutorial/figures/08-land.svg) | 只落地从底部开始连续通过验证的那一段 | [教程 08](./01_getting_started/tutorial/08-land.md) |
| [`09-learn.svg`](./01_getting_started/tutorial/figures/09-learn.svg) | 在能生效的最高层修：架构 → 类型/lint → 测试 → 文档 | [教程 09](./01_getting_started/tutorial/09-learn.md) |

### 硬核轨道（`02_hardcore/` · 8 张）

| 图解 | 一眼结论 | 对应正文 |
|---|---|---|
| [`fanout-topologies.svg`](./02_hardcore/manual/figures/fanout-topologies.svg) | `swarm` / `arena` / `interrogate` 三种并发拓扑对照 | [第 2 章：设计、拓扑与切片](./02_hardcore/manual/design.md#23-同一种-fan-out-原语三种截然不同的多-agent-拓扑) |
| [`autopilot-fault-tolerance.svg`](./02_hardcore/manual/figures/autopilot-fault-tolerance.svg) | 把长周期 Agent 当不可靠分布式节点容错 | [第 3 章：委派与容错自主](./02_hardcore/manual/delegate.md#34-autopilot-full把长周期-agent-当作不可靠分布式节点) |
| [`shipping-state-machine.svg`](./02_hardcore/manual/figures/shipping-state-machine.svg) | `git patch-id` 存活判定 + 底部连续验证段落地 | [第 4 章：验证、证据与落地](./02_hardcore/manual/verify.md#44-第-3-层与落地闸门非作者-verdict连续段与-patch-id-状态机) |
| [`05-review.svg`](./02_hardcore/manual/figures/05-review.svg) | 从 `interrogate` 实跑证伪到 TLA+/Lean4 形式验证 | [第 5 章：对抗与形式验证](./02_hardcore/manual/review.md) |
| [`constraint-ablation.svg`](./02_hardcore/manual/figures/constraint-ablation.svg) | `correct` 五层升维 + `no-prose` A/B/C 盲测消融 | [第 6 章：环境、反散文与复利](./02_hardcore/manual/environment.md) |
| [`three-families.svg`](./02_hardcore/manual/figures/three-families.svg) | spec-first / 对话可组合 / evidence-first 三条路线对照 | [第 7 章：定位、争议与边界](./02_hardcore/manual/positioning.md) |
| [`source-map.svg`](./02_hardcore/audit/figures/source-map.svg) | 每条机制断言对应哪份真实源码 | [硬核附录 A：源码级机制](./02_hardcore/audit/source.md) |
| [`checker-flow.svg`](./02_hardcore/audit/figures/checker-flow.svg) | `check_docs.py` 11 道自动门禁（含 `#06 svg`） | [硬核附录 B：检查器与维护](./02_hardcore/audit/checker.md) |

---

## 四、关联最近的同步记录与研究随记

本手册只呈现当前态（基线 `pstack 0.15.51`），历史演进、外部实验溯源与本仓库的架构审订随记统一沉淀在 [`_digested/_change_log/`](../_digested/_change_log/README.md)，按需直达：

| 随记 / 变更记录 | 记录了什么 | 和本手册哪部分对应 |
|---|---|---|
| [上游同步 0002（`0.15.25 → 0.15.51`）](../_digested/_change_log/0002-0.15.25-to-0.15.51.md) | 最近一次上游大版本演进：收紧 `skip` 逃生口、更新 `sharpen` / `no-prose` / `setup-pstack` 与模型面板 | [第 1 章](./02_hardcore/manual/intent.md) · [第 6 章](./02_hardcore/manual/environment.md) · [附录 A](./02_hardcore/audit/source.md) |
| [外部印证随记（0003）](../_digested/_change_log/local/0003-external-corroboration.md) | ThinhDA 路由反例实验、EMNLP 自评偏好、Cognition 架构收敛等外部来源登记表 | [核心思想](./01_getting_started/CORE_IDEAS.md) · [`_digested/06_comparisons-and-critiques/`](../_digested/06_comparisons-and-critiques/README.md) |
| [同类框架对比随记（0009）](../_digested/_change_log/local/0009-spec-driven-landscape.md) | SpecKit / OpenSpec / Superpowers / grill-me / BMAD 横向拆解与来源强度 | [第 7 章：定位、争议与边界](./02_hardcore/manual/positioning.md) |
| [手册定位与三层独立成册随记（0011 · 0012）](../_digested/_change_log/local/0011-handbook-positioning.md) | 为什么拆成 `_digested` / `_faq_on_digested` / `_handbook` 三层及各自边界（[0012](../_digested/_change_log/local/0012-self-contained-trees.md)） | [全书蓝图](./02_hardcore/meta/PLAN.md) · [维护约定](../_digested/MAINTAINING.md) |

---

## 五、这本书怎么保证扎实且不自嗨

1. **事实锚定真实源码。** 每条行为断言都能落回 `skills/`、`agents/` 或 `docs/guide/`；写不出源码出处的删掉（逐页对照见 [`PROVENANCE.md`](./02_hardcore/meta/PROVENANCE.md)）。
2. **正反双视角，不写软文。** 每一项核心设计都同时给出“正面继承什么”和“反面躲避什么”，外部实验与社区批评统一溯源到 [`_digested/06_comparisons-and-critiques/`](../_digested/06_comparisons-and-critiques/README.md)。
3. **脚本门禁兜底。** [`_digested/07_doc-checker/check_docs.py`](../_digested/07_doc-checker/check_docs.py) 自动校验下划线守卫、链接、锚点、计数、图位置与 SVG 内容（XML/禁用符号/计数）、事实、页面契约、禁用术语、交叉引用和覆盖；提交前必须 0 findings。
