# 01 · 只落地连续通过的那一段

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [下一个：省略要留痕 →](./strength-02-visible-omission.md)

## 一句话

pstack 不把"每个 PR 都绿"当成"这个栈能落地"；它只交出**从最低未合并 PR 开始、连续有 `PASS` 或 `PASS+NOTES` 的那一段**。

![四段栈：只落地底部连续通过的一段](./figures/contiguous-run.svg)

## 局面

你有一个 4 段栈：PR1 验过，PR2 没有 verdict，PR3、PR4 都绿。CI 全绿，bot 也 approve 了。按"每个 PR 都绿"的直觉，PR3、PR4 可以先合。

问题在于：PR3、PR4 的绿，是在 PR2 的代码之上跑出来的；PR2 没被独立验证过，合进去以后，上面两段也一起进了 trunk。你合的不是三个 PR，是一段没有验过的栈。

## pstack 怎么做

1. **每个 PR 一个 verifier。** 由没写这份代码的 agent 跑，给出 `PASS`、`PASS+NOTES` 或 `FAIL`；作者自证、绿 CI、bot approval 都不算。
2. **从底部往上走。** 第一个没有 `PASS` / `PASS+NOTES` 的 PR 就是停止点，它上面的 PR 再绿也要等。
3. **一次落一个。** 只合当前这一段最低的未合并 PR；合完把下一段 retarget 到 trunk，再验、再合。
4. **rebase 后复核。** SHA 变了，旧 verdict 未必还覆盖当前 head；用 `git patch-id` 比补丁。补丁没变，旧结论可留；补丁变了，重新验证。只有测试、文档或 lint 配置的差异，并且 lane 在两边构建等价时，才有例外。

## 一个具体走法

- PR1 有 `PASS` → 落地。
- PR2 没有 verdict → 停止点；PR3、PR4 等待。
- PR1 rebase 后 SHA 变了 → 比 patch-id：补丁没变，PR1 的 verdict 仍然有效，合。
- PR2 拿到 verdict → 合；PR3 retarget 后如果补丁变了 → 重新验，不用旧结论。
- PR4 在 PR3 之上，继续等，直到它进入连续段。

## 没有它会怎样

- 你会把 PR3、PR4 合到一个没验过的 PR2 上；栈看起来全绿，但中间那段没人跑过。
- 或者 rebase 之后继续用旧 verdict，而它其实没看过新代码。
- 单个 PR 的检查永远发现不了"栈中间缺一个 verdict"这种问题。

## 谁会被救到

用 PR 栈、merge train、或一次改跨多个 PR 的团队。人越忙，越容易只看"绿不绿"；这一段 gate 是给"没时间逐个读 diff"的人用的。

## 边界

- 只有一个 PR 时，"连续段"退化成"这个 PR 有没有 verdict"；机制仍然有用，但那不是它的主场。
- verifier 需要能跑起来的环境；环境起不来时是 `verifier-blocked`，不是通过。
- 它不替你判断 PR 该不该拆；拆得对不对是 `feature` / `multi-phase-plan` 的事。

源码：[`shipping`](../../skills/poteto-mode/playbooks/shipping.md) 第 1–3 步。
