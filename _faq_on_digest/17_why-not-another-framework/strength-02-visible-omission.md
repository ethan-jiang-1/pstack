# 02 · 省略要留痕

> [系列索引](./strength-00-index.md) · [FAQ 17](./answer.md) · [上一个：连续段 ←](./strength-01-verified-landing.md) · [下一个：非作者 verdict →](./strength-03-independent-verdict.md)

## 一句话

pstack 不允许"这一步没做"从交付里消失；不做的步骤留在 todo 里，写一行 `skip: <reason>`，让省略变成一个可复核的判断。

![省略的步骤留在 todo 里并写明原因](./figures/visible-skip.svg)

## 局面

一个只在 Stripe webhook 上出现的 bug。本地没有 control surface，也没有测试路径。agent 改了一行，说"修好了"。你看不出它是"确认无法复现"，还是"根本没试"。

这是最容易被忽略的一类失真：交付看起来完整，但"没做的那一步"没有作者、没有理由，也没有人能在 review 时看见。

## pstack 怎么做

1. **步骤逐字复制进 todo。** `poteto-mode` 匹配 playbook 后，把步骤原样复制到 todo；不做的步骤不能删，只能留在列表里，写 `skip: <reason>`。
2. **复现是第一步。** `bug-fix` 要求先自己在匹配的表面上复现，哪怕调试协议让你请用户复现；只有 control surface 确实够不到时，才带一个具体理由去问，而且要先驱动到它能到的最远处。
3. **不适用的维度也留痕。** `feature` 的 throughput checkpoint 用 `n/a: <reason>`，不能因为"这条不适用"就直接消失。
4. **跳过仍要给最接近的检查。** `skip` 不是免死金牌；测试路径不便宜时，要写清替代的可执行检查，而不是放弃验证。

## 一个具体走法

- 第 1 步"在真实表面复现"：先试 control surface，试 replay，试 provider 的 test mode。
- 仍然够不到 → 在 todo 里写：`skip: no control surface for this webhook; replayed provider logs + test mode`。
- 同时给出替代检查：重放同一段日志、在 test mode 里跑同一事件、对比修复前后的响应。
- 第 2 步"二分原因"照常做；跳到第 3 步时，reviewer 能看到"为什么跳过了复现、替代证据是什么"。

## 没有它会怎样

省略是静默的。交付看起来完整，但没人知道它没做，也不知道为什么；下一个 agent 会以为这一步已经过了，或者再犯一次同样的省略。

## 谁会被救到

有外部集成、production-only 状态、或"本地起不来"的团队。越是够不到真实表面的项目，越需要把"没做"写出来，而不是让它消失。

## 边界

- `skip` 不是"允许不做"；它是"允许不做，但要留下理由和替代检查"。
- 如果所有验证都被 skip 掉，问题不在 todo，而在任务本身：先回到 [09](../09_when-is-it-actually-done/answer.md) 或 [15](../15_is-it-over-engineered/answer.md)。
- 它不替你决定该不该跳过；它只保证跳过这件事有人负责。

源码：[`poteto-mode`](../../skills/poteto-mode/SKILL.md) 的 Playbooks 一节、[`bug-fix`](../../skills/poteto-mode/playbooks/bug-fix.md) 第 1 步、[`feature`](../../skills/poteto-mode/playbooks/feature.md) 第 3 步。
