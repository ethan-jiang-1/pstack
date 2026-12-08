# 04 · 并行先分所有权

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：非作者 verdict ←](./strength-03-independent-verdict.md) · [下一个：授权门 →](./strength-05-safe-autonomy.md)

## 一句话

pstack 不靠"agent 自觉"来并行；它先把**写权限、拓扑权、验证记录**分清楚：一个 writer 一个 worktree，一个 stack 一个 stacker，ledger 按 PR + head SHA 记账。

![并行 agent 的所有权、stacker 与 ledger](./figures/parallel-ownership.svg)

## 局面

一个多天 program，12 个 unit，3 条 track。两个 worker 碰到同一个文件；一个 stacker 在 rebase 链；一个 worker 自报"done"，但 ledger 里没有 verdict。

这不是模型能力问题，是并行系统的老问题：共享写、拓扑竞争、验证记忆。agent 越多，越容易被这三件事放大。

## pstack 怎么做

1. **写者分离。** worker 只写自己那份；共享文件要么拆 unit，要么串行。
2. **非作者 verdict。** 每个 PR 一个没写这份代码的 verifier；作者自证、绿 CI、bot approval 都不算。
3. **patch-id 让旧 verdict 失效。** rebase 之后 head SHA 变了，旧 verdict 不能直接信；比对 patch-id，或对新 SHA 重跑。
4. **决策轨迹可审计。** 关键判断写进 `show-me-your-work` 的 decision trail，交付前用另一个 vendor 的 subagent 复查。
5. **fresh 优先于 resume。** 只有新工作严格依赖旧 agent 的本地 checkout、未提交改动或还在跑的进程时才 resume。

## 一个具体走法

- 两个 unit 都要改 `config.ts` → 拆成一个 unit，或让其中一个先等；不允许两个 worker 同时写。
- 三个 worktree 各自推进；完成后把 branch + head SHA 交给没写这份代码的 verifier。
- rebase 链之后，旧 verdict 的 patch-id 与新 head 失配；对新 SHA 重跑。
- 一个 worker 自报"done" → verifier 判 `FAIL` → 不合并，先修。

## 没有它会怎样

两个 worker 互相踩文件；作者自己验自己；rebase 之后旧 verdict 还在被信任；一个"done"的自报被当成完成。最后不是慢，而是乱。

## 谁会被救到

同时跑多个 agent、多天 program、或需要把 PR 栈持续保持绿色的团队。一个人、一个短任务，不需要这套。

## 边界

- 一个 agent 能做完的活，不要开多 agent program；见 [06](../06_how-much-autonomy-is-safe/answer.md) 的四级。
- 写者分离是硬规则（[`principle-separate-before-serializing-shared-state`](../../skills/principle-separate-before-serializing-shared-state/SKILL.md)）；共享文件要么拆 unit，要么串行。
- 它不替你决定 unit 怎么切；切分是 `feature` / `multi-phase-plan` 的事。

源码：[`skills/swarm/SKILL.md`](../../skills/swarm/SKILL.md)、[`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`playbooks/pause-safely.md`](../../skills/poteto-mode/playbooks/pause-safely.md)。
