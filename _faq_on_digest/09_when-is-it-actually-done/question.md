# 测试都绿了、CI 也过了，为什么还不能说完成？

> [FAQ 首页](../README.md) · [直接回答](./answer.md)

## 问题要解决什么

写完代码，测试通过，CI 全绿，PR 上还有个 bot 给了 approve。这时候说"做完了"似乎没有任何问题。但 pstack 会把这样的交付挡回来，要求一堆额外的东西：非作者 verifier、真实表面、patch-id、decision trail。

这个问题讨论的是**"完成"在 pstack 里到底指什么**：哪几样东西能算证据、哪几样只是看起来像证据、以及为什么"绿"不等于"安全"。

## 不在本问题范围内

- 每个验证 skill 的完整步骤：见 [`prove-it-works`](../../skills/principle-prove-it-works/SKILL.md)、[`benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md)、[`shipping`](../../skills/poteto-mode/playbooks/shipping.md)。
- 自主运行到哪一步该停、怎么审计：见 [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)。
- 为什么要有这一整套设计：见 [验证与 verdict](../../_digest/patterns/evidence-first.md)。
