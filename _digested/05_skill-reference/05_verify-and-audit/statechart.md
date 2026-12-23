# `statechart`

> 源码：[`skills/statechart/SKILL.md`](../../../skills/statechart/SKILL.md)
> 调用：**U**（user-invoked，只有人能触发）
> 索引：[技能索引](../README.md) · [生成形式验证 skill](./create-formal-verification-skill.md)

## 一句话

把 TLA+ 模型的检查结果或 Lean 4 证明编译成 operator 能读的 Mermaid 图：TLA+ 给出每条规则被破坏时的最短路径与状态图，Lean 4 给出 lemma 依赖图与证明树，并用 exit code 与 trust 分类标出未证明的缺口。

## 它解决什么

TLC 的 counterexample 是一串模型语言的步骤，Lean 的 proof state 是一串 tactic。写模型的人读得懂，拥有行为的 PM 或设计师读不懂。`statechart` 只做翻译与呈现：它读 TLA+ 模型或 Lean 4 文件，输出 Mermaid、`report.md` 与原始工具输出；它不修改模型，也不证明真实代码。

翻译有两条路径。TLA+ 路径把状态映射成 operator 看得懂的标签，把规则破坏标在图上，并给出最短 bug path（[TLA+ workflow](../../../skills/statechart/SKILL.md#tla-workflow)）。Lean 4 路径把 lemma 依赖与证明树画出来，标出 `sorry`、失败步骤、open goal、native code 与自定义 axiom（[Lean 4 workflow](../../../skills/statechart/SKILL.md#lean-4-workflow)）。两条路径共用同一个原则：图和被检查的事实同源，view 只改说法，不改结论。

## 核心机制

### 1. 入口与运行环境

[Run](../../../skills/statechart/SKILL.md#run)：`scripts/statechart` 是包装器，用 Node 22.18–22.x、Node 23.6 以上、Bun 1.1.5 以上或 Deno 2.0 以上运行 `statechart.ts`；原生 Windows 用 node 直接跑。第一个位置参数决定 TLA+ 还是 Lean 4 模式，`--out` 必须是新目录或空目录。TLA+ 建议在 repo 外的 scratch 目录工作；首次运行用 mise 安装 TLC 与 Java，需要网络。

### 2. TLA+ 先写对模型

[Write the spec](../../../skills/statechart/SKILL.md#write-the-spec)：operator 同意的每条规则写成 `INVARIANT`；`Next` 写成 action 的析取，否则 TLC 把每一步都叫 `Next`；没有出边的状态会破坏 `NoDeadlock`，即使它是合法终态，所以要加一个 no-op 的终态 action 并在 `step()` 里给它标签。

### 3. view 决定图的形状与措辞

[Pick the TLA+ chart](../../../skills/statechart/SKILL.md#pick-the-tla-chart)：`state(vars)` 的返回类型选择图形状——字符串画平面图，数组画父状态，对象按 key 画并行区域。`step(action, from, to)` 标注箭头；条件用方括号写在 operator 的话里，regions 图会自动补其它区域的条件。`group`、`colors`、`title` 可选。命令对每个模型状态最多调用一次 `state()` 与 `group()`，对每条步骤最多调用一次 `step()`，答案同时用于图和 `report.md`。

### 4. 图有预算，超限要显式降级

[TLA+ chart 的预算](../../../skills/statechart/SKILL.md#pick-the-tla-chart)：目标是不超过 20 条箭头。先粗化标签、合并行为相同的值、丢掉 operator 不需要的细节；但每个 bug-path 状态和 mark 必须保留，`breaks` 不能改成 `mayBreak`，破坏不同规则的 state 不能合并。仍然太忙时可以让 `step()` 返回 `null` 隐藏步骤，但要满足四条：每个图状态从起点可达、每个还能动的状态至少一条出边、一个箭头后的步骤全隐或全显、隐藏的步骤写进交接。

### 5. 读 TLA+ 报告

[Read the TLA+ report](../../../skills/statechart/SKILL.md#read-the-tla-report)：`breaks` 表示该标签背后所有模型状态都破坏规则，`mayBreak` 表示只有部分；regions 图有额外的组合规则。TLC 会探索破坏状态之后的状态，无界模型可能永远跑。`VIEW` 或 `SYMMETRY` 会把等价状态折叠成代表，箭头可能指向代表，`report.md` 会注明。`CONSTRAINT` / `ACTION_CONSTRAINT` 之后 TLC 仍检查规则，但不探索、也不查死锁。一条规则破坏后命令会丢掉它重跑，第一次破坏之后的每次重跑上限 100,000 个不同状态；超限或出错时 `report.md` 把相关规则列进 "Rules not checked" 并留空 mark。`tlc.out` 是原配置的输出，`tlc-RULE.out` 是找到该 bug 的那次运行的输出。

### 6. Lean 4 一次 elaboration 出四个文件

[Lean 4 workflow](../../../skills/statechart/SKILL.md#lean-4-workflow)：`lemmas.mmd` 画依赖图，上限 60 个节点，每个 lemma 以文档字符串摘要开头，实线只穿过编译器辅助项，点线 `via def` 穿过用户定义、opaque 或 inductive，粗线追踪最短未证明路径。`proof.mmd` 画证明树，上限 40 个 block，去掉类型与 binder 前缀、剥掉重复的父前缀，把 `mp`、`mpr`、`inl`、`inr`、`zero`、`succ` 等标准 case tag 翻成平实英语；不加 `--tactics` 时只显示 claim、新局部假设、引用的 lemma 和结果状态（`Proven`、`Unproven gap (sorry)`、`Failing step`、`Open goal`、`Depends on unproven gap`）。`report.md` 给审计 verdict、最短未证明路径、完整 axiom 列表、未截断的假设与 goal、每个 block 的 tactic script、lemma 语句和 Lean 诊断。`facts.json` 是 `format: 1` 的提取结果，来自 [`scripts/lean/Extract.lean`](../../../skills/statechart/scripts/lean/Extract.lean)。

### 7. Lean view 有三条 soundness 规则

[Write a Lean 4 view](../../../skills/statechart/SKILL.md#write-a-lean-4-view)：view 可以导出 `title`、`lemma(info)`、`group(info)`、`branch(info)`、`caseLabel(tag, info)`，用平实英语改标题、子图名与节点标签。编译器强制三条：view 不能隐藏目标定理、带 `sorry` 或失败步骤的节点、自定义 axiom、native computation 节点，以及依赖未证明缺口或 axiom 的 lemma，违反则 exit 2；view 不能改变 trust 分类、不能把未证明分支变绿，状态类别、红/琥珀色、粗边与 trust badge 永远来自 Lean facts；隐藏一个干净的支持 lemma 时，编译器会跨它桥接传递依赖边、保留全部 axiom 以让 `checkAxioms` 仍与 `Lean.collectAxioms` 一致，并把隐藏数量记进图例与 `report.md`。

### 8. exit code 与工具链

[Exit codes and trust boundary](../../../skills/statechart/SKILL.md#exit-codes-and-trust-boundary)：`0` 是只用了 `propext`、`Classical.choice`、`Quot.sound` 的封闭证明；`1` 是审计发现，包括 `sorry`、目标定理里的失败步骤、open goal、`native_decide` 或 `Lean.ofReduceBool` 这类未检查的 native code、自定义 axiom；`2` 是参数、view 导出或 soundness、Lean pin、`module` 头文件、定理缺失或歧义、`checkAxioms` / `checkTree` 不变量失败；`130` / `143` 表示 SIGINT / SIGTERM，杀掉 worker 进程组且不写任何文件。Lean 固定为 `v4.34.1`，查找顺序是 `LEAN_SYSROOT`、包根目录的 `lean` 与 `lake`、mise 的 `http:lean` 安装；解析到的每个二进制都必须报 `v4.34.1`，其它版本 exit 2。Lake 包会就地跑 `lake setup-file` 并写 gitignored 的 `.lake/`，所以先把包拷到临时目录。

### 9. 展示、渲染与交接

[Show the chart](../../../skills/statechart/SKILL.md#show-the-chart) 默认以 Mermaid 代码块展示；operator 要图片或图太大时，按 [`references/render.md`](../../../skills/statechart/references/render.md) 用 Pele 1.9.0 把每个 `.mmd` 渲染成同名 SVG，并传入更大的 `limit`、`outputLimit` 与 `maxEdges`。Pele 忽略 Mermaid 的 theme，颜色用 `--pele-*` CSS 变量设置；`classDef` 的内联样式优先于普通 CSS，所以 mark 规则用 `!important` 并排在 group 颜色之后。[Hand off](../../../skills/statechart/SKILL.md#hand-off) 要求给出每张图、Mermaid 文本和重新生成的命令（新的 `--out`）；TLA+ 每个 bug 一行，写规则、operator 的话和编号路径；Lean 4 先给 lemma 图，proof 图作为可选 drill-down。模型描述代码时，每个 bug path 要当 test 或 live repro 在真实代码上逐步 replay；复现不出来就先把模型当成错的，直到证明不是。

## 设计意图

- **图与检查同源。** view 只改标签与形状，规则是否破坏仍由 TLC 与 Lean facts 决定，所以图不会和被检查的模型漂移（[`docs/guide/06-verify-and-ship.md`](../../../docs/guide/06-verify-and-ship.md#show-the-behavior-as-a-statechart) 也这样描述它）。
- **读者不是建模者。** 状态与箭头标签用 operator 看到或关心的事，不用变量名与 TLA+ action 名；这是整个 skill 的翻译层。
- **soundness 优先于美观。** 三条 view 规则把"图好看"限制在不能隐藏坏消息、不能改 trust 分类的范围内。
- **预算是交互时间。** 20 条箭头、500 个状态、60 个节点、40 个 block、100,000 状态的 rerun 上限，让命令能在一次对话里结束；超限时明确降级并写进 `report.md`，不是悄悄画错。
- **一次计算复用。** view 的答案对每个状态、每条步骤各算一次，同时喂给图和报告，避免两处说法不一致。
- **exit code 给自动化用。** 干净证明、审计发现、无效输入分开，agent 或 CI 不必解析自然语言。
- **不隐藏 TLC 的边界。** past-bound 的规则仍检查、rerun 超限的规则标成 not checked，避免把部分检查当成完整证明。
- **固定工具版本。** TLC 1.7.4、Temurin Java 25、Lean `v4.34.1`、Pele 1.9.0 让同一模型在不同机器上得到可比的结果。

## 依赖关系

- **被调用**：[`create-formal-verification-skill`](./create-formal-verification-skill.md) 要求 TLA+ 模型的结果用本 skill 阅读，并且只按名字引用、不复制命令与路径；[`poteto-help`](../../../skills/poteto-help/SKILL.md) 的技能表把它列为查看 TLA+ 模型或 Lean 4 证明的入口。
- **调用外部工具**：TLC（`tla2tools` 1.7.4）、Temurin Java 25、Lean 4 `v4.34.1`；可选 Pele 1.9.0。首次 TLA+ 运行需要网络安装 TLC 与 Java。
- **不调用其它 pstack skill。** 它读模型、view 模块和 Lean 文件，没有上游 skill；`create-formal-verification-skill` 是它的调用者，不是它的依赖。
- **文档**：[`docs/guide/06-verify-and-ship.md`](../../../docs/guide/06-verify-and-ship.md#show-the-behavior-as-a-statechart) 把它放在形式验证之后，作为把结果讲给非建模者的步骤。

## 使用边界

- **只支持 TLA+ 与 Lean 4。** Lean 固定 `v4.34.1`，其它 pin 或版本直接 exit 2；`module` 头文件也不支持。
- **图有可见性上限。** TLA+ 超过 500 个状态时只画 bug paths，没有规则破坏时可能完全不写 `chart.mmd`；Lean 的 60 节点与 40 block 上限会折叠或隐藏内容。
- **"Rules not checked" 不是 holds。** rerun 撞上 100,000 状态上限或出错时，相关规则既可能成立也可能破坏；要移除破坏的规则或缩小模型才能检查它们。
- **view 不能隐藏坏消息。** `sorry`、失败步骤、自定义 axiom、native code 与依赖未证明缺口的 lemma 都不能被 view 隐藏；想让图变干净只能改模型或证明。
- **TLA+ 首次运行要联网。** 安装 TLC 与 Java 依赖网络；离线环境只能复用已有输出。
- **Lean 会写 Lake 的工作目录。** `lake setup-file` 写 `.lake/`，可能创建 `lake-manifest.json`；源码要求先把包拷到临时目录。
- **不替代构建或 axiom 验证门。** tactic 提取会 elaborate 包代码，Lean 图解释证明，不替代独立的 build 或 axiom 校验。
- **TLA+ 模型描述代码时必须 replay。** 不在真实代码上复现的 bug path 不能作为 bug 交付；源码要求先把模型当成错的。

## 值得注意

- **20 条箭头是目标，不是脚本强制。** 源码写 "Aim for 20 arrows or fewer"，脚本没有对应的上限检查；是否达标由执行者判断并写进交接。
- **500 状态阈值会检查两次。** 判定运行与绘图运行各自读 distinct 数；绘图那次超过 500 就不写 `chart.mmd`。同一个模型可能因为这一步的差异而有时有图、有时没有。
- **`state()` 必须对每个状态返回同一组 region key。** 脚本在 [`passes/label.ts`](../../../skills/statechart/scripts/passes/label.ts) 里直接报错；平面图与 regions 图不能在同一次运行里混用。
- **rerun 会改变 TLC 的变量顺序。** 源码明确说，`PROPERTY` 的重跑可能给出与第一次不同的 counterexample；同一个模型因此可能在不同轮次显示不同路径。
- **`report.md` 才是完整结论。** 图只承担入口；未检查的规则、未证明路径、隐藏的步骤、`VIEW` / `SYMMETRY` 造成的代表状态，都只在报告里说清。

## 关键洞察

1. **图和被检查的事实同源。** view 改说法，TLC 与 Lean facts 改结论；两者不能互相替代。
2. **坏消息不可隐藏。** soundness 规则让 `sorry`、native code 和自定义 axiom 永远出现在图上。
3. **预算决定可见性。** 超限时只画 bug paths，且 "not checked" 不能读成通过。
4. **翻译层的价值在词。** 状态与箭头用 operator 的话，才有非建模者能读的图。
5. **`report.md` 与 exit code 是头等输出。** 图是入口，审计结论在报告里。
6. **模型描述代码时要 replay。** 图上的 bug path 不经过真实代码验证，就只是模型的断言。
