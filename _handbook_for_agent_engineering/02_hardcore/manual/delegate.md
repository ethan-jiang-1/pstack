# 3 委派与容错自主：无状态 Fresh、反加码纪律与分布式长跑

> 硬核手册 · 第 3 章 ｜ 上一章：[第 2 章：设计、拓扑与切片](./design.md) ｜ 下一章：[第 4 章：验证、证据与落地](./verify.md) ｜ 入门对应：[教程 06（把工作交出去）](../../01_getting_started/tutorial/06-delegate.md)

> **一句话：** 把子 Agent 当作随时会挂、上下文会腐化的无状态执行节点——默认 fresh 不 resume，`kickoff` 里的 bar 就是全部 bar，长跑任务靠副作用探活与 Root 副签守住门禁。

![一份 brief 的五件事](../../../_faq_on_digested/03_how-should-i-run-it/figures/delegation-brief.svg)

## 背后的判断

大多数多 Agent 教程把委派想象成“招几个长期在线的员工互相聊天”。pstack 的实践判断恰恰相反：

1. **上下文是稀缺资源，长对话会腐化判断。** 主线程只保留目标、决策和摘要，大文件、trace 和批量扫描全部移出去（`principle-guard-the-context-window`）；每一轮修复或重试默认开干净的 **fresh subagent**，避免带着前几轮的失败包袱越修越偏。
2. **多级委派天然会“层层加码”。** 如果每个子 Agent 都自作主张多加一道审查、多问人一次、多开一个 check，成本会乘上每个 worker。所以 `worker.md` 直接用硬约束封死加码冲动。
3. **长跑任务必须按分布式容错系统设计。** 跑几小时甚至过夜的 Agent 一定会遇到 VM 挂掉、进程假死、trunk 漂移和利益冲突（想让 PR 变绿的 Owner 有动机放宽检查）。`autopilot-full` 针对这四件事各给了明确的工程原语。

## 3.1 `worker.md` 与 `kickoff`：反加码的委派契约

派给 subagent 的 `kickoff` 不是繁琐的九字段表单，只需写清五件事：

1. **第一行死规定：`Read <path>/worker.md before anything else.`** 因为操作者的规则藏在斜杠触发的 skill 里，不会自动继承给子 Agent。
2. **目标与范围：** 做什么、不做什么。
3. **验收（bar）：** 什么算完成，要什么可复查证据。
4. **指针（不内联）：** 文件路径、分支、日志位置，防止把大段载荷搬回主线程。
5. **权限边界：** 哪些可直接做，哪些必须停。

[`worker.md`](../../../skills/poteto-mode/worker.md) 里藏着三条极锋利的工程纪律：

- **效忠对象清晰：** *“You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff.”*
- **bar 就是全部 bar：** *“The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it.”*（没写 bar 时，默认不劣于 base 且过自身测试。）
- **只为真实故障阻塞 + 不打断人：** 仅在当前 head 跑出失败或用户会撞到的 bug 时阻塞（base 既有问题一行带过）；永远不向人弹提问工具，可逆选择自己做完说明，只在不可逆写入前停下。
- **PR 统一形状：** 打开即 ready（不开 draft），标题 `type(scope): subject`，正文 ≤ 40 行，固定六节顺序 `Why` / `What changed` / `Scope` / `Tradeoffs` / `Blast Radius` / `Verification`（空节丢弃），长日志放文件或 PR 评论链过去。

源码：[`skills/poteto-mode/worker.md`](../../../skills/poteto-mode/worker.md)；[`skills/poteto-mode/playbooks/opening-a-pr.md`](../../../skills/poteto-mode/playbooks/opening-a-pr.md)。

## 3.2 Subagent 类型、Fresh 默认与九行角色模型

- **类型：** playbook 步骤直接派发默认用 `poteto-agent`（先完整读 `poteto-mode/SKILL.md` 及 Principles 索引，防漂移）。角色行设为 `inherit-parent` / `auto`，或调用 `interrogate` / `swarm` / `how` 时，改用 `generalPurpose`。无注册自定义 subagent 的 harness，在普通 subagent 首行写：`Read <poteto-mode 绝对路径> in full, including its Principles section, before any work.`
- **默认参数：** `run_in_background: true`、agent 模式（不用 readonly，否则剥掉 MCP）、传路径指针而非内联全文。
- **Fresh 是默认，Resume 是例外：** 修一轮、跟进、重试、下一队列项一律开新 subagent，传入整合后的原始 kickoff + 后续指令 + 上一轮报告与分支。**只有依赖昂贵本地状态（checkout、未提交改动、运行中进程）时才 resume。**

`setup-pstack` 将九个角色映射到模型与预算（`large` 保持默认，`medium` 降一档，`small` 降两档；等级 `low < medium < high < xhigh`，无角色高于 `xhigh`）：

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

两条模型铁律：**① 跨厂商隔离**——`arena` judge 不能来自父模型厂商（Fable 算 Claude，自动选异厂商项）；**② Fable 5.2 节制触发**——面板之外仅在用户点名，或同一 brief 连续两次 Opus 5.5 xhigh 均未过检时才启用（单纯“难”不够格）。验证固定走 `swarm workers` 模型。

源码：[`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Subagents；[`skills/setup-pstack/SKILL.md`](../../../skills/setup-pstack/SKILL.md)；[`agents/poteto-agent.md`](../../../agents/poteto-agent.md)。

## 3.3 授权边界：可逆直接做，不可逆永停，产品取舍归人

| 情况 | 处理方式 |
|---|---|
| 跑一下就能观察的技术分叉 | 不问人，去跑（`prototype`） |
| 可逆的常规工程与外部动作 | 直接做，做完报告（`principle-never-block-on-the-human`） |
| 产品 / 偏好 / 方向取舍 | 交回 operator；自主授权不替人拍板 |
| operator 点名的 gate | 即使有自主授权也必须停下等 |
| **Always pause** 不可逆写入 | 永远等：force-push 共享分支、部署、删数据、发客户消息 |

另外还有一条反拍马屁规则（`No is an acceptable answer`）：被问到是否加 scope 或评估方案时，可以也应该直接拒绝或指出“不值当”，坦诚优先于顺从。

源码：[`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Autonomy；[`skills/principle-never-block-on-the-human/SKILL.md`](../../../skills/principle-never-block-on-the-human/SKILL.md)。

## 3.4 `autopilot-full`：把长周期 Agent 当作不可靠分布式节点

这是 pstack 最硬核、也最容易被低估的工程模块——它把多 PR 无人值守交付拆成了清晰的**监督层（Root）vs 执行层（Owners）vs 裁判层（Swarm）**：

![Autopilot-full 分布式容错架构](./figures/autopilot-fault-tolerance.svg)

> **读图判断：** 别把 AI 当听话助手，把它当随时会猝死的分布式节点——探活只看新 push 和账本副作用，不听自白。

五个值得直接抄走的分布式系统设计：

1. **假定 VM 随时崩溃（Assume the VM dies）：** 每个 PR 一个并行 Owner（一律直接从 trunk 拉分支，**绝不互相 stack**）。启动不久即 push 并向 Root 的持久存储写入只追加决策流，每完成一个单元就先 push 再做下一个；`--force-with-lease` 必须钉死在自己上次推送的 SHA 上，若发现未知 push 立刻停机上报。
2. **只按副作用探测假死，不信状态文本：** Root 启动 `/loop 1h` 审计循环，每次 tick 从 trunk 重读协议（防漂移），向下穿透探测每个子 Agent——判断假死只看**副作用**（报错、无法起新轮、超过同类任务 `stuck-after` 时长仍无新 push 或新 trail 写入），绝不轻信“正在努力工作”的自述摘要；确认假死后**立刻派新节点替换**，不等旧节点慢慢停。
3. **利益冲突隔离与 Root 副签（Countersign）：** 任何放宽门禁的动作（调高预算、加白名单），Owner 无权自批（*“because the owner is the one who wants green”*）——必须先由独立 verifier 证明合理性，再由 Root 给出新鲜副签；被禁用或软失败的检查一律强制移除，绝不绕过 forge 原生审批。
4. **合前防活锁与三次 rebase 熔断：** 临合并前拉取 trunk，仅当冲突、改动同一文件、改动调用方/依赖或改动 CI 规则时才 rebase；双改 lockfile 时只要在合并结果上 `frozen install` 通过且相关包解析一致就免 rebase；**若 trunk 迫使同一个 PR 在 merge prep 之后进入第三次 rebase，直接熔断上报 Root 统一排期**，防止无休止重跑 CI。
5. **收尾急停与分级验证：** 收到 operator 停令立即广播 zero-writes 急停；全量 swarm 只在 `deslop` + `no-comments` 定稿后的 code-ready head 跑一次，rebase/小修降为单 verifier，纯措辞改动零重验。若你不想自动合并，改用 **`Autopilot-stack`**——走完同一套验证闭环，停在 merge-ready 交给人按合并键。

源码：[`skills/poteto-mode/playbooks/autopilot-full.md`](../../../skills/poteto-mode/playbooks/autopilot-full.md)；[`skills/poteto-mode/playbooks/autopilot-stack.md`](../../../skills/poteto-mode/playbooks/autopilot-stack.md)；[`docs/guide/07-overnight.md`](../../../docs/guide/07-overnight.md)。

## 3.5 上下文管理、干净暂停与中途接管

- **上下文将满但还能跑：** 优先把大载荷分派出去，主线程留指针与摘要。
- **必须暂停（`Pause safely`）：** 在原子步骤边界停下，取消嵌套 subagent，不启动新工作，未提交改动打 `wip:` 提交，在上下文之外写恢复说明；未推过的分支不主动推。
- **接管他人半成品（`Session pickup`）：** 先读原 transcript 重建分支、worktree、已落地/未落地状态和已有决定，diff 待办后再路由到对应 playbook，不重做已完成工作（`recall` 只重建你自己的近期上下文，不接他人半成品）。

源码：[`skills/poteto-mode/playbooks/pause-safely.md`](../../../skills/poteto-mode/playbooks/pause-safely.md)；[`skills/poteto-mode/playbooks/session-pickup.md`](../../../skills/poteto-mode/playbooks/session-pickup.md)。

## 3.6 正面继承与反面躲避

- **正面继承 ✓：** 默认开 fresh subagent 防上下文腐化；在 worker 协议里写死“bar 就是全部 bar”；长跑任务用“副作用探活 + 只追加轨迹 + 放宽门禁必经副签 + 三次 rebase 熔断”管理不可靠执行节点。
- **反面躲避 ⚠：**
  1. **别过早开 `autopilot-full`：** 源码 `07-overnight.md` 明确设了四道前提——亲手跑通过、验证基建齐全、每阶段可停线、读过多次 transcript 并把重复失败编码进环境。四缺一就开过夜无人值守，等于批量生产失控 PR。
  2. **算清并发 Token 账：** 多 Owner + Swarm + Root 定时循环非常烧钱；小团队先用单 Owner + `Autopilot-stack`（不自动合）。
  3. **别替小活写 brief：** brief 比任务还长时直接自己做。

## 代价与边界

### 它不解决什么

- **派出去不等于不用负责。** 主线程依然拥有每个 subagent 的工作，必须审 diff 并自己写总结。
- **单模型无法伪装跨厂商独立性。** 环境只有一个模型家族时，只能靠干净上下文串行复查，不能假装具备异厂商信号。
- **Harness 差异真实存在。** `autopilot-full` 依赖 Cursor cloud agent 与 `/loop`；在其他 harness 上需降级为本地 worktree + 定时脚本轮询（见 [附录 A.7](../audit/source.md#a7-harness-映射)）。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Subagents 与 Autonomy
- [`skills/poteto-mode/worker.md`](../../../skills/poteto-mode/worker.md)
- [`agents/poteto-agent.md`](../../../agents/poteto-agent.md)
- [`skills/setup-pstack/SKILL.md`](../../../skills/setup-pstack/SKILL.md)
- [`skills/poteto-mode/playbooks/autopilot-full.md`](../../../skills/poteto-mode/playbooks/autopilot-full.md)、[`autopilot-stack.md`](../../../skills/poteto-mode/playbooks/autopilot-stack.md)
- [`docs/guide/07-overnight.md`](../../../docs/guide/07-overnight.md)
