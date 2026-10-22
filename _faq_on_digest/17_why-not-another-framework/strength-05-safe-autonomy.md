# 05 · 授权不覆盖不可逆写入

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：并行所有权 ←](./strength-04-parallel-ownership.md) · [下一个：环境阶梯 →](./strength-06-environment-hardening.md)

## 一句话

grant 改变的是"要不要问"，不是"什么算完成、什么不能做"；operator 点名的 gate 和 Always pause 永远不动。

![授权覆盖的范围与不可逆门](./figures/autonomy-gates.svg)

## 局面

你说"going to bed, keep going"，希望它把栈做完。它确实做完了：修、验、推、把栈推到 merge-ready。然后它停在那里，没有部署，也没有 force-push 共享分支。

这不是它"没听懂"；这是 pstack 的授权边界：可逆的产品 / operator 选择可以自己定，不可逆写入不行。

## pstack 怎么做

1. **full grant 覆盖 grant 明确覆盖的产品 / operator 选择。** 能自己定的自己定，然后报告；只有 operator 能做的选择，用一个默认值推进，并说明可以改成什么。
2. **点名 gate 和 Always pause 不动。** force-push 共享分支、部署、删除数据、给客户发消息，仍然等人；operator 明确点名的 gate，即使有 full grant 也要等。
3. **按形态区分落地权。** `Autopilot-stack` 只构建和验证，落地仍归 operator；`Autopilot-full` 的 owner 可以在验证后合并；`Orchestrate` 的 coordinator 不写代码。
4. **换任务要重新判断授权。** "going to bed, keep going" 覆盖当前任务，不继承给下一个任务。

## 一个具体走法

- agent 遇到一个可逆的产品取舍 → 自己定，报告里写"我选了 X，因为 Y"。
- 遇到部署 → 在 `gates.md` 留一个 gate：问题、选项、默认值；不执行。
- 栈推到 merge-ready → 停；不 force-push，不合并，除非 operator 明确要求 merge / land / ship。
- 第二天你回来 → 看到的是"完成了什么、卡在哪个门、默认值是什么"，不是"我顺手部署了"。

## 没有它会怎样

两种都坏：把"全自动"理解成"连部署也做"，或者每遇到一个可逆选择就停下来问，grant 等于没给。前者危险，后者浪费。

## 谁会被救到

跑 overnight / 队列 / 长任务的 operator，以及有不可逆写入的团队。它也适合那些"授权词很模糊"的场景：grant 只覆盖可逆部分，模糊不会变成危险。

## 边界

- grant 的措辞仍然重要；"你看着办"不等于"随便部署"。
- `Autopilot-full` 的 merge 权是明确的形态授权，不是所有 grant 都有。
- 它不替你判断哪些动作不可逆；Always pause 是清单，不是全部。

源码：[`poteto-mode`](../../skills/poteto-mode/SKILL.md) 的 Autonomy 一节、[`06`](../06_how-much-autonomy-is-safe/answer.md)、[`10`](../10_ask-or-decide/answer.md)。
