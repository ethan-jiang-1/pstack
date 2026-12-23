# Playbook

22 份步骤协议（基线：pstack `0.15.51`，由 [`07_doc-checker/check_docs.py`](../07_doc-checker/check_docs.py) 对 `skills/poteto-mode/playbooks/` 现算）。这一页只做**跳转**，深度内容在本目录另外两页：

| 想知道 | 读 |
|---|---|
| pstack 为什么会冒出 playbook 这个类别？背后的设计洞察是什么？ | [为什么会有 playbook 这个类别](./why-playbooks.md) |
| 一份 playbook 长什么样、该按什么顺序读、有哪些例外？ | [一份 playbook 的解剖](./anatomy.md) |

> 不要从这里直接"挑一个跑"。playbook 由 `poteto-mode` 匹配；这一页是给已经知道要做什么、但想确认边界的人看的。

## 按处境找

问的不是"我在做哪个方向"，而是"**什么证据一旦拿到，这件事就算完了**"。

| 你现在的处境 | Playbook | 源码 |
|---|---|---|
| 只读问题，交付一个带引用的答案 | Investigation | [`investigation.md`](../../skills/poteto-mode/playbooks/investigation.md) |
| 有可复现的缺陷 | Bug fix | [`bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md) |
| 有测得的变慢 | Perf issue | [`perf-issue.md`](../../skills/poteto-mode/playbooks/perf-issue.md) |
| 一个指标要持续逼近目标 | Hillclimb | [`hillclimb.md`](../../skills/poteto-mode/playbooks/hillclimb.md) |
| 只有活体症状，没有捕获 | Runtime forensics | [`runtime-forensics.md`](../../skills/poteto-mode/playbooks/runtime-forensics.md) |
| 只有捕获的 profile / trace / heap | Trace forensics | [`trace-forensics.md`](../../skills/poteto-mode/playbooks/trace-forensics.md) |
| 新行为或行为变化 | Feature | [`feature.md`](../../skills/poteto-mode/playbooks/feature.md) |
| 行为不变，只改结构 | Refactoring | [`refactoring.md`](../../skills/poteto-mode/playbooks/refactoring.md) |
| 一个设计选择需要先看见才能定 | Prototype | [`prototype.md`](../../skills/poteto-mode/playbooks/prototype.md) |
| 两套实现要像素一致 | Visual parity | [`visual-parity.md`](../../skills/poteto-mode/playbooks/visual-parity.md) |
| 改 skill / prompt，要测行为变化 | Eval | [`eval.md`](../../skills/poteto-mode/playbooks/eval.md) |
| 写或改 `SKILL.md` | Authoring or modifying a skill | [`authoring-a-skill.md`](../../skills/poteto-mode/playbooks/authoring-a-skill.md) |
| PR 要推到可合并 | Babysit | [`babysit.md`](../../skills/poteto-mode/playbooks/babysit.md) |
| 栈已绿，要落地 | Shipping | [`shipping.md`](../../skills/poteto-mode/playbooks/shipping.md) |
| 一个任务跑到可检查的谓词 | Autonomous run | [`autonomous-run.md`](../../skills/poteto-mode/playbooks/autonomous-run.md) |
| 一批独立 PR 全自动落地 | Autopilot-full | [`autopilot-full.md`](../../skills/poteto-mode/playbooks/autopilot-full.md) |
| 一批改动要形成待人工落地的栈 | Autopilot-stack | [`autopilot-stack.md`](../../skills/poteto-mode/playbooks/autopilot-stack.md) |
| 接管别人未完成的工作 | Session pickup | [`session-pickup.md`](../../skills/poteto-mode/playbooks/session-pickup.md) |
| 要干净地暂停 | Pause safely | [`pause-safely.md`](../../skills/poteto-mode/playbooks/pause-safely.md) |
| 跨阶段或跨 PR | Multi-phase plan | [`multi-phase-plan.md`](../../skills/poteto-mode/playbooks/multi-phase-plan.md) |
| 回收磁盘 | Worktree and simulator cleanup | [`worktree-cleanup.md`](../../skills/poteto-mode/playbooks/worktree-cleanup.md) |
| 需要开 PR 的工作的收尾 | Opening a PR | [`opening-a-pr.md`](../../skills/poteto-mode/playbooks/opening-a-pr.md) |
| 没有更窄的 playbook 可用 | `figure-it-out`（skill，不是 playbook） | [`figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md) |

## 容易混的几对

这几组必须读描述才能分对，选错会在流程中段才暴露。

- **`babysit` vs `shipping`。** Babysit 推到可合并就停，不合并；Shipping 从可合并处开始，验证并落地。
- **`autopilot-full` vs `autopilot-stack`。** 前者自己合并，后者只交出栈、落地归 operator。
- **`perf-issue` vs `hillclimb`。** 区别是循环还是单次，不是指标类型。
- **`runtime-forensics` vs `trace-forensics`。** 区别是能不能在活体上注入 instrumentation，不是症状种类。
- **`investigation` vs `bug-fix`。** 前者交付带引用的答案，后者交付运行时证据加修复。
- **`feature` vs `prototype`。** 形状还没定就先做探针；`prototype` 的产出是决定，用完就丢。
- **`session-pickup` vs `recall`。** 前者接别人的在途工作，后者只重建自己的上下文。
- **`eval` vs 凭感觉。** 改了 skill 或 prompt 想知道是否真的改变行为，只有 `eval` 有盲法。

## 本目录图解 ↔ 对应阅读页

| 图解 | 讲什么 | 对应正文 |
|---|---|---|
| [`figures/skill-vs-playbook.svg`](./figures/skill-vs-playbook.svg) | 60 个能力 vs 22 份流程：瓶颈在顺序不在能力 | [为什么会有 playbook 这个类别](./why-playbooks.md) |
| [`figures/playbook-anatomy.svg`](./figures/playbook-anatomy.svg) | 一份 playbook 的三段骨架与四个例外 | [一份 playbook 的解剖](./anatomy.md) |

## 边界

骨架的四个例外（`worktree-cleanup` 与 `autopilot-stack` 无 `You own`、`babysit` 无 `Reply`、`opening-a-pr` 是片段）与"哪些流程最后开 PR"，只在 [一份 playbook 的解剖](./anatomy.md) 维护。

- **playbook 依赖 `poteto-mode` 的上下文。** 单独读能懂步骤，但"逐字复制进 todo"、"按角色选模型"、"回复按 unslop"写在 `poteto-mode` 里。

源码：[`skills/poteto-mode/SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks)、[`playbooks/`](../../skills/poteto-mode/playbooks/)。
