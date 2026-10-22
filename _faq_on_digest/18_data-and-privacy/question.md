# 用 pstack 会把代码、对话或 secret 发到哪里去？

> [FAQ 首页](../README.md) · [直接回答](./answer.md)

## 问题要解决什么

pstack 会把工作派给 subagent；`orchestrate` 默认用 cloud worker，`shipping` 的独立 verifier 也是 Cursor cloud agent；`recall`、`reflect`、`session-pickup` 会读 transcript，`show-me-your-work` 会写 decision log。团队采用前需要知道：哪些数据留在本地，哪些会离开这台机器，哪些是自己在 brief 里放进去的。

这个问题讨论**数据流出边界**与可控动作。它不讨论某个 harness 的服务条款、合规认证或数据保留政策——那由 harness 提供方决定，pstack 不替它作答。

## 不在本问题范围内

- 模型怎么配、skill 怎么装：见 [04](../04_model-panel-and-budget/answer.md)、[05](../05_which-skills-to-install/answer.md)。
- 授权到哪一步、事后怎么审：见 [06](../06_how-much-autonomy-is-safe/answer.md)。
- 团队怎么试点：见 [19](../19_team-rollout/answer.md)。
