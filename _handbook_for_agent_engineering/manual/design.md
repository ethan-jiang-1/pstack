# 2 设计与计划：data shape、architect、prototype、arena

> **一句话：** 形状先于代码。能靠跑一次定的，做原型；跨函数边界的，画两个形状；工作太大，先切单元或写 plan。

![输入、数据形状、输出与失败出口](../figures/03-shape.svg)

## 背后的判断

大部分返工不是代码写错了，是形状错了。形状错了，后面每个分支都在替它打补丁；形状对了，下游代码会变得显而易见。

pstack 把设计放在实现之前，但不要求先写一份设计文档。它要求的是更小的东西：一个命名的数据形状、两个候选形状、一个能跑的原型，或者一份按 PR 切开的 plan。

这个选择买的是：错误在便宜的时候暴露；调用者不需要知道内部规则；并行工作有明确的边界。它不买的是：需求本身对不对，以及产品取舍。

## 2.1 先给数据一个形状

在写代码之前，先回答三个问题：

1. **输入有哪几种形状？**
2. **输出有哪几种结果？**
3. **失败有哪几个出口？**

以批量归档为例：

```text
Selection =
  | { scope: "page" }
  | { scope: "all" }
  | { scope: "ids", ids: Id[] }

ArchiveResult = {
  archived: Id[],
  skipped: { id: Id, reason: "already-archived" | "permission" }[]
}
```

失败出口：空选择、全部已归档、没权限。三个都不回答，代码里就会出现散落的 `if`：这里判断空、那里判断权限、另一个地方假设全部成功。

`principle-model-the-domain` 的要求是：把领域写进结构，而不是写进条件分支。状态机、类型模型、表或注册表、reducer、边界，都是结构；选哪个取决于领域，不要硬套。

`principle-foundational-thinking` 补一条：先定核心类型和数据结构，再决定 scaffold 与 feature 的顺序，并问清并发参与者共享什么。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Non-negotiables；[`skills/principle-model-the-domain/SKILL.md`](../../skills/principle-model-the-domain/SKILL.md)；[`skills/principle-foundational-thinking/SKILL.md`](../../skills/principle-foundational-thinking/SKILL.md)。

## 2.2 architect：两个形状，选一个

`architect` 用在跨函数边界写代码之前。它做三件事：

1. 追一遍这次改动会碰到的系统。
2. 画两个不同的形状：类型、签名、模块边界。
3. 选一个：每份状态一个 owner、每件事一条受支持的路、调用者需要知道的最少。

它不写实现。它的产出是一个你看得懂的形状，以及为什么选它。

当前 `architect` 没有 Phase A/B/C/D/E。它是一份短协议：先追系统，再画两个形状，再选；如果同一种 workaround 反复出现，重新设计，不要在实现里继续补。设计很大或有争议时，它直接让你跑 `arena`，不自己闷头画。

![两个候选形状，按三条标准选](../figures/04-design.svg)

源码：[`skills/architect/SKILL.md`](../../skills/architect/SKILL.md)。

## 2.3 prototype 与 arena

**`prototype` 回答"哪个更好"。** 当一个分叉能靠跑一次定下来，做原型，不要问人。原型是临时目录里的一次性代码，几个变体放在一个切换器后面，每个都驱动一遍，留下截图、录屏或计时。

它不只用于 UI。布局、时序、算法、交互手感，只要能观察，都能原型。

**`arena` 回答"哪个形状该当底座"。** 它给同一个 brief 开 N 个并行候选，一个不同厂商的只读 judge 按 rubric 打分；协调者读完每个候选，选一个底座，把落选者的好想法移植进来，再验证。

`arena` 的流程是 Frame、Fan out、Cross-judge、Pick、Graft、Verify、Outputs。它适合很贵、改起来很痛的形状：公开 API、数据格式、跨服务协议。

一行组件的布局不值得 arena。一个会被很多调用者依赖的接口值得。

源码：[`skills/poteto-mode/playbooks/prototype.md`](../../skills/poteto-mode/playbooks/prototype.md)；[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)。

## 2.4 切片与 plan

一个 feature 在委派之前，先写四个 checkpoint：

| checkpoint | 回答什么 |
|---|---|
| 阻塞先行 | fan-out 之前必须先跑完什么门 |
| 独立工作流 | 哪些文件、服务、层互不重叠，可以并行；共享写入要串行 |
| 共享可变状态 | 哪些状态会被多个 worker 写；默认先拆目标，只有真正的不变量才串行 |
| 最小安全分解 | 如果一个 worker 最好，说明为什么 |

不适用的一项不删，写 `n/a: <reason>`。这不是形式：它让你在开工前就看见哪些事能并行、哪些必须先做。

工作跨多个 PR 时，用 `multi-phase-plan`：

- plan 开头写清：要改什么、PR id 的落地顺序、依赖图（哪些独立、哪些等哪些、每个 PR 可能碰哪些文件）。
- 每个 PR 一节，带 checkbox：依赖什么、改哪些文件、建什么、你看到什么、怎么验证。
- 一个 PR 是一个 change，带自己的证据。
- 验证不是"测试通过"：unit、live、perf 三类都要跑。live 要驱动真实表面，写清场景和通过谓词；perf 要写清指标、探针、trunk 基线，以及哪个数字算失败。
- 改交互的 PR 等 operator review 再合。
- plan 是交付物。执行等 operator 明确说开始。

源码：[`skills/poteto-mode/playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md) 第 3 步；[`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)。

## 代价与边界

### 它不解决什么

- **需求歧义。** 形状画得再对，也可能不是用户要的东西。pstack 没有需求访谈。
- **产品取舍。** 原型能告诉你哪个更快，不能告诉你"我们更想要快还是多一个按钮"。
- **原型债。** 原型是临时代码，不要直接当产品代码用。
- **arena 的成本。** 多个候选、一个跨厂商 judge、一次移植，比单个方案贵得多。
- **plan 不是 spec。** 它不维护生命周期，也不产出合规工件；它的作用是把执行切成可以逐个证明的段。

## 源码

- [`skills/architect/SKILL.md`](../../skills/architect/SKILL.md)
- [`skills/poteto-mode/playbooks/prototype.md`](../../skills/poteto-mode/playbooks/prototype.md)
- [`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)
- [`skills/poteto-mode/playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md)
- [`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)
