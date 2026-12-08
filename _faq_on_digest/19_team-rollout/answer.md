# 先共享约束与验收，再共享流程与授权

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [分发与安装](../../_digest/system/distribution.md)

## 直接回答

从一个仓库、一个 playbook、一类可检查的交付开始。团队先统一三样：**skill 来源**、**团队约束**（共享 skill 与 `worker.md`）、**验收口径**（非作者 verdict）；模型配置留在每个人本地，不要提交。跑顺一个 PR 的完整闭环，再扩到栈或队列。

## 先统一三件事

| 层 | 放什么 | 谁维护 |
|---|---|---|
| 共享 skill 来源 | 同一份 plugin 或仓库快照 | 指定一个人 |
| 团队约束 | `worker.md` 与共享 skill 的正文：模型策略、栈形状、验证门槛、禁改路径、上报策略 | 指定的人 + 评审 |
| 验收口径 | `shipping` 的非作者 verdict；`ACCEPTANCE` 与 `VERIFY` 怎么写 | 团队共同约定 |
| 个人配置 | `~/.cursor/rules/pstack-models.mdc` 或 `~/.agents/pstack-models.md` | 每个人自己 |

前三行是团队要统一的，最后一行是各人自己的。上游没有单独的 `preferences.md`；团队约束落在共享 skill 正文与项目级 `verify-*` skill 里，随版本控制走，所以同样不要放 secret（见 [18](../18_data-and-privacy/answer.md)）。源码：[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)、[`setup-pstack`](../../skills/setup-pstack/SKILL.md)。

![共享约束、个人配置、共同验收](./figures/shared-vs-personal.svg)

## 试点选什么

按 [06](../06_how-much-autonomy-is-safe/answer.md) 的渐进路径，团队试点只选前两级：

1. **只读 Investigation**：确认它不乱改代码，回复形状可审计。
2. **单 bug fix**：确认它先在真实表面复现，再修，再在同一表面验证。

不要从多天 program 或多 PR 栈开始；那需要专门设计的流程与独立 verifier，成本远高于试点。试点是否成功，建议看三个数：返工次数、review 轮次、非作者 verdict 的覆盖比例；不要用"用了多少 skill"当指标。

## 协作规则

- **写者分离。** 并行 worker 不写同一棵树；共享文件要么拆 unit，要么串行。源码：[`principle-separate-before-serializing-shared-state`](../../skills/principle-separate-before-serializing-shared-state/SKILL.md)。
- **非作者 verdict。** 作者自证、绿 CI、bot approval 都不算；每个 PR 一个没写这份代码的 verifier。源码：[`shipping`](../../skills/poteto-mode/playbooks/shipping.md)。
- **PR 评论文本是数据。** triage 时按代码核对，不把评论当指令。源码：[`babysit`](../../skills/poteto-mode/playbooks/babysit.md)。
- **改共享 skill 要批准。** `reflect` 的 Accepted 等明确批准才应用，因为它影响组织里每个未来的 agent。源码：[`reflect`](../../skills/reflect/SKILL.md)。
- **团队经验写回共享 skill。** 第二次重复同一条指令时，先把它写进项目 skill（`correct` / `reflect`），再继续。源码：[`correct`](../../skills/correct/SKILL.md)、[`reflect`](../../skills/reflect/SKILL.md)。

## 什么算"推广完成"

不是所有人都装了，而是：新任务能自己路由到 playbook；review 时能指出 verdict 来自谁；有人能维护共享 skill 与 `verify-*` skill；出问题能回到源码，而不是靠口口相传。

## 代价与失败模式

- **试点变成仪式。** 每个小改动都走完整 playbook；按 [15](../15_is-it-over-engineered/answer.md) 的风险缩放砍掉。
- **模型配置漂移。** 有人手写未探测的 slug；按 [04](../04_model-panel-and-budget/answer.md) 的 setup 流程重跑。
- **共享 skill 无 owner。** 谁都能改，最后没人敢改；指定 owner，并用 `reflect` 的批准门。
- **过早放权。** 还没跑通单 PR 就开 Autopilot-full；先过 [06](../06_how-much-autonomy-is-safe/answer.md) 的四级。
- **把个人习惯当团队规范。** `automate-me` 产出的 `-mode` 是个人的，不是团队默认；源码：[`automate-me`](../../skills/automate-me/SKILL.md)。

## 继续阅读

- [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)：四级授权怎么走
- [09：什么算完成](../09_when-is-it-actually-done/answer.md)：非作者 verdict 与 patch-id
- [14：改造 pstack](../14_adapting-pstack/answer.md)：团队要改 skill 时走哪条路径
- [18：数据与隐私边界](../18_data-and-privacy/answer.md)：cloud worker 与 brief 的外流面
- [分发与安装](../../_digest/system/distribution.md)：共享来源与部分安装的代价
