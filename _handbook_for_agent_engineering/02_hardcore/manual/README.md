# 手册目录：7 章深度机制与正反取舍

7 章按工程机制组织，每章都回答同一组硬问题：**背后的判断是什么 → 核心机制怎么跑 → 正面继承什么 / 反面躲避什么 → 代价与源码在哪**。不要像教科书一样死背；先读 [核心思想与正反取舍](../../01_getting_started/CORE_IDEAS.md) 抓全貌，再按你卡住的问题直接切入对应章节。

> 术语见 [CONTEXT.md](../meta/CONTEXT.md)，结构与源码映射见 [PLAN.md](../meta/PLAN.md) 与 [PROVENANCE.md](../meta/PROVENANCE.md)。

## 七章总览

| 章 | 主题 | 核心机制与新增深挖 |
|---|---|---|
| [1 意图与入口](./intent.md) | prompt、显式路由、步骤锁 | 59/60 手动触发、反语义猜路由实证、原样进 todo、反 spec 取舍 |
| [2 设计、拓扑与切片](./design.md) | 数据形状、`architect`、三类 fan-out、`hillclimb` | `swarm` / `arena` / `interrogate` 并发拓扑同构对照、四道切片安全门 |
| [3 委派与容错自主](./delegate.md) | `worker.md`、fresh、九行角色、`autopilot-full` | 反加码 bar 纪律、`Assume the VM dies`、副作用探活、Root countersign、三次 rebase 熔断 |
| [4 验证、证据与落地](./verify.md) | 四道防线、`verify-*`、七问、`shipping`、`decisions.tsv` | 瑞士奶酪防线模型、Patch-ID 存活状态机、底部连续验证段、transcript 反向审计 |
| [5 对抗与形式验证](./review.md) | `interrogate`、`blast-radius`、`no-comments`、TLA+/Lean4、`babysit` | 零运行即丢弃证伪评审、Dropped 透明可推翻、`/statechart` 翻译最短反例、评审/合并边界墙 |
| [6 环境、反散文与复利](./environment.md) | `correct`、`no-prose`、`eval`、`reflect`、`automate-me` | 单文件短视 Agent 公理、五层约束升维、A/B/C 盲测消融砍文档、反污染盲评纪律 |
| [7 定位、争议与边界](./positioning.md) | 三条路线、七条外部批评、ROI 四象限 | 正反面社区争议拆解、用 `explain-the-number` 反审 2,500 PR、三道采用自检题 |

## 按工程卡点直达

| 你现在遇到的问题 | 直达小节 | 你会拿到 |
|---|---|---|
| 请求太糊，不知道 prompt 写哪几句才可验收 | [1.1 prompt 的五项](./intent.md#11-prompt-的五项核心承重在-done-check-与-proof) | done check + proof 承重锚点与第一轮复述门 |
| 纠结让模型自动挑 skill 还是手动路由 | [1.2 入口路由](./intent.md#12-入口路由poteto-mode-还是单-skill) | 显式入口决策树与静默失效警示 |
| Agent 总是把多步流程概括掉、偷掉复现和验证 | [1.3 反概括步骤锁](./intent.md#13-反概括步骤锁playbook-必须原样复制进-todo) | 原样进 todo 纪律与当前源码 `n/a` 边界 |
| 代码里 `if` 补丁越写越多，边界一团糟 | [2.1 先定数据形状](./design.md#21-先定数据形状消灭散落的-if-补丁) | 输入联合、结构化结果与穷举失败出口 |
| 跨函数边界拿不准接口，或分不清多 Agent 该怎么合 | [2.2 `architect`](./design.md#22-architect-与-prototype按代价升级设计手段) · [2.3 三类 fan-out](./design.md#23-同一种-fan-out-原语三种截然不同的多-agent-拓扑) | 双形状三标准 + `swarm`/`arena`/`interrogate` 拓扑对照 |
| 大 feature 一并行就互相踩文件 | [2.4 切片与计划](./design.md#24-切片与计划消除共享写入先于加锁) | 四个并发安全 checkpoint 与 `multi-phase-plan` |
| 派出去的 subagent 层层加码、乱提问或上下文腐化 | [3.1 `worker.md`](./delegate.md#31-workermd-与-kickoff反加码的委派契约) · [3.2 Fresh 默认](./delegate.md#32-subagent-类型fresh-默认与九行角色模型) | 反加码 bar 契约、fresh 隔离与九行角色表 |
| 想跑长周期/过夜自主任务，但怕假死、活锁或私放门禁 | [3.4 `autopilot-full`](./delegate.md#34-autopilot-full把长周期-agent-当作不可靠分布式节点) | 副作用探活、三次 rebase 熔断与 Root countersign |
| 测试绿了但真实页面是坏的，不知道怎么建验证基建 | [4.2 验证 skill 基础设施](./verify.md#42-第-2-层真实产物与验证-skill-基础设施) | 访谈仓库、清理不删证、feature map 与维护债警示 |
| 性能报告怀疑是噪声、未调优或测到了空操作 | [4.3 `benchmark-checklist`](./verify.md#43-benchmark-checklist-与-explain-the-number拦截伪数据) | 七问核查与强制 `inconclusive` 红线 |
| Stacked PR 怕夹带未验代码，或 rebase 后不知该不该重验 | [4.4 Verdict 与 Patch-ID](./verify.md#44-第-3-层与落地闸门非作者-verdict连续段与-patch-id-状态机) | 底部连续验证段 + `git patch-id` 存活状态机 |
| AI Code Review 全是风格嘴炮，或并发竞态单测抓不到 | [5.1 `interrogate`](./review.md#51-interrogate用真实运行打破改动消灭嘴炮评审) · [5.4 形式验证](./review.md#54-形式验证与-statechart把-tlalean4-变成日常工程武器) | 实跑证伪（Findings/Dropped）与 TLA+/Lean4 + `statechart` |
| Agent 反复犯同一个错，`AGENTS.md` 越写越长却不管用 | [6.1 `correct`](./environment.md#61-correct同一错误出现两次在最高可行层封死) · [6.2 `no-prose`](./environment.md#62-no-prose-与-eval把提示词当负债用盲测消融删文档) | 五层约束升维 + A/B/C 盲测消融删文档 |
| 评估这套东西值不值、怎么应对团队反对意见 | [7.2 七条批评](./positioning.md#72-听懂外部最锋利的七条批评哪些成立哪些是误读) · [7.3 三道自检](./positioning.md#73-上场前先跑三道自检题) | ROI 四象限与正反取舍账本 |

## 硬核附录与延伸阅读

- 核对精确计数、角色/模型表、跨 Harness 映射与 `check_docs.py` 十项检查 → [硬核附录 A：源码级机制](../audit/source.md) · [B：检查器与维护](../audit/checker.md)
- 系统级拆解与 36 个单 skill 索引 → [`_digested/01_system-architecture/README.md`](../../../_digested/01_system-architecture/README.md) · [`_digested/05_skill-reference/README.md`](../../../_digested/05_skill-reference/README.md)
- 外部实验、同类框架与批评来源强度 → [`_digested/06_comparisons-and-critiques/README.md`](../../../_digested/06_comparisons-and-critiques/README.md)
- 操作者视角的高频问答 → [`_faq_on_digested/README.md`](../../../_faq_on_digested/README.md)
