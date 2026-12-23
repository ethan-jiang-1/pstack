# `create-formal-verification-skill`

> 源码：[`skills/create-formal-verification-skill/SKILL.md`](../../../skills/create-formal-verification-skill/SKILL.md)
> 调用：**U**（user-invoked，只有人能触发）
> 索引：[技能索引](../README.md) · [验证 skill 的后续维护](./maintain-formal-verification-skill.md)

## 一句话

在测试到不了、出错代价最大的代码上挑一条属性，用成本最低且合适的验证工具检查它，并留下一个项目本地 skill：下一个 agent 能据此判断改动是否触及被验证代码、用一条命令跑检查、区分真 bug 与建模错误，用户不必学验证语言也能信任结论。

## 它解决什么

测试检查的是"有人想到要写的 case"；形式验证检查一个声明范围内的一切：模型里步骤的每一种顺序、有界内的每一个输入，或者全部输入（[源码开头](../../../skills/create-formal-verification-skill/SKILL.md#create-a-formal-verification-skill)）。两者的差别不在工具强弱，而在覆盖范围由谁决定。

它针对的代码有一个具体形状：代码对用户做出承诺，承诺被打破会伤人，而测试很少走到打破它的那一步。源码把选目标的判据写成"仓库里最强的这类目标，而不是最容易验证的那个"，并要求只问从代码里观察不到的事。用户点了某个区域或某个 bug，就从那里开始。

产物不是一次性的报告，而是一个写给"冷读"的下一个 agent 的 skill：它在改代码改到一半时打开这个文件，之前没见过这一轮工作。因此覆盖范围、运行命令、同步 commit 都必须写进 skill 本身。

## 核心机制

### 1. 从代码选目标

[Choose the target from the code](../../../skills/create-formal-verification-skill/SKILL.md#choose-the-target-from-the-code)：答案来自 codebase，问用户只问观察不到的部分；用户点名区域或 bug 时从其开始。判据是"承诺 + 伤害 + 测试盲区"，不是"这个属性好证"。

### 2. 让问题选工具

[Let the question choose the tool](../../../skills/create-formal-verification-skill/SKILL.md#let-the-question-choose-the-tool) 给出四条映射：

- 事件能否以坏顺序发生 → 对设计的小模型跑 model checker（模型检查器），TLA+ 是任何语言下的默认。
- 代码本身对每个输入的行为（内存安全、溢出、数据结构不变式）→ 跑在代码上的 verifier（验证器）。
- 该语言没有 verifier → 明确说出来，并用生成输入测真实代码，而不是给函数手写一个模型。
- 有界不够、属性必须在任意规模成立 → 可能需要 proof（证明）。

工具还要满足"仓库的开发者能安装并运行"，且必须向用户说明为什么选它。

### 3. 好验证的七条标准

[What makes it good](../../../skills/create-formal-verification-skill/SKILL.md#what-makes-it-good) 把质量拆成可检查的条目：

- **True to the code**：模型或证明的每一部分都指向 reviewer 能打开的真实代码；验证当作一个不可分步骤的，在代码里也是一个不可分步骤；名字取自本仓库。
- **Able to fail**：没见它失败过的检查证明不了任何事。要在一个坏掉的代码变体上（删掉检查、重排步骤）看到每条属性失败。
- **Findings stay findings**：当前代码违反属性时，用代码的语言报告 counterexample（反例），不削弱属性或模型，也不改产品代码，除非用户要求。
- **Honest about scope**：说清验证了什么、在哪些 bounds（边界）与假设下、遗漏了什么。通过覆盖的是模型或有界范围，不是整个系统。
- **Readable without the tool**：属性与伤害各用一句平实的话；counterexample 用代码里的词讲成一段短步骤序列。
- **Cheap to rerun**：一条命令、可复现的工具版本、运行时间短到下一个 agent 愿意在每次相关改动上跑。
- **Kept in step with the code**：记录每项检查覆盖的文件与函数，以及最后一次确认验证仍描述这些代码的 commit。

### 4. 生成 verify skill

[Generate the verify skill](../../../skills/create-formal-verification-skill/SKILL.md#generate-the-verify-skill) 要求 frontmatter 写出区域和使用时机——没有 frontmatter，skill 不会被注册。仅凭这个 skill，下一个 agent 要能判断改动是否触及被验证代码、运行检查、分辨真 bug 与建模错误、在改动是有意的时候更新验证。覆盖记录与同步 commit 写进 skill；只有确认验证描述了新 commit 的代码之后，才前移同步 commit。命令、路径、名词用本仓库真实的，不留占位符。

### 5. TLA+ 结果交给 `/statechart`

如果检查是 TLA+ 模型，源码要求下一个 agent 用 pstack 的 [`/statechart`](../../../skills/statechart/SKILL.md) 读每一次结果：它把每个不变式违例显示成平实语言的最短路径，通过时画出系统在状态间的移动图。引用方式只能是名字——`/statechart` 的命令、选项和文件路径会随 release 和机器变化，所以不许复制进生成的 skill 或脚本。

### 6. 交付前自证

[Prove it before you hand off](../../../skills/create-formal-verification-skill/SKILL.md#prove-it-before-you-hand-off)：照生成的 skill 走一遍，在真实代码上做一个破坏属性的 scratch change（临时改动），检查必须抓住它；然后撤掉改动，确认检查回到原状——通过，或只在将要报告的 finding 上失败。没跑过的 verify skill 是草稿。漏抓或某步跑不起来时，改 skill 或验证，不改那个 scratch change。

### 7. 交接内容

[Hand off](../../../skills/create-formal-verification-skill/SKILL.md#hand-off) 固定了必须告知的六件事：验证了什么、用了哪个工具及理由、bounds、检查用平实语言发现了什么、怎么跑、不覆盖什么。只有发现一个接近的第二目标时才建议它；并指向 [`/maintain-formal-verification-skill`](../../../skills/maintain-formal-verification-skill/SKILL.md)。

## 设计意图

- **用覆盖范围定义触发条件。** "有人想到的 case"与"声明范围内的一切"划出了一条不依赖工具品牌的界线，因此换语言、换验证器都不影响何时该用它。
- **先选最强的目标，再选最便宜的工具。** 顺序反过来会得到一堆容易证的属性；源码把"最强"放在工具选择之前，并单独警告不要选最容易验证的。
- **工具选择必须可解释。** 要求告诉用户为什么选它，等于把工具偏好从执行者私下的习惯变成一次可评审的决定。
- **"Able to fail"是置信度的来源。** 源码把"从未失败过的检查"直接等同于无证明力，因此把红过一次设为交付门槛，而不是可选的严谨。
- **findings 与 green 分离。** 不改产品代码、不削弱属性，保证验证的角色是报告事实；否则"通过"可以靠改题获得。
- **交付物是可重复执行的 skill，不是一次性结论。** 覆盖记录与同步 commit 让下一个 agent 知道检查描述的是哪一版代码。
- **`/statechart` 只按名字引用。** 命令与路径跨版本会变，生成物若抄写这些细节，会在升级后悄悄失效。

## 依赖关系

- **调用**：TLA+ 路径的读图与读结果交给 [`/statechart`](../../../skills/statechart/SKILL.md)；交接时指向 [`/maintain-formal-verification-skill`](../../../skills/maintain-formal-verification-skill/SKILL.md)。
- **被调用**：[`setup-pstack`](../../../skills/setup-pstack/SKILL.md) 在项目没有形式验证 skill 时一次性提议生成本 skill；[`poteto-help`](../../../skills/poteto-help/SKILL.md) 在问题涉及 race、invariant 等测试少覆盖的情形时提及本 skill，技能表与 recipes 也把它列为入口。
- **文档**：[`docs/guide/06-verify-and-ship.md`](../../../docs/guide/06-verify-and-ship.md#prove-a-property-with-a-formal-verification-skill) 给出完整用法示例；[`docs/guide/09-make-it-yours.md`](../../../docs/guide/09-make-it-yours.md) 把它与 [`/create-verification-skill`](./create-verification-skill.md) 并列成两种生成器：后者驱动 app 证明行为，本 skill 用模型检查器、证明或 verifier 检查属性。
- **共享概念**：同步 commit（与 maintain 的"last confirmed"是同一字段）；TLA+ 模型与 `/statechart` 的输入格式。

## 使用边界

- **只验证一条属性。** 第二个目标只在"接近"时建议；范围扩散会让 verify skill 的覆盖记录与运行命令同时变复杂。
- **通过不等于系统正确。** 源码明确把通过限定为"模型或有界范围"，假设与遗漏必须写进交接。
- **"最强目标"没有可检查的判据。** 源码给了排序方向，没给评分方法；它仍是一次需要用理由支撑的判断。
- **不修产品代码。** 当前代码违反属性时，交付的是 counterexample 与报告；修复是另一个 turn、另一个 skill 的事。
- **生成物的自证只覆盖一次破坏。** scratch change 证明的是"这一类破坏能被抓住"，不证明覆盖记录完整、也不证明模型描述了所有相关代码。
- **TLA+ 结果依赖 `/statechart` 的运行环境。** 它的首次 TLA+ 运行需要网络来安装 TLC 与 Java；离线环境里只能读已有的 `tlc.out` 或让生成物自带可离线复现的运行方式。
- **语言支持是外部约束。** 没有代码级 verifier 的语言会退化成"用生成输入测真实代码"，这一步不是形式验证，交接里必须照实说。

## 值得注意

- **同步 commit 是自报字段。** 没有任何机制验证它确实对应当前代码；可靠性靠 maintain 的 diff 步骤补，而不是靠这个字段本身。
- **覆盖记录是文字清单。** 重命名、拆分或移动代码不会自动让它失效，需要维护时逐项阅读；源码把这件事交给 `maintain`。
- **"用仓库开发者能安装并运行的工具"会排除更强的选项。** 这是一条可执行性约束，但代价是可能选不到理论上更合适的验证器；源码没有给例外条件。
- **不复制 `/statechart` 的命令是稳定性取舍。** 生成的 skill 只保留名字，读者必须自己查当前用法；升级时不会坏，但离线阅读时信息不完整。

## 关键洞察

1. **验证的触发条件是"测试到不了"，不是"问题看起来高级"。** 覆盖范围定义了适用场景。
2. **没失败过的检查没有证明力。** 交付门槛应该是见过红，而不是见过绿。
3. **finding 不能靠削弱属性来消除。** 属性和模型是计量工具，不是待优化的指标。
4. **交付物是 skill 加同步 commit。** 一次结论会过期，可重复执行的检查才有后续价值。
5. **工具由问题选，理由要对用户可见。** 这条把验证从个人偏好变成可评审的决定。
6. **跨版本会变的细节不进生成物。** 只引用 skill 名字，是让生成物在升级后仍然成立的最小依赖。
