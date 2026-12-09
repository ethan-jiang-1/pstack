# 3 委派与自主：subagent、brief、角色、授权、长任务

> **一句话：** 派独立的工作，不派需要中间过程的工作。brief 的第一行是 `worker.md`，bar 是全部 bar；默认 fresh，不 resume。

![一份 brief 的五件事](../../_faq_on_digest/03_how-should-i-run-it/figures/delegation-brief.svg)

## 背后的判断

委派的目的不是"让 agent 多干活"，是把上下文和判断分开：批量阅读、独立切片、并行设计、对抗评审，各自需要不同的上下文。主线程保留目标和判断，子 agent 拿一个能独立执行的 brief。

这个选择买的是：主线程不被大输出撑爆；独立工作可以并行；子 agent 的报告可以被父 agent 复核。它不买的是：自动协调、自动合并、以及"派出去就不用管"。

## 3.1 subagent 类型与默认值

playbook 步骤里直接派的 subagent，默认用 `poteto-agent`。它会先完整读 `poteto-mode` 的 `SKILL.md`（包括 Principles 索引），再开始工作；跳过这一步会漂移。

有两种情况改用 `generalPurpose`：

- 角色行写的是 `inherit-parent` 或 `auto`。这时省略 `model`，用父模型。
- `interrogate` 明确要求 `generalPurpose`。

如果 harness 没有注册 `poteto-agent`，就派一个普通 subagent，prompt 第一行写：`Read <poteto-mode 的绝对路径> in full, including its Principles section, before any work.`

默认值：

- **后台运行。** `run_in_background: true`。
- **agent 模式。** readonly 会剥掉 MCP，不要用。
- **给指针，不内联。** 文件路径、分支、日志位置；大段内容内联等于把上下文又搬回主线程。
- **按角色给模型。** 见 3.3；没有角色行就用 skill 内默认值。

**fresh 是默认。** 修一轮、跟进、重试、下一个队列项，都开一个新 subagent，带上原始 brief、后续指令和上一个 agent 的报告。只有工作依赖它内部的状态（checkout、未提交改动、还在跑的进程）时，才 resume。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Subagents；[`agents/poteto-agent.md`](../../agents/poteto-agent.md)。

## 3.2 brief 与 worker.md

一份够用的 brief 写五件事。它不是固定 schema：源码只要求第一行和 bar，其余按任务写。

1. **第一行：`Read <path>/worker.md before anything else.`** 操作者的规则不会自动到达 subagent。
2. **目标与范围。** 这次做什么，不做什么。
3. **验收。** 什么算完成，要什么证据。
4. **指针。** 文件路径、分支、日志位置。
5. **权限。** 哪些可以直接做，哪些要停。

`worker.md` 的规则对每个 worker 生效，kickoff 只在明确写出时覆盖它。最重要的一条是：**kickoff 里的 bar 就是全部 bar。不要在它上面再加检查、gate、sign-off 或 review round。** 你加一层"再确认一下"，成本会乘上每个 worker。

`worker.md` 还规定了 PR 的形状：PR 打开就是 ready，不是 draft；标题 `type(scope): subject`；正文最多 40 行，`##` 标题按顺序是 `Why`、`What changed`、`Scope`、`Tradeoffs`、`Blast Radius`、`Verification`，空的丢掉；长日志和表格放文件或 PR 评论里，从正文链过去。

源码：[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)；[`skills/poteto-mode/playbooks/opening-a-pr.md`](../../skills/poteto-mode/playbooks/opening-a-pr.md)。

## 3.3 角色、模型与独立性

`setup-pstack` 把九个角色写进设置文件：

| 角色 | 默认模型 |
|---|---|
| `feature, refactoring` | `claude-opus-5-5-xhigh-fast` |
| `bug-fix` | `claude-opus-5-5-xhigh-fast` |
| `perf-issue` | `claude-opus-5-5-xhigh-fast` |
| `hillclimb` | `claude-opus-5-5-xhigh-fast` |
| `judgment and prose` | `claude-opus-5-5-xhigh-fast` |
| `arena runners` | `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh` |
| `arena cross-judge pool` | `claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh` |
| `interrogate reviewers` | `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh` |
| `swarm workers` | `claude-opus-5-5-high-fast` |

预算按角色默认移动：`large` 保持默认，`medium` 降一档，`small` 降两档。等级从低到高是 low、medium、high、xhigh；没有角色能高于 xhigh。`-fast` 只用在 Opus 5.5 上；Fable 5.2 和 Gemini 没有 fast slug。

**跨厂商。** `arena` 的 judge 不能来自父模型的厂商；Fable 算 Claude，取第一个其他厂商的条目。同一家族的模型会犯相似的错，所以独立性是模型层面的要求，不是礼貌。

**验证固定在 `swarm workers` 模型上。** 验证者不该和写代码的人用同一双眼睛。

源码：[`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)；[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Subagents；[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)。

## 3.4 授权：可逆、不可逆、产品取舍

授权规则只有三句：

- 可逆的事，直接做，做完报告。
- 不可逆的写，停下来等：force-push 到共享分支、部署、删数据、给客户发消息。
- 跑一下就能回答的分叉，去跑，不要问人。

| 情况 | 处理 |
|---|---|
| 跑一下就能观察的事实 | 不问，去跑 |
| 可逆的普通工作 | 直接做，做完报告 |
| 产品 / 偏好 / 方向 | 交回 operator；grant 不替它拍板 |
| operator 点名的 gate | 有授权也要等 |
| Always pause 的不可逆写入 | 永远等 |

一句话：**能靠做出来回答的，不属于人；跑不出来的产品取舍，仍然属于人。**

grant 扩大的是"不用问"的范围，不是"替人拍板"的范围。这也解释了为什么 `Autopilot-stack` 只授权构建与验证，落地仍归 operator：落地是不可逆的那一步。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Autonomy；[`skills/poteto-mode/playbooks/autonomous-run.md`](../../skills/poteto-mode/playbooks/autonomous-run.md)；[`skills/poteto-mode/playbooks/multi-phase-plan.md`](../../skills/poteto-mode/playbooks/multi-phase-plan.md)。

## 3.5 上下文、暂停与接手

上下文快满时，第一反应不是停，是把批量工作移出去。主线程留摘要和指针，不留原文。

三种情况要分开：

- **占用太多但还能继续。** 分派。读大 trace、扫几十个文件、一次 fan-out 的规划，都移出去。
- **必须中断。** 用 `Pause safely`。在安全边界停，不启动新工作，未提交的改动做成 `wip:` 提交，恢复说明写在上下文之外。
- **已中断要接上。** 用 Session pickup。先读原轨迹，重建分支、worktree、已落地/未落地、已有决定；diff 已完成与待办；路由到对应 playbook 继续。不要重做已经完成的工作。

"继续"、"去睡觉，继续跑"、"别停"都是**不要暂停**的意思。真想停，说"暂停"或"停在这里"。

源码：[`skills/principle-guard-the-context-window/SKILL.md`](../../skills/principle-guard-the-context-window/SKILL.md)；[`skills/poteto-mode/playbooks/pause-safely.md`](../../skills/poteto-mode/playbooks/pause-safely.md)；[`skills/poteto-mode/playbooks/session-pickup.md`](../../skills/poteto-mode/playbooks/session-pickup.md)。

## 3.6 长任务与 autopilot

放手前确认四件事：

1. 你亲手做过一次，或看 agent 做过一次，知道什么算好。
2. agent 有你本来会用的工具和信号：验证 skill、profiler、日志。
3. 每个阶段都能证明自己的产出，并在不达标时停下来。
4. 你读过几次 transcript，把重复的失败变成了工具、skill 或检查。

`Autonomous run` 是一个任务跑到一个可检查的谓词；谓词不能悄悄放宽。用谓词，不用时长。

`Autopilot-full` 跑一个独立 PR 队列：每个 PR 一个 owner，owner 构建、开 PR、babysit；根上的 swarm（没写这份代码）验证 code-ready head；owner 只合根上验证过的 patch，并在它落地的那个 trunk 上测试。

`Autopilot-stack` 是同一个 run，但不合并：验证并绿在当前 head 就交给 operator，由 operator 落地。只有当 PR 真的建立在另一个 PR 上时才 stack。

授权可以扩大，门不扩大。`Autopilot-stack` 不自动合并；`Autopilot-full` 也只合并有干净 verdict 的 patch，operator 点名的 gate 仍然要等。

源码：[`docs/guide/07-overnight.md`](../../docs/guide/07-overnight.md)；[`skills/poteto-mode/playbooks/autopilot-full.md`](../../skills/poteto-mode/playbooks/autopilot-full.md)；[`skills/poteto-mode/playbooks/autopilot-stack.md`](../../skills/poteto-mode/playbooks/autopilot-stack.md)。

## 代价与边界

### 它不解决什么

- **派出去不等于做完。** 你仍然要复核 diff、证据和总结。
- **brief 可能比任务还长。** 小任务不要派。
- **模型差异不是自动的。** 只有一个模型时，只能串行和干净上下文重跑，不能假装有独立厂商。
- **autopilot 不是无人值守的合并。** 合并仍要干净 verdict；不可逆动作仍要停。
- **resume 有状态成本。** 只在 checkout、未提交改动、运行中的进程值得迁移时才用。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Subagents 与 Autonomy
- [`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)
- [`agents/poteto-agent.md`](../../agents/poteto-agent.md)
- [`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)
- [`docs/guide/07-overnight.md`](../../docs/guide/07-overnight.md)
