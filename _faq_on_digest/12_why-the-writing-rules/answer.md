# 因为回复是交付面，不是寒暄

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [unslop 与 technical-writing](../../_digest/patterns/prose-discipline.md)

## 直接回答

在 pstack 里，每份 playbook 都以 `Reply` 结尾，**它定义这次交付必须包含什么**。所以回复不是"顺便说一下"，它是成果的一部分——代码做对了但讲不清楚，交付就是没完成。

那些看起来过细的规则，每一条都在堵一个具体的失真。

## 四条规则各自在防什么

| 规则 | 表面看是 | 实际防的是 |
|---|---|---|
| **短陈述句，一句一个想法** | 文风偏好 | 长句会把两个论断粘在一起，读者无法分别核对 |
| **不用长破折号，冒号不作句中连接** | 排版洁癖 | 这类插入结构常被用来塞进没验证过的补充，读者扫过去就当成了事实 |
| **每个论断带证据或标签** | 啰嗦 | 把"测出来的""推出来的""猜的"混在一起，是最常见的过度声明来源 |
| **不虚构链接、引用、transcript** | 常识 | 这是唯一一条越界就毁掉全部可信度的规则 |

前三条是**可读性换可核对性**，第四条是底线。

源码：[`skills/poteto-mode/SKILL.md#writing-the-reply`](../../skills/poteto-mode/SKILL.md#writing-the-reply)、[`skills/unslop/SKILL.md`](../../skills/unslop/SKILL.md)。

## 为什么"短"不等于"少"

源码里有一句是这套规则的核心：**简洁不是删内容的借口**。句子要短，但 playbook 的 Reply 里点名的每一节都得在：细节、取舍、选择、未决的决定。

所以它要的不是"写少点"，是"每件事写清楚，然后别加废话"。这两件事经常被搞混：把内容砍掉一半、句子依然又长又绕，那是最差的结果。

源码：[`skills/poteto-mode/SKILL.md#writing-the-reply`](../../skills/poteto-mode/SKILL.md#writing-the-reply)。

## 证据标签为什么是硬的

"这个改动把加载时间降了 40%"——这句话有三种可能的来源：量过、推出来、猜的。三种的可信度差一个数量级，但在中文里读起来一模一样。

规则要求**在同一个句子里**带上证据或标签。不是加一段免责声明，是让这句话本身不可误读。源码的说法是：预测和看不到的原因都算 guess；**永远不要把你能自己跑的检查丢给人。**

这一条直接接上了 [09：什么算完成](../09_when-is-it-actually-done/answer.md)——没有标签的数字，等于没有证据。

源码：[`skills/poteto-mode/SKILL.md#writing-the-reply`](../../skills/poteto-mode/SKILL.md#writing-the-reply)。

## 四类文字，四条规则

不是所有文字都用同一套：

| 写什么 | 用哪个 skill |
|---|---|
| 任何散文表面，包括你给人的回复 | `unslop` |
| 文档、RFC、README、PR 描述、commit message | `technical-writing` |
| 提交前的清理 | `deslop`（cursor-team-kit 插件） |
| 提交评论前 | `no-comments` |

`technical-writing` 在 `unslop` 之上还有一层结构纪律（Diátaxis：这篇是 tutorial 还是 reference），所以它管的是"文档类型对不对"，`unslop` 管的是"句子干不干净"。

源码：[`skills/poteto-mode/SKILL.md#writing-the-reply`](../../skills/poteto-mode/SKILL.md#writing-the-reply)。

## 为什么"事后清理"不管用

源码有一句很直接的话：**边写边写干净，事后清理去不掉这些模式**。

原因是这类问题不是错字，是结构：长句、插入语、没有标签的论断，都是思维方式的外化。写的时候想着"先写出来再整理"，整理阶段你只会改标点，不会重写思路。

## 代价

- **写起来更慢。** 每句话都要想清楚它在断言什么、依据是什么。
- **会显得生硬。** 短句加证据标签，读起来像报告，不像人说话。
- **规则偏英文语感。** 长破折号、冒号的禁忌是从英文写作习惯来的，中文里对应物不完全一样。
- **`deslop` 依赖插件。** 没装 `cursor-team-kit` 时这一步要自己替代。

## 继续阅读

- [unslop 与 technical-writing](../../_digest/patterns/prose-discipline.md)：两套规则的分工与各自的边界
- [一份 playbook 的解剖](../../_digest/playbooks/anatomy.md)：`Reply` 为什么是骨架三件事之一
- [当前行为的源码](../../skills/poteto-mode/SKILL.md#writing-the-reply)
