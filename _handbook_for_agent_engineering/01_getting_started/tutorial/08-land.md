# 08 落地

> 教程 08 · 上一页：[07 用证据收口](./07-evidence.md) · 下一页：[09 把经验写回环境](./09-learn.md)

## 眼前的问题

三个 PR 都绿了，评审也过了。团队说"可以合了"。

但中间那个 PR 没有独立 verdict。你合了它，上面两个也会跟着进 trunk。

## 一句话判断

**只落地从最低未合并 PR 开始、连续通过验证的那一段。每个 PR 一个没写这份代码的 verifier；rebase 后用 patch-id 复核；`babysit` 推到 merge-ready，但不替你合。**

![只落地从底部开始连续通过验证的那一段](../../../_faq_on_digested/04_how-do-i-know-it-works/figures/contiguous-run.svg)

## 连续段

从最低未合并的 PR 往上走，遇到第一个没有 `PASS` 或 `PASS+NOTES` 的就停。它下面的 PR 是这一段，上面的是天花板。

一个没验证的 PR 上面的 PR 再绿也要等，因为它不能绕过下面那段代码单独落地。

一个例外：如果上面的 PR 既不依赖也不包含下面那段代码，它可以单独落到 trunk。但它需要一个新 verdict，因为旧的 verdict 是在那段代码还在下面时跑的。

## patch-id

verdict 记的是 patch，不是 commit。rebase 之后 SHA 变了，但 patch-id 可能不变。

用 `git patch-id` 对比 verdict 时的 patch 和当前 head：补丁变了才重新验证，补丁没变则旧 verdict 仍然覆盖。

一个窄例外：差异只在测试、文档或 lint 配置，而且验证通道在两边构建等价。即便如此，改动本身仍要重新检查和评审，因为旧 verdict 没见过它。

## babysit 与 Always pause

`babysit` 把 PR 推到 merge-ready：先冲突，再评审线程，再 CI。它不 rebase、不 force-push，也不替你合。

落地是不可逆的那一步。部署、删数据、给客户发消息，都在 **Always pause** 里；有授权也要停。

## 你现在能做什么

合之前看两件事：

1. 每个 PR 的 verdict 是谁给的，他有没有写这份代码。
2. 栈是不是连续的，中间有没有断点。

中间有一个没验证，就停在它下面。

## 源码

- [`skills/poteto-mode/playbooks/shipping.md`](../../../skills/poteto-mode/playbooks/shipping.md)
- [`skills/poteto-mode/playbooks/babysit.md`](../../../skills/poteto-mode/playbooks/babysit.md)
- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Autonomy 一节
