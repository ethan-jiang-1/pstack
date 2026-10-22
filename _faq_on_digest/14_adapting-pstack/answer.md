# 按"这件事会不会再发生"选路径

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [correct、reflect 与验证 skill](../../_digest/patterns/correct-reflect-verification.md)

## 直接回答

四条路径，选哪条不看改动的规模，看**这件事会不会再发生**：

| 情况 | 路径 |
|---|---|
| 会重复出现，是**你的**做法 | `automate-me` 做成一个 `-mode` skill |
| 要写或改一份 `SKILL.md` | `authoring-a-skill` playbook |
| 现有 skill 出了错、要修掉这个错 | `correct` |
| 想知道"我们为什么老是踩这个坑" | `reflect` |

只发生一次、又没有现成 playbook 覆盖时，不要改造 pstack：用 `figure-it-out` 现场设计一份，用完就算。一句话：**一次性的走 figure-it-out，会重复的才值得固化成 skill。**

![四条路径：按会不会再发生来选](./figures/adaptation-paths.svg)

## 只发生一次：不要建 skill

`figure-it-out` 是给"没有现成 playbook 覆盖、或工作大到跨多个 call site"的情况设计一次性流程。它的产出是一份**这次用的 playbook**，不是可复用的 skill。

判断标准很简单：如果这件事下个月不会再做一遍，建 skill 就是负债——它会被记住、被索引、然后在某天误导一次。

源码：[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)、[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)。

## 会重复，是你的做法：automate-me

`automate-me` 处理的是**个人习惯变成 skill**：它扫你最近的会话，找出反复出现的模式，然后固化成一个新的 `-mode` skill。

关键区别：它产出的是**入口**（一个 `-mode`），不是一个步骤协议。适合"我每次都手动做这一串"的情况。

源码：[`skills/automate-me/SKILL.md`](../../skills/automate-me/SKILL.md)。

## 要写或改 SKILL.md：authoring-a-skill

真正动 `SKILL.md` 时走 `authoring-a-skill` playbook。它管的是形式正确：

- frontmatter 合法（`description` 引号、`disable-model-invocation` 是否该写）
- 引用的 `references/` 文件真实存在
- 跨 skill 的相对链接能解析
- 结构性改动要有测试用例
- 拿不准就删

这一条最容易被跳过：直接拿编辑器改一份 `SKILL.md` 看起来更快，但改完之后引用的文件可能已经不在了。

源码：[`playbooks/authoring-a-skill.md`](../../skills/poteto-mode/playbooks/authoring-a-skill.md)、[`_digest/system/skill-anatomy.md`](../../_digest/system/skill-anatomy.md)。

## 现有 skill 出错：correct

`correct` 处理的是**单次修正**：某个 skill 或流程给出了错误结果，修掉它。

它和 `reflect` 的分工：`correct` 修这一次的错，`reflect` 问这类错为什么反复出现。修完不追问，下次还会犯同一个错。

源码：[`skills/correct/SKILL.md`](../../skills/correct/SKILL.md)。

## 想让环境自己变好：reflect

`reflect` 是**会话复盘**：三个 reviewer 并行读 transcript（judgment、tooling、divergent），synthesizer 归一成 Accepted / Rejected / Backlog。

两条纪律：

- **Accepted 要等明确批准**才改 skill，不能自己动手。
- **Backlog 直接进 tracker**，不要在这轮就实现。

它回答的问题不是"这次哪里错了"，而是"我们的环境缺了什么，导致这个错会发生"。

源码：[`skills/reflect/SKILL.md`](../../skills/reflect/SKILL.md)、[correct、reflect 与验证 skill](../../_digest/patterns/correct-reflect-verification.md)。

## 改造时最容易漏的三件事

改一处 skill，往往牵动三处：

| 容易漏 | 后果 |
|---|---|
| **索引页**（skill 数、分组表） | 索引和实际文件对不上，下次找不到 |
| **计数**（54 / 24 / 23） | 文档里的数字开始漂移，读者不再相信它们 |
| **跨 skill 引用**（`../<name>/SKILL.md`） | 删了或改了名，别处的路径就断了 |

这也是 pstack 自带原则 `encode-lessons-in-structure` 的意思：能变成检查的，就不要靠提醒。

源码：[`principle-encode-lessons-in-structure`](../../skills/principle-encode-lessons-in-structure/SKILL.md)。

## 代价

- **四条路径容易选错。** 尤其"一次性的错"被当成"需要建 skill"，会制造负债。
- **`reflect` 的成本不低。** 三个 reviewer 加一个 synthesizer，一次复盘比一次修正贵得多。
- **改了 skill 不会自动生效。** 已经开始的任务仍按旧版本跑（skill 在触发时加载）。
- **没有版本锁定。** 装多份来源时，无法声明"我要这个版本的 `how` 配那个版本的 `unslop`"。

## 继续阅读

- [correct、reflect 与验证 skill](../../_digest/patterns/correct-reflect-verification.md)：三条路径各自的边界
- [SKILL.md 结构](../../_digest/system/skill-anatomy.md)：一份 skill 目录里有什么
- [当前行为的源码](../../skills/poteto-mode/playbooks/authoring-a-skill.md)
