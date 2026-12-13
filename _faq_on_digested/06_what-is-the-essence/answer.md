# 精髓：先深，再快；先证明，再并行；写更少，但更好

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：精髓

## 直接回答

pstack 的精髓不是"多"，是"敢信"：先把一个 agent 深到能信任，再并行；先证明，再交付；写更少，但更好。

![pstack 的六个判断](./figures/essence.svg)

## 1. 先深，再快

Poteto 在 README 里写："if you want to go fast, go deep first." 又说："pstack gives you fearless parallelism."

两句话是一件事：并行的前提，是单个 agent 已经深到你能信任。否则并行只是把更多未经验证的改动堆到你面前。

- **深不是慢。** 一次做对，比三次返工快。
- **快不是省掉验证。** 验证跟不上，吞吐只会变成更多要 review 的 slop。
- **它不意味着所有任务都要走完整流程。** 小、可逆、单文件的改动直接做；深是给跨多步、会被别人接手的工作准备的。

## 2. 验证是限制步骤

Poteto 在《Loops You Can Trust》里把验证称为软件开发的限制步骤（limiting step / long pole）。早餐工厂里，蛋要三分钟，你把吐司和咖啡做得再快，早餐也不会更早到。

这条判断解释了很多设计：

- **verification skill 是基础设施。** 它让 agent 能自己启动、驱动、截图、读回值，再根据证据继续，而不是每步都等人。
- **feature map 是把记忆固化进仓库。** 它告诉 agent 用户怎么走到每个功能，省掉每次重新摸索的 token。
- **证据是 artifact，不是解释。** 失败的测试、变绿的测试、before/after 录屏、trace、读回的值；一段"我测过了"不算。

它不意味着测试不重要。测试是其中一层；真实产物和非作者 verdict 堵的是另外两个洞。

## 3. 写更少，但更好

"i don't want to ship like a team of twenty slop artists." "the goal is not to maximize loc, in fact it's the opposite."

pstack 的默认方向是减法：laziness protocol、subtract before you add、删掉死代码和一次性兼容层。它不奖励写得多的 agent，奖励的是写得少、但每条都能被证明的 agent。

- **小 diff 是质量。** 它让 review 真的能发生，让问题在便宜的时候暴露。
- **unslop 是同一件事的文字版。** 能删的话删掉，能说具体的别说抽象。
- **它不意味着不写代码。** 是写更少、更有证据的代码。

## 4. 最好的 spec 是代码

"the best spec is code." pstack 不要求先写一份 spec。

意图被压进三个更靠近执行的位置：prompt 的五项、跨 PR 的 plan、派 subagent 的 kickoff。它们都不需要在实现之后继续维护，也不会和代码形成两份事实源。

- **它买什么。** 没有第二份要同步的意图工件；代码、测试、verdict 在同一层收口。
- **它不买什么。** 需求歧义、需求可追溯、合规工件。
- **它不意味着不思考。** 是不要把思考冻结在一份会过期的文档里。

## 5. 像管理人一样管理 agent

Poteto 借 Andy Grove 的早餐工厂讲瓶颈、吞吐、质检和管理杠杆。她把 agent 比作"聪明但有失忆症的新同事"：你要定标准、给工具、设检查点，然后让它自己去跑。

- **你的杠杆在标准、工具和检查点。** 不是替它写每一行。
- **每个阶段都能停线。** 分诊可以说不是 bug，复现可以失败，修复可以说太冒险；这些都是有价值的结果，因为坏工作没有流到下一站。
- **在最低价值阶段抓缺陷。** 一个小检查失败很便宜；一个大迁移落地后才发现回归很贵。
- **它不意味着 agent 是人。** 是借用管理里的瓶颈、杠杆、质检和授权。

## 6. 每个厨师有自己的刀

Poteto 引过一句话："every chef has their own set of knives, you should too." pstack 是她的刀，不是你的。

- **fork，不要照单全收。** `automate-me` 把你的做法变成入口；`correct` / `reflect` 把重复的纠正写回环境。
- **从零开始也可以。** 她的建议是：先不要装任何插件，只 prompt，观察失败模式；同一个失败出现两次，再把它变成 skill、lint 或结构。
- **它不意味着 pstack 没有参考价值。** 它是一套已经被反复打磨的起点；你要改的是刀柄，不是从铁矿开始。

## README 没强调、但文章和源码里反复出现的三个洞察

1. **验证 skill 是基础设施，不是一次性脚本。** `create-verification-skill` 交付前自己跑一遍；`maintain-verification-skill` 每天对 feature map。它被当成 critical infra，而不是"一个 skill"。
2. **每个重复失败都变成结构。** `correct` 的顺序是架构 → 类型 / lint → 测试 → 文档；`encode-lessons-in-structure` 说第二次写同一条指令时，把它变成会失败的东西。
3. **团队放大来自非工程师也能验证。** verification skill 让不写代码的人也能驱动应用、看证据、判断改动是否成立。这是 pstack 对产品经理最重要的地方。

## 一句话

先深到能信，再并行；先证明，再交付；写更少，但更好。pstack 的"多"是结果，不是目标。

## 继续阅读

- [外面的人怎么看 pstack，哪些洞察是它自己没说的](../07_what-do-outsiders-see/answer.md)
- [外部回声：来源、强度与误读](../../_digested/landscape/pstack-reception.md)
- [教程 00：先把"什么算对"说清楚](../../_handbook_for_agent_engineering/tutorial/00-start-here.md)
- 源码：[`README.md`](../../README.md)、[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)
- 源码：[`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)、[`skills/correct/SKILL.md`](../../skills/correct/SKILL.md)
