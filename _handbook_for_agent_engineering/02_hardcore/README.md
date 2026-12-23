# 硬核深潜：机制拆解、源码核对与维护契约

> **给谁看：** 已经跑过基础闭环，正在搭建自己的 Agent 工程体系、想照抄最硬核机制（分布式容错 / Patch-ID 状态机 / 盲测消融 / 形式验证）、或准备 Fork、移植与审计本仓库源码的工程师。
>
> 返回 [手册总入口](../README.md) · 想先看思想总览与 10 页实战教程去 [领人入门 `01_getting_started/`](../01_getting_started/README.md)

---

## 三个孙目录：按深度各取所需

| 孙目录 | 装什么 | 什么时候进这里 |
|---|---|---|
| [**`manual/`**](./manual/README.md)（7 章机制手册） | 意图与路由、三类 fan-out 拓扑、分布式容错委派、四道证据防线与 Patch-ID、对抗与形式验证、反散文盲测消融、外部争议与 ROI 定位 | 遇到具体工程卡点，想弄懂**背后的判断、正反取舍和真实代价** |
| [**`audit/`**](./audit/source.md)（2 页硬核附录） | [A 源码级机制](./audit/source.md)（精确计数、9 行角色表、跨 Harness 映射）· [B 检查器与维护](./audit/checker.md)（`check_docs.py` 11 道自动门禁） | 要核对精确字段、跨编辑器移植、或修改本仓库文档前查门禁 |
| [**`meta/`**](./meta/CONTEXT.md)（4 份架构契约） | [术语表 `CONTEXT.md`](./meta/CONTEXT.md) · [逐页源码映射 `PROVENANCE.md`](./meta/PROVENANCE.md) · [全书结构 `PLAN.md`](./meta/PLAN.md) · [禁用词契约 `STYLE.md`](./meta/STYLE.md) | 审校口径、核对出处、扩展新章或写自动化脚本时查阅 |

---

## 按工程卡点直达（跳过前戏，直接抄硬货）

| 你手头的硬骨头 | 直达章节 | 配套硬核图解 |
|---|---|---|
| 多 Agent 一并行就互相踩文件，或者分不清 `swarm`/`arena`/`interrogate` 怎么合 | [第 2 章：设计、拓扑与切片](./manual/design.md) | [`fanout-topologies.svg`](./manual/figures/fanout-topologies.svg) |
| 想跑通宵 / 多天自治任务，怕 Agent 假死、活锁或自己偷偷放宽门禁 | [第 3 章：委派与容错自主](./manual/delegate.md) | [`autopilot-fault-tolerance.svg`](./manual/figures/autopilot-fault-tolerance.svg) |
| Stacked PR 怕夹带未验代码，rebase 后不知道旧 verdict 还算不算数 | [第 4 章：验证、证据与落地](./manual/verify.md) | [`shipping-state-machine.svg`](./manual/figures/shipping-state-machine.svg) |
| AI Review 全是风格嘴炮，或并发竞态靠单测永远抓不住 | [第 5 章：对抗与形式验证](./manual/review.md) | [`05-review.svg`](./manual/figures/05-review.svg) |
| `AGENTS.md` 和 rules 越写越长却不管用，想用数据砍掉无效散文 | [第 6 章：环境、反散文与复利](./manual/environment.md) | [`constraint-ablation.svg`](./manual/figures/constraint-ablation.svg) |
| 评估 ROI、听懂社区最锋利的 7 条批评与 2 条常见误读 | [第 7 章：定位、争议与边界](./manual/positioning.md) | [`inherit-vs-avoid.svg`](../01_getting_started/figures/inherit-vs-avoid.svg) |
| 核对 60 skill / 22 playbook 骨架、9 行默认模型与非 Cursor 映射 | [附录 A：源码级机制](./audit/source.md) | [`source-map.svg`](./audit/figures/source-map.svg) |
| 看懂 `check_docs.py` 11 道门禁（含 `#06 svg` 校验）并维护文档 | [附录 B：检查器与维护](./audit/checker.md) | [`checker-flow.svg`](./audit/figures/checker-flow.svg) |

> 第 1 章 [意图与入口](./manual/intent.md) 深入拆解 59/60 手动路由与反 spec 取舍，直接复用入门教程里的 `00-five-slots.svg`、`01-entry.svg`、`02-order.svg`。

---

## 本区全部 7 张图解 ↔ 对应正文

| 图解位置 | 核心隐喻 | 对应阅读页 |
|---|---|---|
| [`manual/figures/fanout-topologies.svg`](./manual/figures/fanout-topologies.svg) | 同一种 fan-out 原语的三种截然不同拓扑 | [第 2 章：设计、拓扑与切片](./manual/design.md#23-同一种-fan-out-原语三种截然不同的多-agent-拓扑) |
| [`manual/figures/autopilot-fault-tolerance.svg`](./manual/figures/autopilot-fault-tolerance.svg) | `Assume the VM dies` 分布式容错架构 | [第 3 章：委派与容错自主](./manual/delegate.md#34-autopilot-full把长周期-agent-当作不可靠分布式节点) |
| [`manual/figures/shipping-state-machine.svg`](./manual/figures/shipping-state-machine.svg) | Verdict + `git patch-id` 存活状态机 | [第 4 章：验证、证据与落地](./manual/verify.md#44-第-3-层与落地闸门非作者-verdict连续段与-patch-id-状态机) |
| [`manual/figures/05-review.svg`](./manual/figures/05-review.svg) | 对抗实跑证伪与 TLA+/Lean4 光谱 | [第 5 章：对抗与形式验证](./manual/review.md) |
| [`manual/figures/constraint-ablation.svg`](./manual/figures/constraint-ablation.svg) | 约束升维金字塔 + A/B/C 盲测消融漏斗 | [第 6 章：环境、反散文与复利](./manual/environment.md) |
| [`audit/figures/source-map.svg`](./audit/figures/source-map.svg) | 机制断言 → 上游真实源码文件映射 | [附录 A：源码级机制](./audit/source.md) |
| [`audit/figures/checker-flow.svg`](./audit/figures/checker-flow.svg) | `check_docs.py` 11 道自动门禁流水线 | [附录 B：检查器与维护](./audit/checker.md) |

---

## 关联体系解剖、外部实证与最近随记

- **系统部件与 36 个单 skill 逐页解剖**：[`_digested/01_system-architecture/README.md`](../../_digested/01_system-architecture/README.md) · [`_digested/02_core-mechanisms/README.md`](../../_digested/02_core-mechanisms/README.md) · [`_digested/05_skill-reference/README.md`](../../_digested/05_skill-reference/README.md)
- **外部实验、同类对比与批评强度分级**：[`_digested/06_comparisons-and-critiques/README.md`](../../_digested/06_comparisons-and-critiques/README.md)
- **最近上游同步与本地审订随记**：[`0002（0.15.25 → 0.15.51）`](../../_digested/_change_log/0002-0.15.25-to-0.15.51.md) · [`_change_log/` 总目录](../../_digested/_change_log/README.md) · [`local/` 历史研究随记](../../_digested/_change_log/local/README.md)
- **操作者视角的高频问答**：[`_faq_on_digested/README.md`](../../_faq_on_digested/README.md)
