# 因为"绿"证明的是你没弄坏，不是它能用

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [验证与 verdict](../../_digest/patterns/evidence-first.md)

## 直接回答

测试和 CI 证明的是**既有断言仍然成立**，不是**这件事在真实使用里成立**。这两件事之间有真实的距离：没人写过的路径、被 mock 掉的外部调用、只在测试环境成立的时序，都不会因为绿而消失。

pstack 的要求可以压成一句：**每个"做完了"都要有落在真实表面上的证据，并且这个证据由没写这份代码的人给出。**

## 四种证据，各自证明不同的事

| 证据 | 证明什么 | 不证明什么 |
|---|---|---|
| `tdd` 的 red-green | 这条行为有检查，且检查真的会失败 | 检查写的是用户会感知的行为 |
| `prove-it-works` 的真实产物 | 这条路径在真实表面上跑通了 | 其他路径没坏 |
| `benchmark-checklist` 的七问 | 这个数字可信，且说明它测的是什么 | 这个数字值得优化 |
| `shipping` 的 verdict | 一个没写这代码的人独立跑过 | 部署后不会出问题 |

四种不能互相替代，因为**各自堵的是不同的漏洞**。只有 red-green，会写出测内部实现的假测试；只有真实产物，会漏掉相邻路径；只有性能数字，会优化一个根本不重要的指标。

源码：[`skills/principle-prove-it-works/SKILL.md`](../../skills/principle-prove-it-works/SKILL.md)、[`skills/benchmark-checklist/SKILL.md`](../../skills/benchmark-checklist/SKILL.md)。

![四种证据各堵一个洞](../../_digest/figures/evidence-funnel.svg)

## 为什么必须是非作者

`shipping` 的原文很直接：**只有没写这份代码的 agent 给出的 verdict 才算数，因为作者检查的是自己想建的东西。**

这句话点出一个结构性偏差：作者知道自己的意图，所以看代码时会自动补上意图；验证就变成了"确认我实现了我想要的"。非作者没有这个补全能力，他只能看"跑起来是不是真的对"。

同理，绿 CI 和 bot 的 approve 都不是 verdict：**它们没有像用户那样把功能跑一遍**。

源码：[`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md) 第 1 步。

## 落地时还要多两道

就算每个 PR 都有一条 verdict，落地仍然有两道：

1. **连续段。** 默认只落地从最低未合并 PR 开始、连续通过的那一段。遇到第一个没有 `PASS` 或 `PASS+NOTES` 的就停。
2. **patch-id 校验。** verdict 记的是某个 head SHA；rebase 之后 SHA 变了，verdict 不再覆盖当前代码，要重新验证。

这两道堵的是"栈中间有一个没验证"和"验证过的东西在验证之后又变了"。

源码：[`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md) 第 2–3 步。

## 那 decision trail 又是什么

`show-me-your-work` 要求长任务留下一份可审计的记录：每一步做了什么、依据是什么、跳过了什么。交回之前还要一个**不同模型家族**的 subagent 读这份记录和 transcript，指出人应该注意什么。

它和 verdict 的分工：verdict 管"这次改动对不对"，decision trail 管"这次运行有没有偷偷跳过什么"。

源码：[`skills/show-me-your-work/SKILL.md`](../../skills/show-me-your-work/SKILL.md)。

## 什么时候可以松一点

证据按风险缩放，不是一律拉满：

- **纯文档改动**：真实产物就是渲染出来的页面，不需要 verifier 跑一遍产品。
- **单条便宜命令就能验证的单元**：worker 自己跑、贴收据即可，不必派专用 verifier——`orchestrate` 明确说"整个产物只是重跑一条命令"的 verifier 是仪式。
- **可逆的小改动**：跑通即可，不必补 benchmark。

反过来，**不可逆、跨用户路径、或者数字要发给别人**的，证据要拉满。

源码：[`playbooks/orchestrate.md#verification`](../../skills/poteto-mode/playbooks/orchestrate.md)。

## 代价

- **慢。** 每个 PR 一个独立 verifier，栈越长成本越高。
- **会显得不信任人。** "你写的代码要别人验"对资深工程师是冒犯。
- **verdict 依赖真能跑起来的环境。** 环境起不来时它会给 `verifier-blocked`，那不叫通过。
- **decision trail 是自述。** 所以才有 transcript 审计和跨模型复查——单靠自述不能证明自述为真。

## 继续阅读

- [验证与 verdict](../../_digest/patterns/evidence-first.md)：五个装置为什么这样分工
- [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)：授权到哪一步、事后怎么审
- [当前行为的源码：`shipping`](../../skills/poteto-mode/playbooks/shipping.md)
- [当前行为的源码：`show-me-your-work`](../../skills/show-me-your-work/SKILL.md)
