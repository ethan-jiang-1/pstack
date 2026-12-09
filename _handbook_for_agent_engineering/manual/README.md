# 手册目录

7 章，按机制与取舍组织。不要顺读；从你卡住的地方进入，拿到一个 skill、playbook 或字段，再回到工作。

> 只使用 pstack 的 skill、playbook、字段、角色与状态；没有 pstack 依据的章节不建。结构见 [PLAN.md](../PLAN.md)，术语见 [CONTEXT.md](../CONTEXT.md)。

## 七章

| 章 | 主题 | 回答什么 |
|---|---|---|
| [1 意图与入口](./intent.md) | prompt、mode、playbook、skill | 一句话怎样变成一个能开工的任务，入口怎么选 |
| [2 设计与计划](./design.md) | data shape、`architect`、`prototype`、`arena`、plan | 写代码前先把形状定下来，工作太大时怎么切 |
| [3 委派与自主](./delegate.md) | subagent、brief、角色、上下文、授权、长任务 | 哪些事交出去，怎么交，交出去后怎么不被带偏 |
| [4 验证与落地](./verify.md) | `tdd`、验证 skill、`benchmark-checklist`、verdict、patch-id | 什么算完成，证据从哪来，栈怎么落地 |
| [5 对抗与评审](./review.md) | `interrogate`、`blast-radius`、`no-comments`、形式验证 | 怎么让别人来拆，拆出来的东西怎么判 |
| [6 环境与复利](./environment.md) | `correct`、`reflect`、`encode-lessons-in-structure`、团队 | 同一个错怎么不再犯，经验怎么变成结构 |
| [7 定位与边界](./positioning.md) | 不写 spec、手动 router、非作者 verdict、买什么不买什么 | pstack 为什么长成这样，什么时候别用 |

## 按卡点进入

| 你现在的感觉 | 先读 | 你会拿到 |
|---|---|---|
| 请求说不清，不知道 prompt 写什么 | [1.1 prompt 的五项](./intent.md) | 一条能进 mode 的 prompt |
| 不知道用 mode 还是单 skill | [1.2 入口选择](./intent.md) | 一个入口决定 |
| 步骤散在聊天里，不知道先做什么 | [1.3 playbook 与 todo](./intent.md) | 一个开工前就能看见的路线 |
| 写代码前不知道 data shape | [2.1 先给数据一个形状](./design.md) | 输入、输出、失败出口 |
| 代码跨函数边界，不知道接口怎么定 | [2.2 `architect`](./design.md) | 两个候选形状与选择标准 |
| 设计拿不准，想先看几个方案 | [2.3 `prototype` 与 `arena`](./design.md) | 一个可比较的产物，或一组候选 |
| 工作太大，不知道怎样切 | [2.4 切片与 plan](./design.md) | 四个 checkpoint，或一个 multi-phase plan |
| 派了 subagent，回来失控 | [3.1 Subagent 与 brief](./delegate.md) | 一份能独立执行的 brief |
| 不知道哪些事该问人 | [3.2 授权与自主](./delegate.md) | 可逆 / 不可逆 / 产品取舍的边界 |
| 上下文快满了 | [3.3 上下文与长任务](./delegate.md) | 分派、暂停、接手的处理 |
| 测试绿了但不确定兑现 | [4.1 `tdd` 与真实产物](./verify.md) | 一条能打开看的证据 |
| 性能数字没有方法 | [4.2 `benchmark-checklist`](./verify.md) | 七问与 `inconclusive` 的条件 |
| 绿 CI 被当成可以合 | [4.3 verdict 与 patch-id](./verify.md) | 非作者 verdict 与连续段 |
| 评审要么挑刺要么放行 | [5.1 `interrogate`](./review.md) | 只留跑得出来的发现 |
| 小改动怕炸到别处 | [5.2 `blast-radius`](./review.md) | 让改动安全的那个事实 |
| 注释噪音混进 diff | [5.3 `no-comments`](./review.md) | 删除与裁决 |
| PR 卡在 merge-ready 之前 | [5.4 `babysit` 与落地](./review.md) | 推到可合并，不替你合 |
| 同一个错误反复出现 | [6.1 `correct`](./environment.md) | 一条会失败的检查 |
| 会话经验留不下来 | [6.2 `reflect`](./environment.md) | Accepted / Rejected / Backlog |
| 能编码的规则还停留在文字 | [6.3 `encode-lessons-in-structure`](./environment.md) | 结构约束或验证 skill |
| 不知道为什么没有 spec、router 为什么手动 | [7.1–7.2](./positioning.md) | 取舍与代价 |
| 不知道 verdict 为什么必须非作者 | [7.3–7.4](./positioning.md) | 取舍与边界 |

## 每章四层

1. **一句话。** 这一章的核心判断。
2. **背后的判断。** 为什么这样设计，买什么、不买什么。
3. **怎么做。** 具体动作、字段、例子。
4. **代价与源码。** 什么时候不成立，断言对应哪个文件。

## 硬核附录

要核对精确规则、字段、角色或检查器时，去 [硬核附录 A：源码级机制](../hardcore/source.md) 与 [B：检查器与维护](../hardcore/checker.md)。

需要机制层解释（为什么这样拆、源码位置、代价）时，去 [系统总览](../../_digest/system/README.md) 与 [机制索引](../../_digest/patterns/README.md)；需要按操作者的判断与动作来想时，去 [pstack 思路](../../_faq_on_digest/README.md)。手册只讲 pstack 的概念、用法与取舍，不重复这两层。
