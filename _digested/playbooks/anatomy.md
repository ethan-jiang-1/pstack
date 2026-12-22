# 一份 playbook 的解剖

[为什么会有这个类别](./why-playbooks.md) 讲的是它解决什么问题；这一页讲它**长什么样、该按什么顺序读**。

## 骨架

![一份 playbook 的解剖](../figures/playbook-anatomy.svg)

> **读图判断：** 读 playbook 别顺读正文，先盯三样：顶盖 `You own`（谁兜底）、核心舱里的失败出口（不过去哪）、底盖 `Reply`（怎么交账）。

22 份里有 18 份是同一个骨架：

```text
### <Title>

**You own <something>. <一句边界>.**

1. 步骤（带可检查条件与失败出口）
...
N. Run **Opening a PR**.   ← 只读或不再交付改动的流程以 Reply 结束，不执行这一步

**Reply:** 这次交付必须包含的文本形状。
```

三样东西各自解决一个问题：

- **`You own` 定义责任。** 不是摘要，是责任声明。agent 的默认失败是责任在步骤之间扩散——每一步都做了，没人负责结果。一行 `You own` 把结果钉在一个人身上。
- **步骤定义顺序与失败出口。** 每一步都写"做到什么算过、过不了往哪走"，而不是只写动作。
- **`Reply` 定义交付面。** 交付不是"做完了"，是"按这个形状说清楚"。

三者缺一，playbook 就退化成一份提示词建议。**只有同时具备责任、顺序、交付面三者的文本，才真的能约束执行。**

源码：[`playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md)（`You own` + 步骤 + `Reply` 的典型形态）。

## 四个例外

骨架不是普适的，读之前要先认出这四种（22 份中其余 18 份同时具备 `You own` + `Reply`）：

| Playbook | 缺什么 | 为什么 |
|---|---|---|
| `worktree-cleanup` | 无 `You own` | 只给审计与清理步骤，责任写在它的门里而不是开头 |
| `autopilot-stack` | 无 `You own` | 作为 `autopilot-full` 的不自动合并变体，沿用其主体职责声明 |
| `babysit` | 无 `Reply` 段 | 它是循环，交付面写在循环的停止条件里；它**有** `You own` |
| `opening-a-pr` | 两者都没有 | 它不是一个流程，是别的 playbook 步骤里调用的**共享收尾片段** |

`opening-a-pr` 这一条最容易误判：它在 `playbooks/` 里、有自己的文件，但**不由请求直接选择**。凡是"要开 PR 的工作"的最后一步都指向它。

源码：[`playbooks/worktree-cleanup.md`](../../skills/poteto-mode/playbooks/worktree-cleanup.md)、[`playbooks/autopilot-stack.md`](../../skills/poteto-mode/playbooks/autopilot-stack.md)、[`playbooks/babysit.md`](../../skills/poteto-mode/playbooks/babysit.md)、[`playbooks/opening-a-pr.md`](../../skills/poteto-mode/playbooks/opening-a-pr.md)。

## 步骤的语法

一步不是一句话，是四个位置的组合：

1. **动作**：做什么。
2. **可检查条件**：做到什么算过。写成能被检查的形态，不写"想清楚"。
3. **失败出口**：过不了往哪走。`bug-fix` 的复现失败不是"再试一次"，而是"合成触发、收紧条件、加 instrumentation"这类具体动作。
4. **源码位置**：需要时点名读哪个 skill 或 script。

缺第 2 项，步骤就退化成建议；缺第 3 项，执行者会在第一个障碍前停下来问人。

源码：[`playbooks/bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md)、[`playbooks/feature.md`](../../skills/poteto-mode/playbooks/feature.md)（四维 throughput checkpoint 的写法）。

## gate 写在步骤里，不写在结尾

这是读 playbook 时最容易漏的一点。约束不是结尾一句"请谨慎"，而是**步骤内的可检查条件**：

| gate | 可检查条件 | 失败出口 |
|---|---|---|
| Bug fix step 1 | 在 matching surface 上用 control skill 实际复现 | 合成触发、收紧条件、加 instrumentation；只有 control surface 够不到目标时才问人 |
| Bug fix step 2 | 存活的机制有运行时证据 | 继续二分，不猜 |
| Shipping step 1 | 每个 PR 有一个没写这份代码的 verifier 的 `PASS` 或 `PASS+NOTES` | 没有 verdict 或只有 `FAIL` 的 PR 不进入落地序列 |
| Feature step 3 | 四项 throughput checkpoint 都有值或 `n/a: <reason>` | 缺项不能进 fan-out |
| Benchmark | 正式报告有 `benchmark-checklist` 七问的证据 | 只有一次运行就说只有一次 |

读的顺序因此是：先看 `You own` 知道谁负责，再扫步骤里的 gate 知道哪里会停，最后看 `Reply` 知道交付什么形状。**跳过 gate 直接读步骤，会以为这是一份建议清单。**

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)、[`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)。

## 结尾往哪去

22 份里只有 8 份以 `Run Opening a PR` 收尾：`bug-fix`、`feature`、`refactoring`、`perf-issue`、`hillclimb`、`visual-parity`、`authoring-a-skill`，加上 `opening-a-pr` 自己。其余全部以 `Reply` 结束。

剩下 14 份各有各的交付面，所以不能简单归成"只读流程"：

| 类型 | 哪些 | 为什么不走 `Opening a PR` |
|---|---|---|
| 只读或诊断 | `investigation`、`runtime-forensics`、`trace-forensics`、`pause-safely` | 不交付代码改动 |
| 产出是决定 | `prototype` | 用完就丢，不留可交付代码 |
| 产出是测量 | `eval` | 交付的是一次行为对比 |
| 操作已有 PR | `babysit`、`shipping` | PR 已存在，它们负责推进它 |
| 排队或编排 | `autonomous-run`、`autopilot-full`、`autopilot-stack` | 由内部的 owner 阶段各自开 PR |
| 收尾或清理 | `session-pickup`、`worktree-cleanup` | 接手状态、回收磁盘，不产生新改动 |

所以"有没有 PR"在选 playbook 时就已经定了，不是执行到末尾才决定。

源码：[`playbooks/opening-a-pr.md`](../../skills/poteto-mode/playbooks/opening-a-pr.md)、[`playbooks/investigation.md`](../../skills/poteto-mode/playbooks/investigation.md)。

## 读一份 playbook 的顺序

1. **`You own`**：责任钉在谁身上。
2. **gate**：哪几步会停下来，停的条件是什么。
3. **`Reply`**：交付必须包含什么。
4. **步骤正文**：只有前三项对得上当前任务，才值得细读。

反过来的读法（从第一步读到最后一步）会让人以为这是一份操作手册，而它其实是一份**带检查点的承诺**。

源码：[`skills/poteto-mode/playbooks/`](../../skills/poteto-mode/playbooks/)。

## 代价

- **骨架不统一，必须先认例外。** 把 `opening-a-pr` 当成流程去执行，会重复开 PR；把 `babysit` 当完整协议，会找不到交付面。
- **gate 的语言不统一。** 有的写成条件句，有的写成命令句，需要读源码判断哪句是门。
- **步骤长度差异很大。** `worktree-cleanup` 一步就是几百词，`pause-safely` 只有几条；不能按长度判断复杂度。
- **没有格式校验器。** 缺 `You own` 或 `Reply` 不会有脚本报错，只能靠读。

## 关键洞察

1. **`You own` 是责任声明，不是摘要。** 它存在的理由是 agent 默认会让责任在步骤之间扩散。
2. **一步有四个位置，缺一个就退化成建议。** 尤其缺"失败出口"时，执行者会在第一个障碍前停下来问人。
3. **gate 写在步骤里。** 从第一步读到最后一步会误判成操作手册，它其实是带检查点的承诺。
4. **四个例外要先认出来。** 尤其 `opening-a-pr` 是片段，不是流程；`autopilot-stack` 继承自 `autopilot-full`。
