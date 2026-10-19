# pstack FAQ

这里回答"现在该怎么做"的具体问题。要理解系统为什么这样设计，读 [系统导读](../_digest/README.md)；要学 pstack 的概念与用法，读 [agent engineering 手册](../_handbook_for_agent_engineering/README.md)；要确认某个 skill 今天究竟会做什么，回到对应的 [`SKILL.md`](../skills/) 或 [`docs/guide/`](../docs/guide/README.md)。四者分工不同：FAQ 给决策，digest 给模型，手册给用法，源码给当前行为。

> 基线：pstack `0.15.25`，2026-10-19。涉及版本、模型 slug 或默认值的答案，都要按当前仓库重新核对。

## 从问题进入

编号即目录号。下表给每个问题的结论和深入方向；"问题的边界"一节只列 `question.md` 入口，不重复结论。

| 编号 | 你的问题 | 先读 | 再深入 |
|---|---|---|---|
| 01 | 我该用 `/poteto-mode`，还是直接调单个 skill？ | [01：mode 还是单 skill](./01_mode-or-single-skill/answer.md) | [mode 与 playbook](../_digest/system/mode-and-playbooks.md) |
| 02 | 只有一个模型、没有子代理，还能用吗？ | [02：单模型、无子代理](./02_single-model-no-subagents/answer.md) | [harness 可移植性](../_digest/system/harness-portability.md) |
| 03 | 24 条 principle 要背下来吗？ | [03：principle 怎么用](./03_do-i-need-to-memorize-principles/answer.md) | [principles 索引](../_digest/principles/README.md) |
| 04 | role line 怎么配，budget 选哪个？ | [04：模型与预算](./04_model-panel-and-budget/answer.md) | [role line](../_digest/system/model-panel.md) |
| 05 | 能只装几个 skill 吗？要装哪些？ | [05：安装范围](./05_which-skills-to-install/answer.md) | [分发与安装](../_digest/system/distribution.md) |
| 06 | 全自动、自主运行安全吗？怎么审？ | [06：自主边界](./06_how-much-autonomy-is-safe/answer.md) | [自主与门](../_digest/system/autonomy-and-gates.md) |

## 阅读路径

**只想马上开始。** 先读 [05](./05_which-skills-to-install/answer.md) 决定装什么，再读 [01](./01_mode-or-single-skill/answer.md) 决定用 mode 还是单 skill。模型配置见 [04](./04_model-panel-and-budget/answer.md)。

**想理解完整系统。** 先读 [系统总览](../_digest/system/README.md)，再读 [mode 与 playbook](../_digest/system/mode-and-playbooks.md) 和 [验证与 verdict](../_digest/patterns/evidence-first.md)。需要落到具体动作时，回到本目录。

**想跑长任务或自主运行。** 从 [06](./06_how-much-autonomy-is-safe/answer.md) 开始，再读 [`orchestrate`](../skills/poteto-mode/playbooks/orchestrate.md) 与 [`shipping`](../skills/poteto-mode/playbooks/shipping.md)。先确认验证与审计，再谈自动化程度。

**想改 pstack。** 读 [`_digest/MAINTAINING.md`](../_digest/MAINTAINING.md) 和 [`authoring-a-skill`](../skills/poteto-mode/playbooks/authoring-a-skill.md)，再用 [`reflect`](../skills/reflect/SKILL.md) 决定改动是否值得。

## 问题的边界

每个问题都在自己的 `question.md` 里写清前提与不在范围内的事。下面逐条是这些边界的摘要，**以各自的 `question.md` 为准**：

- **01** [用 mode 还是单 skill？](./01_mode-or-single-skill/question.md)：比较一次任务的开场选择，不讨论长任务的编排。
- **02** [单模型、无子代理时的可用性](./02_single-model-no-subagents/question.md)：假设只有一个模型、没有 subagent 工具，不讨论如何获取更多模型。
- **03** [principle 的用法](./03_do-i-need-to-memorize-principles/question.md)：怎么按需调用 24 条 principle；完整正文在各 leaf skill 里，本文不逐条重述。
- **04** [role line 与预算](./04_model-panel-and-budget/question.md)：角色怎么分、预算怎么选，不涉及具体 agent 的任务委派。
- **05** [安装范围与依赖](./05_which-skills-to-install/question.md)：装哪些目录、依赖怎么跟，不涉及模型配置。
- **06** [自主边界与审计](./06_how-much-autonomy-is-safe/question.md)：可以授权到哪一步、事后怎么审，不讨论具体代码质量。

## 以后怎样追加问题

1. 用 [`_TEMPLATE.md`](./_TEMPLATE.md) 建 `NN_slug/` 目录，编号递增。
2. `question.md` 写读者真正会问的问题，不是代号。
3. `answer.md` 先给一句可执行结论，再解释条件、例外和下一步。
4. 只有一个维度会让主回答明显变长时，才加补充页。
5. 结论必须与 `README.md`、相关 `SKILL.md` 和相邻 FAQ 一致；涉及版本或模型名时标注基线。
