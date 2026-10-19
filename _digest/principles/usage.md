# 怎么用这 24 个名字

[为什么会有这个类别](./why-principles.md) 讲的是它背后的设计；这一页只讲**一次任务里怎么真的用上**。

## 四个真实用法

| 场景 | 说法 | 名字改变了什么 |
|---|---|---|
| 要加适配器之前 | `use subtract before you add. delete the obsolete adapters first.` | 从"加第四个"改成了"先删三个" |
| 只有 build 通过就想宣布完成 | `apply prove it works. run the real import flow and show me the written records.` | 从"编译过了"改成了"跑过真实流程" |
| 两个并行尝试要写同一个分支 | `separate before serializing shared state. give each attempt its own worktree.` | 从"加锁串行"改成了"先消除共享" |
| 同类错误反复出现 | `encode lessons in structure.` 把它变成 lint 或检查 | 从"再写一段提醒"改成了"写一个检查" |

共同点：每句都同时给了**名字**和**这次的具体动作**。只给名字是喊口号，只给动作是普通指令——名字让这个动作可以被下一次复用。

源码：[`docs/guide/08-principles.md`](../../docs/guide/08-principles.md)。

## 一次完整的使用

以第四行为例，走完一遍：

1. **触发。** 你发现同一个错误第三次出现，前两次都是在 prompt 里加了一句"请注意……"。
2. **点名。** 说出 `encode lessons in structure`。
3. **读 leaf。** 打开 [`principle-encode-lessons-in-structure`](../../skills/principle-encode-lessons-in-structure/SKILL.md) 读完整规则，不是只读名字。
4. **改变决定。** 把"再加一句提醒"换成"在 CI 里加一条检查"。
5. **在回复里说明。** 写清"这条 principle 把 X 改成了 Y"，而不是只写"已应用 encode lessons in structure"。

第 5 步是唯一能被外部核对的一步，所以它不能省。省掉它，前四步是否真的发生过，别人无从判断。

## 什么时候读索引，什么时候读 leaf

- **多步任务开始时**：读一遍 `poteto-mode` 的 Principles 索引，看这次任务可能触发哪几条。不读全部 leaf。
- **某条被触发时**：打开那一条的 leaf，读完整。
- **不在触发时**：不要把所有 leaf 预读一遍。24 条一起读的结果是全部变成背景噪音。

源码：[`skills/poteto-mode/SKILL.md#principles`](../../skills/poteto-mode/SKILL.md#principles)。

## 冲突怎么裁决

`laziness-protocol` 和 `redesign-from-first-principles` 会在同一个决定上对立：前者要最小改动，后者要假设从第一天就存在。两者都能引用。

裁决不是选一个"更对的"，是说清**这次为什么一边优先**：

- 这个设计已经积累了太多妥协，最小改动只会再加一层 → 选 redesign。
- 这个模块即将被整体替换，现在重做是浪费 → 选 laziness。

关键在于把这个选择**说出来**。两边都不说，等于两条都没应用，只是各自拿来当挡箭牌。

源码：[`principle-laziness-protocol`](../../skills/principle-laziness-protocol/SKILL.md)、[`principle-redesign-from-first-principles`](../../skills/principle-redesign-from-first-principles/SKILL.md)。

## 三种常见误用

| 误用 | 表现 | 后果 |
|---|---|---|
| **name-dropping** | 回复里列一串 principle 名字，不说什么被改变了 | 无法核对，等于没应用 |
| **阶段错配** | 用 Meta 的 `encode-lessons-in-structure` 指导动手前的设计 | 名字对、阶段错，显得很有依据但方向歪了 |
| **全用** | 一次决定同时宣称满足七八条 | 判断被稀释，评审无从逐条核对 |

三者有同一个根源：**把 principle 当结论，而不是当入口**。名字的作用是让双方回到同一条规则上，不是用名字赢得争论。

## 和 mode 的关系

`poteto-mode` 在多步任务开始时读 Principles 索引，并在回复里承担引用义务。单点 skill（不经 mode）没有这条要求，但同一个习惯仍然适用：**说出名字，并说出它改变了什么**。

源码：[`skills/poteto-mode/SKILL.md#non-negotiables`](../../skills/poteto-mode/SKILL.md#non-negotiables)、[`docs/guide/08-principles.md`](../../docs/guide/08-principles.md)。

## 代价

- **每一步都要显式说明，很啰嗦。** 一次任务里真正起作用的往往只有两三条，但每条都要写清改变了什么。
- **没有工具核对。** 说了什么由自述承担，评审只能靠人工判断。
- **冲突没有裁决器。** 选哪一边靠人，选错了也不会被自动拦住。

## 关键洞察

1. **名字 + 这次的具体动作，才算一次使用。** 只给名字是口号，只给动作是普通指令。
2. **第 5 步（说明改变了什么）不能省。** 它是唯一能被外部核对的一步。
3. **不在触发时不预读。** 24 条一起读，等于哪条都不突出。
4. **冲突要显式裁决。** 两边都不说，等于两条都没应用。
5. **principle 是入口，不是结论。** 名字让你回到规则，不让你赢得争论。
