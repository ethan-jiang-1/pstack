# 04 · 并行先分所有权

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：非作者 verdict ←](./strength-03-independent-verdict.md) · [下一个：授权门 →](./strength-05-safe-autonomy.md)

## 一句话

pstack 不靠"agent 自觉"来并行；它先把**写权限、拓扑权、验证记录**分清楚：一个 writer 一个 worktree，一个 stack 一个 stacker，ledger 按 PR + head SHA 记账。

![并行 agent 的所有权、stacker 与 ledger](./figures/parallel-ownership.svg)

## 局面

一个多天 program，12 个 unit，3 条 track。两个 worker 碰到同一个文件；一个 stacker 在 rebase 链；一个 worker 自报"done"，但 ledger 里没有 verdict。

这不是模型能力问题，是并行系统的老问题：共享写、拓扑竞争、验证记忆。agent 越多，越容易被这三件事放大。

## pstack 怎么做

1. **one writer per worktree / branch。** worker 只写自己那份；不 rebase、不 retarget、不 merge。
2. **一个 stack 只有一个 stacker。** 只有它能改拓扑：chain rebase、force-push、base retarget、merge；其他角色只报告冲突。
3. **ledger 是验证的事实。** 一行一个 verdict，键是 PR + head SHA：`live-ui-verified`、`unit-test-verified`、`type-check-only`、`verifier-blocked`、`verifier-failed`。CI 绿只是输入，不是 verdict；新 head 让旧行失效；verifier 可以覆盖 worker 的自报。
4. **coordinator 不写代码（机械落地除外）。** 它写 brief、排空队列、做判断；brief 的九个字段填不满就拒绝 spawn。
5. **fresh 优先于 resume。** 只有新工作严格依赖旧 agent 的本地 checkout、未提交改动或还在跑的进程时才 resume。

## 一个具体走法

- 两个 unit 都要改 `config.ts` → 拆成一个 unit，或让其中一个先等；不允许两个 worker 同时写。
- 三个 worktree 各自推进；完成后把 branch + head SHA 交给 stacker。
- stacker rebase 链，ledger 里旧 head 的行失效；verifier 对新 head 重跑。
- 一个 worker 自报"done" → ledger 里是 `verifier-blocked` → coordinator 不合并，先修环境或重新验。

## 没有它会怎样

两个 worker 互相踩文件；stacker 和 babysitter 同时改拓扑；rebase 之后旧 verdict 还在被信任；一个"done"的自报被当成完成。最后不是慢，而是乱。

## 谁会被救到

同时跑多个 agent、多天 program、或需要把 PR 栈持续保持绿色的团队。一个人、一个短任务，不需要这套。

## 边界

- 一个 agent 能做完的活，不要上 orchestrate；见 [06](../06_how-much-autonomy-is-safe/answer.md) 的四级。
- 一个 writer per worktree 是硬规则；共享文件要么拆 unit，要么串行。
- 它不替你决定 unit 怎么切；切分是 `feature` / `multi-phase-plan` 的事。

源码：[`orchestrate`](../../skills/poteto-mode/playbooks/orchestrate.md) 的 Roles、Stack safety、Verification；[`pause-safely`](../../skills/poteto-mode/playbooks/pause-safely.md)。
