# 06 把工作交出去

> 教程 06 · 上一页：[05 切成可验证的单元](./05-slice.md) · 下一页：[07 用证据收口](./07-evidence.md)

## 眼前的问题

批量归档的接口单元已经独立了。你要不要派一个 subagent 去做？

派了之后，它做了很多，回来只说"已完成"。你打开 diff，发现它改了三个不该改的文件，验收也没跑。

## 一句话判断

**独立切片、批量阅读、并行设计、对抗评审，才值得派 subagent。一份够用的 brief 写五件事：第一行读 `worker.md`、目标与范围、验收、指针、权限。这不是固定 schema；bar 就是全部 bar。默认 fresh，不 resume。**

![一份 brief 的五件事](../../../_faq_on_digested/03_how-should-i-run-it/figures/delegation-brief.svg)

## 四种值得派的情况

1. **独立的切片。** 每个 package 一个 worker，互不依赖。
2. **批量阅读。** 大 log、大 trace、整个目录，主线程只要摘要。
3. **并行的设计或尝试。** `arena` 的候选，各自一个 worktree。
4. **对抗评审。** 不同模型、不同盲点。

不值得派的情况：任务小到 brief 比做还长；切片之间共享同一棵树；你需要它的中间过程，而不是结果。

## 一份 brief

```text
Read /abs/path/to/poteto-mode/worker.md before anything else.
Goal: implement the archive endpoint and its permission check.
Scope: src/archive/**, src/api/archive.ts; don't touch the UI.
Done: POST /archive returns archived/skipped; no permission returns 403; unit tests pass.
Pointers: src/archive/README.md; docs/archive-shape.md.
You may commit; don't open the PR.
```

五个部分：

- **第一行：读 `worker.md`。** 操作者的规则不会自动到达 subagent。
- **目标与范围。** 做什么，不做什么。
- **验收。** 什么算完成，要什么证据。
- **指针。** 文件路径、分支、日志位置。不要把大段内容内联。
- **权限。** 哪些可以直接做，哪些要停。

`worker.md` 有一条容易忽略的规则：**kickoff 里的 bar 就是全部 bar，不要在它上面再加检查、gate 或 sign-off。** 你加一层"再确认一下"，成本会乘上每个 worker。

## fresh 还是 resume

fresh 是默认。修一轮、跟进、重试、下一个队列项，都开一个新 subagent，带上原始 brief、后续指令和上一个 agent 的报告。

只有工作依赖它内部的状态（checkout、未提交改动、还在跑的进程）时，才 resume。

## 只有一个模型、没有 subagent

把并行改成串行：一次只做一个切片，自己做独立复查，或者让同一个模型在干净上下文里重跑一遍。

模型差异买不到，至少保留"不是作者自述"这条规则。

## 你现在能做什么

写一份不超过六行的 brief。如果 brief 比任务本身还长，别派，自己做。

派出去之后，你仍然拥有它的工作：看 diff、跑检查、写自己的总结，不原样转述"我改好了"。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Subagents 一节
- [`skills/poteto-mode/worker.md`](../../../skills/poteto-mode/worker.md)
- [`docs/guide/07-overnight.md`](../../../docs/guide/07-overnight.md)
