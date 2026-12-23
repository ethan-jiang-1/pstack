# 1 意图与入口：prompt、显式路由、步骤锁与反 spec 取舍

> 硬核手册 · 第 1 章 ｜ 目录：[硬核总览](../README.md) ｜ 下一章：[第 2 章：设计、拓扑与切片](./design.md) ｜ 入门对应：[教程 00–02（起手三板斧）](../../01_getting_started/tutorial/00-start-here.md)

> **一句话：** 把路由权从模型的概率猜测收回给人，把意图从会漂移的 spec 压进贴近执行的五格 prompt，再用“步骤原样进 todo”锁死关键门禁。

![Prompt 五格压缩管道](../../01_getting_started/tutorial/figures/00-five-slots.svg)

> **读图判断：** 左边一句废话进来，中间五格压实，真正承重的是绿色 `done check` 与琥珀 `proof` 两格。

## 背后的判断

大多数 Agent 工程框架都在试图解决同一个痛点：“用户随口说一句话，怎么让模型自动选对工具和流程？”pstack 的判断非常锋利且反主流——**在顺序敏感的工程任务里，语义自动路由是不可靠的**。

外部可复现对照实验已经给这条判断提供了实证（见 [共鸣与分歧](../../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-1让一个人来选路别让模型猜)）：两个 description 高度重叠的 skill，在三个模型上各跑十次，只要允许模型自动触发——**哪怕把两者的 description 互换**——模型依然每次都选错；改用单一手动 router 写死触发条件后，每次都选对。说明 description 根本不是决定因素。

因此 pstack 押了两个强耦合的赌注：

1. **59/60 个 skill 禁用自动触发（`disable-model-invocation: true`）。** 唯一由自然语言触发的只有装配置用的 `setup-pstack`，其余全部经由手动入口 `/poteto-mode` 或人直接点名。
2. **不写独立 spec，把意图压进贴近执行的三处。** prompt 五格、跨 PR 的 `multi-phase plan`、委派时的 `kickoff`——实现完毕不需继续维护，消灭第二份会漂移的事实源。

## 1.1 prompt 的五项：核心承重在 done check 与 proof

pstack 不要求先写重型 spec，而是建议把一次请求压进最多五个位置：

| 位置 | 回答什么 | 例子 |
|---|---|---|
| `goal` | 哪里不对，或你要什么 | 导出从昨天开始丢最后一行 |
| `done check` | 哪句话能判真假 | 6 万行 fixture 导出后行数与源数据一致 |
| `proof` | 你打开什么来看 | 前后行数、最后一行内容、命令输出 |
| `known` | 你已经知道什么 | 昨天部署后开始；失败 job id 4812 |
| `constraints` | 什么不能动 | 先复现；不改列顺序；合并前让我看 |

三个容易误读的要点：

1. **五是个上限，不是必填表单。** 上下文已经足够时，`do it`、`continue`、`keep going until done` 同样是合法的完整 prompt。
2. **`done check` 和 `proof` 是承重锚点。** 写不出 `done check`，通常意味着问题本身还没想清；写不出 `proof`，后面的验证就会退化成 Agent 口头说“我测过了”。
3. **第一轮强制复述校准。** `poteto-mode` 的首条非协商规则要求：先复述用户的目标以及满足它的最小改动，再开工。复述错了只改一句话；动手修错了要返工一堆代码。

源码：[`docs/guide/02-poteto-mode.md`](../../../docs/guide/02-poteto-mode.md) 的 "What goes in a prompt"；[`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Non-negotiables。

## 1.2 入口路由：`/poteto-mode` 还是单 skill

![入口路由决策树](../../01_getting_started/tutorial/figures/01-entry.svg)

> **读图判断：** 左边 `0/10` 红印是实证判死刑的自动发现；右边是 pstack 宁可多敲一次命令也要换回的顺序确定性。

`poteto-mode` 是唯一多步前门：读请求 → 匹配 22 份 playbook 之一 → 把步骤原样复制进 todo → 按步拉起 skill 或 subagent。单 skill 只做单一动作，不套外层编排。

| 情况 | 入口 | 理由 |
|---|---|---|
| 修一个有复现的 bug | mode → Bug fix | 复现、根因、红绿测试、同表面验证，顺序不能省 |
| 做 feature、重构、性能爬坡 | mode → 对应 playbook | 有形状设计、切片、委派、验证、提交多个阶段 |
| 把栈推到可合并 | mode → Babysit | 冲突、评审线程、CI 有固定处理顺序，且绝不越界合并 |
| 栈已有 verdict，要落地 | mode → Shipping | 底部连续验证段、patch-id 复核、逐个落地 |
| 跨领域/无现成 playbook 的长活 | mode → `figure-it-out` | 现场设计一次性可审计协议，不沉淀垃圾 skill |
| 只读查机制或历史 | `how` / `why` | 单一动作，交付带引用的事实说明 |
| 拆一个 diff / 写红绿测试 / 去噪 | `interrogate` / `tdd` / `unslop` / `no-comments` | 目标单一且边界清楚 |
| 改一行文案或单文件可逆小修 | 直接改（不进 mode） | 避免流程税大于任务本身 |

源码：[`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Playbooks；[`skills/figure-it-out/SKILL.md`](../../../skills/figure-it-out/SKILL.md)。

## 1.3 反概括步骤锁：playbook 必须原样复制进 todo

![反概括步骤锁](../../01_getting_started/tutorial/figures/02-order.svg)

> **读图判断：** 一旦让模型概括进 todo，5 道硬门禁会蒸发成“修一下并测试”——逐字复制就是给顺序上钢锁。

Agent 最隐蔽的偷工减料不是拒绝执行，而是把 5 步硬门禁**概括**成一句“排查导出 bug 并修复测试”。一概括，复现、根因追踪和同表面验证就悄悄蒸发了。

- **原样复制的价值：** 在写第一行代码之前就把整条路线摊开在 todo 里；路由错或顺序错，第一轮就能低成本打断。
- **当前源码的真实规则：** 旧版文档里常被转述的通用 `skip: <reason>` 逃生口**已不在当前源码中**；`feature` 第 4 步甚至明文写明 *“no skip-with-reason escape”*。唯一保留占位写法的是 `feature` 第 3 步的四个 throughput checkpoint：某个维度不适用时不删项，改写 `n/a: <reason>`。

源码：[`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Playbooks；[`skills/poteto-mode/playbooks/feature.md`](../../../skills/poteto-mode/playbooks/feature.md) 第 3–4 步。

## 1.4 写不出 done check 时的三把前置工具

“说不清”分三个层次，用错工具只会越聊越乱：

1. **知道要什么，但上下文很吵 → `in-your-own-words`**：只回放理解到的目标与问题，不做任何修改。
2. **知道方向，但问法太浅 → `sharpen`**：输出四件东西——顶级从业者会做而你没提的事、原始材料起点、方法与工具、独立外部检验手段，再交回更深版本的 prompt（不代你执行）。
3. **连自己到底在解决哪个问题都没命名清 → `reframe`**：从文件和原话出发，给出 8–12 个按“会改变你建什么”排序的专家术语（每个绑真实项目），并借 2–3 个邻接领域的词同时说明类比在哪里断掉，最后用新词重写你的问题。

一句分界：**复述校准理解，`sharpen` 深化问法，`reframe` 重定义问题。**

源码：[`skills/in-your-own-words/SKILL.md`](../../../skills/in-your-own-words/SKILL.md)、[`skills/sharpen/SKILL.md`](../../../skills/sharpen/SKILL.md)、[`skills/reframe/SKILL.md`](../../../skills/reframe/SKILL.md)。

## 1.5 正面继承与反面躲避

- **正面继承 ✓：** 对顺序敏感的工程任务，放弃“靠润色描述让模型自动选对流程”的幻想；收拢成 1 个显式入口 + 外化不可概括的步骤清单 + 先复述再动手的校准门。
- **反面躲避 ⚠：**
  1. **静默失效：** 忘了输入 `/poteto-mode` 时没有任何报错，整套纪律悄无声息地失效（见 [调用模型](../../../_digested/01_system-architecture/invocation-model.md)）。
  2. **固定上下文税：** router 在开工前就先吃掉一截上下文，小而可逆的单文件改动背它得不偿失。
  3. **需求前段真空：** “the best spec is code” 省掉了 spec 同步债，但完全不治“需求本身没想清”。

## 代价与边界

### 它不解决什么

- **不做需求访谈。** 你的返工如果主要是“做完了才发现不是用户要的”，pstack 不会替你追问需求；应先用外部追问式工具或 spec-first 对齐。
- **没有可追溯的合规工件。** prompt、plan、kickoff 都是执行态输入，实现完成后不维护生命周期。
- **todo 仍是自述。** 步骤抄进 todo 防止了开工前偷步，但无法替代事后的真实产物与 transcript 审计。
- **部分安装会断链。** 只装部分 skill 时，`poteto-mode` 的 playbook 可能点到未安装的 skill。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md)
- [`docs/guide/02-poteto-mode.md`](../../../docs/guide/02-poteto-mode.md)
- [`skills/poteto-mode/playbooks/feature.md`](../../../skills/poteto-mode/playbooks/feature.md)
- [`skills/sharpen/SKILL.md`](../../../skills/sharpen/SKILL.md)、[`skills/reframe/SKILL.md`](../../../skills/reframe/SKILL.md)、[`skills/in-your-own-words/SKILL.md`](../../../skills/in-your-own-words/SKILL.md)
- [`README.md`](../../../README.md#why-are-there-no-planning-skills)
- 延伸对照：[共鸣与分歧](../../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-1让一个人来选路别让模型猜)
