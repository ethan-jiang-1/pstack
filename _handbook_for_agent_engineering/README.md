# Agent Engineering 手册（以 pstack 为解剖样本）

这是一本以 pstack 为真实工程样本、面向实践者的 Agent Engineering 手册。它不做 `SKILL.md` 的机械翻译，而是先**抽象出 pstack 最鲜明的七条核心思想与正反取舍（正面继承、反面躲避）**，再按“实战路线 → 深度机制 → 源码与门禁核对”逐层展开。

全书分四层，从思想到源码：

| 层 | 给谁 | 回答什么 |
|---|---|---|
| [**0. 核心思想与正反取舍**](./CORE_IDEAS.md) | 所有人（第一读物） | pstack 最鲜明的 7 条第一性原理，以及正面继承 vs 反面躲避全账本 |
| [1. 实战教程](./tutorial/README.md) | 第一次上手 | 一次真实任务怎样从 prompt 走到落地，10 页一条连续主线 |
| [2. 机制与取舍手册](./manual/README.md) | 深度使用与架构借鉴 | 路由、三拓扑、分布式容错、四道防线、Patch-ID、证伪评审、盲测消融，7 章 |
| [3. 硬核附录 A](./hardcore/source.md) · [B](./hardcore/checker.md) | 要 fork、改造或审计 | 源码级精确计数、角色/模型表、跨 Harness 映射、十项自动门禁，2 页 |

![手册四层阅读路线](./figures/handbook-arc.svg)

> **读图判断：** 先读红块 `CORE_IDEAS.md` 抢走核心思想与正反账本，再决定要跑教程、抄机制还是查硬核附录。

## 按你的目标切入

| 你现在最关心什么 | 直接进这里 | 你会拿到什么 |
|---|---|---|
| 想迅速抓住 pstack 真正厉害的地方，以及哪些坑必须躲开 | [**核心思想与正反取舍**](./CORE_IDEAS.md) | 7 条跨框架原则 + 正反继承/躲避总表 + 信任架构全景图 |
| 第一次用，想按一条真实任务跑完闭环 | [教程 00](./tutorial/00-start-here.md) | 一条带 done check 与 proof 的可执行 prompt |
| 正在做自己的 Agent 工程体系，想抄走最硬核的机制 | [委派与容错](./manual/delegate.md) · [验证与落地](./manual/verify.md) · [环境与消融](./manual/environment.md) | 分布式容错模型、瑞士奶酪防线、Patch-ID 状态机、`no-prose` 盲测消融 |
| 拿不准什么时候该上重流程、什么时候纯属过度设计 | [定位与边界](./manual/positioning.md) | ROI 四象限、外部争议交锋与三条路线对照 |
| 要核对源码、跨编辑器移植或改动本仓库文档 | [硬核附录 A](./hardcore/source.md) · [B](./hardcore/checker.md) | 精确字段、Harness 映射表与 `check_docs.py` 十项检查 |

## 两条贯穿教程的例子

教程 00–09 用两条连贯的真实任务线把机制串起来，避免碎片化技巧罗列：

- **00–02** 用“导出丢最后一行”讲意图压缩、显式入口与反概括步骤锁。
- **03–09** 用“列表页批量归档”讲代数数据形状、跨边界选型、并发切片、委派、证据、落地和约束升维。

## 这本书怎么保证扎实且不自嗨

1. **事实锚定真实源码。** 每条行为断言都能落回 `skills/`、`agents/` 或 `docs/guide/`；写不出源码出处的删掉。
2. **正反双视角，不写软文。** 每一项核心设计都同时给出“正面继承什么”和“反面躲避什么”，外部实验与社区批评统一溯源到 [`_digested/landscape/`](../_digested/landscape/README.md)。
3. **图文有空间隐喻。** 全部 SVG 均按统一视觉语义绘制（信任边界、防线漏斗、状态机、升维金字塔、拓扑对照、ROI 象限），拒绝纯文字色块拼盘。
4. **脚本门禁兜底。** [`_digested/tools/check_docs.py`](../_digested/tools/check_docs.py) 自动校验下划线守卫、链接、锚点、计数、图、事实、页面契约、术语、交叉引用和覆盖；提交前必须 0 findings。

## 和仓库内另外两层文档的分工

- [`_digested/`](../_digested/README.md)：系统架构拆解、36 个非 principle skill 单页解读，以及唯一登记外部来源与强度的 [`landscape/`](../_digested/landscape/README.md)。
- [`_faq_on_digested/`](../_faq_on_digested/README.md)：面向操作者的 7 个高频决策问答（从“看不懂代码怎么验”到“精髓与外部回声”）。
- **本手册（`_handbook_for_agent_engineering/`）**：把 pstack 抽丝剥茧为可迁移的 Agent Engineering 核心思想、正反取舍、实战路径与源码级参考。
