# 09 把经验写回环境

> 教程 09 · 上一页：[08 落地](./08-land.md) · 下一页：[手册目录](../../02_hardcore/manual/README.md)

## 眼前的问题

Agent 又一次改了 `dist/` 里的生成文件。你已经纠正过两次。

第一次你说"别改 dist"，它点头。第二次它又改了。第三次你还要说一遍吗？

## 一句话判断

**第一次提醒，第二次改环境。让错误写不出来，比记住一条规则可靠。**

![在能生效的最高层修](../../../_faq_on_digested/05_when-should-i-stop/figures/correct-ladder.svg)

## 从高到低修

`correct` 的顺序是：

| 层 | 做什么 | 为什么排这里 |
|---|---|---|
| 架构 | 每份状态一个 owner，每件事一条路；隐藏内部实现；删掉旧路和会被照抄的死代码 | 让错误写法根本不存在 |
| 类型 | 让坏状态写不出来 | 写不出来就编译不过 |
| lint / CI | 错误信息直接说该用什么 | 写出来了也会被拦 |
| 测试 | 行为坏了就红，内部改动不红 | 拦住回归 |
| 文档 | 只写判断类的教训 | 跳过文档不会有东西失败 |

每一条新检查都要在一个真实的历史错误上失败过。没失败过的检查，证明不了什么。

## 一个例子

Agent 每次都顺手编辑 `dist/` 里的生成文件。

- 架构层：把 `dist/` 变成只读，或者从工作区移出去。
- CI 层：加一条"生成文件与源不一致就失败"的检查。
- 文档层：写"不要改 dist"。

前两层能让错误停下来；第三层只能提醒。先试前两层。

## reflect 与 automate-me

- **`reflect`** 读整段 transcript，找五类东西：你给过的纠正、agent 自己发现的命令和怪癖、本可以自己取到的上下文、被跳过或没在真实产物上跑的检查、应该触发却没触发的 skill。只有六个月后仍成立、会改变未来行为、能落到某个 skill 上的，才留下。
- **`automate-me`** 把反复出现的个人做法写成你的 `-mode`。只固化真正稳定的习惯；一条被另一次对话推翻的规则是噪声。

一次性的工作用 `figure-it-out` 现场设计流程，用完就算。不要为一次性的工作建 skill。

## 你现在能做什么

挑一个你纠正过两次的错误。问：能不能让它在架构或类型层写不出来？不能的话，加一条会失败的 lint 或测试。

如果它只发生一次，或者下个月不会再有，不要建 skill。

## 源码

- [`skills/correct/SKILL.md`](../../../skills/correct/SKILL.md)
- [`skills/reflect/SKILL.md`](../../../skills/reflect/SKILL.md)
- [`skills/automate-me/SKILL.md`](../../../skills/automate-me/SKILL.md)
- [`skills/principle-encode-lessons-in-structure/SKILL.md`](../../../skills/principle-encode-lessons-in-structure/SKILL.md)
