# 07 · 长任务留下可审计的轨迹

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：环境阶梯 ←](./strength-06-environment-hardening.md)

## 一句话

长任务交回时，pstack 要的不是一段更长的总结，而是一份**别人能沿着证据指针走一遍**的 decision trail。

![decision trail 与 transcript 审计](./figures/decision-trail.svg)

## 局面

一个 6 小时的自主运行结束了。它给你一段总结："迁移完成，测试通过。"你想知道它有没有真的验证、有没有跳过一步、为什么选了这个方案。总结里没有。

总结是自述。它可以在结果不成立时依然通顺；跳过的那一步、换掉的方案、没跑成功的验证，都会在总结里消失。

## pstack 怎么做

1. **`decisions.tsv` 一行一个决定。** 字段是 ts、phase、decision、why、evidence、result；evidence 必须是指针（commit、PR、`file:line`、artifact），不是一段话。
2. **只追加。** 错误不删，用新行覆盖；历史可以被追溯。
3. **交回前对 transcript 审计。** 读这次运行的 transcript，逐行检查：每行是否对应真实决定、证据是否能解析；发现漏记就补一行。
4. **不同模型家族复查。** 派一个与干活者不同家族的 subagent 读 log 和 transcript，指出弱证据、没证明的验证、事后看很冒险的选择、随手扫会漏的缺口。
5. **回复末尾给 Attention。** 先写 reviewer 的模型，再列它标出的行；"No flags" 也是合法结果，但模型名不能省。

## 一个具体走法

- 每个决定点写一行：选了什么、为什么、证据指针、结果。
- 交回前审计：发现"验证迁移"这件事只在总结里，没有对应行 → 补一行，写清实际跑的命令和结果。
- 跨模型 reviewer 读完后说："第 7 行的证据是一个本地路径，别人打不开；第 12 行没有对应的 transcript 记录。"
- 回复里给 Attention 段，指明这两行；不重做工作，只标风险。

## 没有它会怎样

你只能相信总结。跳过的一步、换掉的方案、没跑成功的验证，都不会留下痕迹；下一个接手的人（或下一个 agent）要从零重建判断。

## 谁会被救到

长任务、离开后要复查的工作、以及需要向别人解释"为什么这么定"的人。它也适合多阶段迁移、跨天运行、和需要交接的场景。

## 边界

- trail 不是正确性证明；它只让"有没有做、证据在哪"可审计。
- 默认本地、不进 git；只有 reviewer 需要时才提交，提交前按 [18](../18_data-and-privacy/answer.md) 检查私有内容。
- 它不替代 verdict；verdict 管"这次改动对不对"，trail 管"这次运行有没有偷偷跳过什么"。

源码：[`show-me-your-work`](../../skills/show-me-your-work/SKILL.md)。
