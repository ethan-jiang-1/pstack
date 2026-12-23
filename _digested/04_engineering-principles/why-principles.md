# 为什么会有 principle 这个类别

`pstack` 把 24 条工程判断做成 24 个 `principle-*` skill。它们不能被执行，只能被**点名**。

为什么值得单独长出一个类别？因为它们要解决的问题不是"agent 不知道该怎么写代码"，而是"**人和 agent 对同一个决定有分歧时，没有共同语言可以吵**"。

![名字是判断的压缩层](./figures/name-compression.svg)

> **读图判断：** 没名字时每次从零吵 300 字；有名字后压缩成一句指令，再靠底部两条防伪义务锁死不退化成口号。

## 为什么需要词汇

一次评审里，两边的分歧很少是事实之争。更多是这样：一方觉得这里该重做，另一方觉得这里该少改。**双方都没错，只是不同的关切在抢同一个决定。**

没有名字的时候，这类分歧只能每一次从头吵：把背景讲一遍、把价值排序讲一遍、把这次为什么偏向一边讲一遍。吵完不留痕迹，下次遇到同样结构的分歧，再吵一遍。

principle 做的就是给这些重复出现的关切**起名**。一旦有名字，一次分歧可以压缩成一句话：

```text
use laziness protocol here. this refactor doesn't need the abstraction.
```

这句话之所以有效，不是因为它更长或更权威，而是因为名字背后是一条已经读过的完整规则。**一个短语能指向一整套判断，是因为那个名字已经被赋过值。**

这是词汇的价值，不是命令的价值。词汇让争论变便宜。

源码：[`docs/guide/08-principles.md`](../../docs/guide/08-principles.md)、[`skills/poteto-mode/SKILL.md#principles`](../../skills/poteto-mode/SKILL.md#principles)。

## 21/24 只关心一次改动

把 24 条按分组数一遍，会看到一个不太显然的事实：

| 分组 | 条数 | 关心的问题 |
|---|---|---|
| Core | 10 | 该建多少、何时重想 |
| Architecture | 6 | 状态、验证、兼容放在哪 |
| Verification | 5 | 什么算证明 |
| Delegation | 2 | 并行时不互相污染、不空等人类 |
| Meta | 1 | 让环境自己变好 |

**24 条里有 21 条关于"一个 agent 做一次改动"。** 只有 2 条关于委派与自主，1 条关于元层面。

这个分布是刻意的分工。并行、自治、多 agent 编排这些事，pstack 放在 playbook 和 skill 里（`figure-it-out`、`swarm`、`autopilot-*`）；principle 管的是**单次判断的质量**。

所以别指望 principles 教你怎样组织一场多天的 program——那不是它的职责。它的职责是：当你要决定"这里要不要加一层"时，有一个名字能把这个决定拉回到一条共同的规则上。

源码：[`skills/poteto-mode/SKILL.md#principles`](../../skills/poteto-mode/SKILL.md#principles)（五个分组的原始顺序）。

## 五个分组是一条时间线

![24 条 principle 的生命周期](./figures/principle-lifecycle.svg)

> **读图判断：** 直接看色块宽度——21/24 都在盯“一次改动”，委派与元进化只占最右 3 格；先定位阶段，候选立刻砍半。

分组顺序不是主题分类，是**一次改动的生命周期**：

```text
Core            决定建多少、要不要重想       ← 动手前
Architecture    状态与边界放在哪里            ← 动手时
Verification    什么算证明                    ← 收口时
Delegation      并行不互相污染、不空等人类    ← 分头做时
Meta            让下一次起步更好              ← 做完之后
```

按这个顺序读，24 条会变成一条时间线，而不是一张需要背的表。找某条 principle 时，先问"我现在处在哪一段"，范围立刻缩小到 5–10 条。

这也解释了一个常见的误用：拿 `encode-lessons-in-structure`（Meta，做完之后）去指导动手前的设计，或者拿 `laziness-protocol`（动手前）去否决一次本该做的重构。**名字对，阶段错**，比不知道更糟。

源码：[`skills/poteto-mode/SKILL.md#principles`](../../skills/poteto-mode/SKILL.md#principles)。

## 名字比规则少做一件事

一条规则说"做 X"，一个名字说"这里考虑 X"。

差别在**判断权归谁**：

- 规则把判断拿走了。执行者照做即可，也可能照做之后错得离谱——因为规则不知道当下这个上下文。
- 名字把判断留给执行者，只负责把该被考虑的关切摆到台面上。

这就是为什么它们是 principle 而不是 rule，也是为什么源码说"你不调用 principle，你用名字转向"。**一个名字不替你决定，它拦住你，让你决定。**

代价是它依赖执行者的判断力。没有判断力的执行者拿到名字，只会把它当口号喊——所以下一条。

## 引用义务是防腐装置

`poteto-mode` 的规则有两句话：

> In your reply, name each principle that shaped a decision and the specific choice it changed. Cite only principles whose leaf SKILL.md you read this session.

两句各自封死一种退化：

- **"点名 + 说明改变了哪个决定"** 封死 name-dropping。只报名字不说改变，等于没有应用——因为无法验证。这条要求把口号变成一条可检查的断言：你说 `subtract before you add` 改变了决定，那就得指出删掉了什么。
- **"只引用本次 session 读过的 leaf"** 封死凭记忆引用。名字之所以精确，是因为背后那条规则当下被读过；凭记忆引用会把一条规则压成一个印象，而印象会漂移。

合起来，这是在**为品味建审计轨迹**。品味本身没法写进规则，但它可以被要求"说清楚你改变了什么"，然后被逐条核对。

`docs/guide/08-principles.md` 里有一句很锋利的话：一次没有决定支撑的 principle 引用，正是"喊口号而不是应用"的破绽。**这句话是在教评审怎么识破自己人。**

源码：[`docs/guide/08-principles.md`](../../docs/guide/08-principles.md)、[`skills/poteto-mode/SKILL.md#non-negotiables`](../../skills/poteto-mode/SKILL.md#non-negotiables)。

## `disable-model-invocation`：判断是被调用的，不是常驻的

24 个 `principle-*` 全部写了 `disable-model-invocation: true`（全仓库 59/60 都是，唯一例外是 `setup-pstack`）。模型不能自己发现并调用它们。

这不是实现细节，是一个关于**品味该怎样部署**的声明：

- 如果 principles 是常驻策略，它们会退化成背景噪音——24 条同时"总是适用"，等于哪条都不适用。
- 作为可按需调用的名字，它们保持精确——只有被叫到的那条才生效。

判断不该是环境常量，应该是被调用的动作。这条配置就是那句话的落盘形式。

源码：[`skills/principle-*/SKILL.md`](../../skills/) 的 frontmatter、[调用模型](../01_system-architecture/invocation-model.md)。

## 冲突是设计出来的

`laziness-protocol` 倾向"最小改动、偏向删除"；`redesign-from-first-principles` 倾向"假设它从第一天就存在，重新设计"。两者经常对立，而且都可能在同一个决定上被合法引用。

这看起来像缺陷，其实是这套设计里最像"思考"的部分。一个内部无张力的规则集，用起来不需要思考：查表、命中、执行。有张力才逼出判断——你必须说清这次为什么选了一条，另一条在这个上下文里为什么不适用。

**冲突不是要被消解的 bug，是制造判断的装置。**

源码：[`principle-laziness-protocol`](../../skills/principle-laziness-protocol/SKILL.md)、[`principle-redesign-from-first-principles`](../../skills/principle-redesign-from-first-principles/SKILL.md)。

## 一个反直觉的推论

如果名字的价值在于"把判断拉回一条共同规则"，那么**引用越多不等于越严谨**。一次回复里点名十条，等于宣告判断分散在十个方向上，评审无法逐条核对。

源码给的做法是"读索引，只应用这次任务触发的那几条"，而不是全量套用：`poteto-mode` 在多步任务开始时读一次 Principles 索引，然后只读真正被触发的那条的 leaf。

`docs/guide/08-principles.md` 的原话是 "reads their index at the start of every multi-step task, applies the ones the task triggers"。**注意这里没有"越多越好"的意思**——触发才是条件，没触发就没有可引用的对象。

源码：[`docs/guide/08-principles.md`](../../docs/guide/08-principles.md)、[`skills/poteto-mode/SKILL.md#principles`](../../skills/poteto-mode/SKILL.md#principles)。

## 代价

- **24 个名字要记、要选、要正确引用。** 不熟的人读起来像术语表。
- **名字会被当口号。** 没有"改变了哪个决定"的约束，点名就退化成造势。
- **不是强制。** 没有工具验证 principle 是否被遵守，只有回复里的自述和评审时的人工判断。
- **规则之间会冲突，且没有裁决器。** 谁赢靠人判断，判断错了也没人拦。
- **阶段错配比不知道更危险。** 拿对的名字用在错的阶段，会显得很有依据。

## 关键洞察

1. **词汇让争论变便宜。** 没有名字，同一个结构性分歧每次都要从零吵一遍。
2. **24 条里 21 条只管一次改动。** 并行与编排在 playbook 和 skill 里，不在 principles 里。
3. **名字不替你决定，它拦住你让你决定。** 规则拿走判断权，名字保留判断权——这是 principle 和 rule 的分界。
4. **引用义务是为品味建的审计轨迹。** "点名 + 说明改变了什么 + 只引用本次读过的"三件事，把口号变成可核对的断言。
5. **冲突是设计出来的。** 内部无张力的规则集不需要思考；有张力才有判断。
