# 03 · 完成不由作者自证

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：省略留痕 ←](./strength-02-visible-omission.md) · [下一个：并行所有权 →](./strength-04-parallel-ownership.md)

## 一句话

pstack 只把**没写这份代码的人**给出的 `PASS` / `PASS+NOTES` 当成 verdict；作者自证、绿 CI、bot approval 都不是。

![作者自证与非作者 verdict 的区别](./figures/non-author-verdict.svg)

## 局面

设置页加了一个开关。作者写了单测，mock 了 API，测试全绿，CI 也绿，bot 还 approve 了。verifier 打开真实 UI，发现空状态是空白的，因为 seed 数据没写进去。

作者的单测没有错：它测的是"我 mock 的那个 API 被调用了"。它没有测"用户打开页面时看到什么"。

## pstack 怎么做

1. **每个 PR 一个 verifier。** 由没写这份代码的 agent 跑；它像用户一样用 control skill 驱动真实表面。
2. **parent against head。** 验证的是当前 head 相对 parent 的行为，不是某个中间状态。
3. **只认三种结论。** `PASS`、`PASS+NOTES`、`FAIL`；`verifier-blocked` 不是通过。
4. **写明谁给的。** 回复里要说清 verdict 来自谁；作者自证、绿 CI、bot approval 都不算，因为它们没有像用户那样把功能跑一遍。

## 一个具体走法

- verifier 按 feature map / control skill 起应用，seed 一条真实数据。
- 打开设置页，点开关，刷新，再点一次。
- 空状态是空白 → `FAIL`，写清复现步骤和截图。
- 作者修 seed / 空状态 → 新 head → verifier 重跑 → `PASS+NOTES`，注明"空状态由 seed 修复，未覆盖并发切换"。

## 没有它会怎样

作者检查的是"我想建的东西"；测试编码的是作者的假设。真实路径没人走过，直到用户走过来。绿 CI 和 bot approval 只证明"既有断言仍然成立"，不证明"这条路径能用"。

## 谁会被救到

UI / CLI 产品、高 blast radius 的改动、以及"在我机器上是好的"反复出现的地方。也适合那些 reviewer 很忙、只能看 CI 的团队。

## 边界

- verifier 需要能跑起来的环境；起不来时是 `verifier-blocked`，不是通过。
- 新 head 会让旧 verdict 失效；rebase 后用 patch-id 复核，见 [01](./strength-01-verified-landing.md)。
- 它不替代 benchmark；性能数字仍要过七问，见 [09](../09_when-is-it-actually-done/answer.md)。

源码：[`shipping`](../../skills/poteto-mode/playbooks/shipping.md) 第 1 步、[`prove-it-works`](../../skills/principle-prove-it-works/SKILL.md)。
