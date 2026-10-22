# 06 · 把重复错误变成会失败的检查

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：授权门 ←](./strength-05-safe-autonomy.md) · [下一个：决策轨迹 →](./strength-07-auditable-trail.md)

## 一句话

同一个错出现两次，pstack 不再写一条"请小心"的规则；它在**能生效的最高层**修，并证明新检查会在真实的历史错误上失败。

![修复重复错误的层级阶梯](./figures/correct-ladder.svg)

## 局面

第三次看到同一句 review comment："不要加一个吞掉缺失配置的 fallback。"你修了这一次，下一次 agent 又抄了最近的例子。

问题不在 agent 不知道这条规则；问题在环境里有一条更容易走的路，而没有任何东西会因为它走错而失败。

## pstack 怎么做

`correct` 先把错误归类，一类错误发生两次才算一类；然后按层级修：

1. **架构。** 每份状态一个 owner，每个任务一条受支持路径；删掉会被抄走的旧写法、dead code、兼容分支。
2. **类型 / lint。** 让坏状态写不出来；lint 的错误信息直接说该用哪个文件、类型、函数。
3. **测试。** 行为坏了就红；修掉或删掉"行为坏了还通过"的测试。
4. **文档 / agent 规则。** 放最后，因为跳过它不会有东西失败；只写判断类教训。

每条新检查必须在一个真实的历史错误上跑失败，本地和 CI 跑同一条命令。例外写在出错行上，带原因、到期时间和人的批准。最后维护一张"规则 ↔ 强制它的东西"的表；没有强制物的规则是重复，按最高层再修一次。

`reflect` 是另一层：三个 reviewer 并行读 transcript（judgment / tooling / divergent），synthesizer 归一成 Accepted / Rejected / Backlog；Accepted 等明确批准才改 skill，因为它影响组织里每个未来的 agent；能由 lint / 脚本 / 元数据执行的，先移到 Backlog。

## 一个具体走法

- 删掉吞配置的 fallback，让缺失配置直接失败。
- 把 config 类型改成必填，让坏状态在编译期写不出来。
- 加一条 lint 或测试，跑在引入 fallback 的那个历史 commit 上：必须失败。
- 在当前代码上跑：必须通过。
- 在规则表里加一行：规则 + 强制它的检查；如果已经有规则但没有强制物，按最高层重做。
- 用 `reflect` 问：为什么环境允许这个 fallback 存在这么久？Accepted 的改动等批准。

## 没有它会怎样

你写了一条规则，但没有任何东西强制它；下一个 agent 看不到、或看到了也能绕过去。同一句 review comment 会再来第四次，而每次修的都是实例，不是环境。

## 谁会被救到

反复 review 同一类问题、带新人 / 新 agent、或平台团队维护共享 skill 的人。也适合那些"规则写了很多，但没人执行"的仓库。

## 边界

- 判断类教训无法编码，只能写成带失败例子的文字；不要假装它是 lint。
- 文档放最后，不是"文档不重要"；是因为它不会让任何东西失败。
- 它不替你决定错误该不该归类；一次性的错不值得改环境，见 [14](../14_adapting-pstack/answer.md)。

源码：[`correct`](../../skills/correct/SKILL.md)、[`reflect`](../../skills/reflect/SKILL.md)、[`encode-lessons-in-structure`](../../skills/principle-encode-lessons-in-structure/SKILL.md)。
