# 先分类，再决定要不要问

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [自主与 gate](../../_digest/system/autonomy-and-gates.md)

## 直接回答

不要问"要不要问人"，先问"这是哪一类岔口"。pstack 把岔口分成五类：一类不用问，两类要问人，两类只能等（有授权也要等）。

| 类别 | 处理 |
|---|---|
| **跑一下就能观察的事实** | 不问。去跑，让结果决定 |
| **产品 / 偏好 / 方向** | 没有授权时问；有授权时自己定并报告 |
| **只有 operator 能做的选择** | 没有授权时等；有授权时用一个默认值推进，并说明可以改成什么 |
| **operator 明确点名的 gate** | 即使有授权也要等 |
| **`Always pause` 的不可逆写入** | 永远等 |

![五类岔口，以及有授权后哪些行为改变](../../_digest/figures/ask-classification.svg)

一句话：**能靠做出来回答的，不属于人。**

## 第一类：跑一下就知道的

这是最常被误判成"需要问"的一类。典型问法是：

- "你觉得这个布局哪个好？"
- "这个方案和那个方案哪个快？"
- "这个 bug 是不是时序问题？"

这些都不是人的问题。布局可以截个图比较，速度可以跑一遍，时序可以加 instrumentation 看。源码的判据很宽：**行为、时序、布局、输出、性能，甚至"一个 eval 能不能把它们分开"，都算可观察。**

处理方式有两种：`Prototype` playbook 做一次一次性探针，让结果定；或者如果这是个只读 Investigation，直接跑出答案。

问人的代价不只是打扰：**人凭偏好给的那个答案，质量低于跑一次得到的结果。**

源码：[`skills/poteto-mode/SKILL.md#non-negotiables`](../../skills/poteto-mode/SKILL.md#non-negotiables)、[`playbooks/prototype.md`](../../skills/poteto-mode/playbooks/prototype.md)。

## 第二类：真正的产品与偏好

"这个功能要不要做""这个取舍偏向谁""这样交互用户会不会困惑"——这些实验定不了，因为它们问的是**应该**，不是**是什么**。

没有授权时问人，并且：

- 给选项，不要只给一个问题；
- 人用自己的话回答，**不要给"回复 A 表示同意"这类 shorthand token**；
- 推荐是判断，不是附和。"不做"、"这不值得占位置"都是可接受的回答。

有授权（"run until done"、"going to bed"、"be fully autonomous"）时，自己做决定、执行、报告，不要请求确认。

源码：[`skills/poteto-mode/SKILL.md#autonomy`](../../skills/poteto-mode/SKILL.md#autonomy)。

## 第三类：只有 operator 能做

改名、对外发布、动别人的仓库、承诺一个日期。这类事情 agent 做不了。

没有授权时等。有授权时**用一个默认值推进**，然后在报告里说清：我按 X 推进了，你可以让我改成 Y。

注意这和第二类的区别：产品取舍是"你更想要哪个"，operator-only 是"只有你有权限/信息做这个决定"。

## 第四类和第五类：等，没有例外

- **operator 点名的 gate。** 例如 `multi-phase-plan` 的 review gate、`autopilot-full` 里 operator 声明属于自己的 item。**有 full grant 也要等。**
- **`Always pause`。** force-push 到共享分支、部署、删除数据、给客户发消息。这些是不可逆写入，授权不覆盖。

## 两个常见误判

| 误判 | 后果 | 正确做法 |
|---|---|---|
| **把所有不确定都丢给人** | 人被问废，而且答案质量更低 | 先分五类，只有第二、三类才问 |
| **把产品取舍当成可观察事实** | 自己拍板做了产品决定，人回来才发现方向错了 | 跑不出来的就是产品问题，必须问 |

两个误判的根源相同：**没有先分类就行动**。分类本身只要几秒，省掉它的代价是整段工作作废。

## 授权之后行为怎么变

有 full grant 时，第二、三类里的"问"与"等"都变成"做 + 报告"：

- 产品取舍：自己定，报告里说明选了什么、为什么。
- operator-only：用一个默认值，报告里说清可以改成什么。
- 跑一下能观察的：本来就不问。

唯一不变的是**命名 gate 与 `Always pause`**。这也解释了为什么 `Autopilot-stack` 只授权构建与验证、落地仍归 operator：落地是不可逆的那一步。

## 代价

- **分类需要判断力。** "这是产品问题还是可观察问题"本身就要想清楚，分错了两个方向都错。
- **授权边界靠人给。** grant 的措辞模糊时（例如"你看着办"），哪一类被覆盖并不明确。
- **有授权时更容易过度自信。** 决定变快，但错得也更远，报告是唯一的补救。

## 继续阅读

- [自主与 gate](../../_digest/system/autonomy-and-gates.md)：五类岔口与 gate 表的完整出处
- [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)：长任务能授权到哪、怎么审计
- [当前行为的源码](../../skills/poteto-mode/SKILL.md#non-negotiables)
