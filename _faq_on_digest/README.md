# pstack FAQ

> **第一次来？** pstack 是一套给 coding agent 的工作流 skill 集：mode 选流程，playbook 约束步骤，principle 提供判断词汇，验证负责收口。完全陌生时，按 [15](./15_is-it-over-engineered/answer.md) → [01](./01_mode-or-single-skill/answer.md) → [05](./05_which-skills-to-install/answer.md) 读，其余等碰到再查；术语见 [CONTEXT.md](../_handbook_for_agent_engineering/CONTEXT.md)。

这里回答"现在该怎么做"、"它值不值得用"的具体问题。要理解系统为什么这样设计，读 [系统导读](../_digest/README.md)；要学 pstack 的概念与用法，读 [agent engineering 手册](../_handbook_for_agent_engineering/README.md)；要确认某个 skill 今天究竟会做什么，回到对应的 [`SKILL.md`](../skills/) 或 [`docs/guide/`](../docs/guide/README.md)。四者分工不同：FAQ 给决策，digest 给模型，手册给用法，源码给当前行为。

要判断它的外部评价、有没有依据、跟同类框架比怎样，读 digest 的 [外部图景](../_digest/landscape/README.md) 一层——那是三个目录里唯一引用 pstack 之外材料的地方。

> 基线：pstack `0.15.25`，2026-10-19。涉及版本、模型 slug 或默认值的答案，都要按当前仓库重新核对。

## 从问题进入

编号即目录号。下表给每个问题的结论和深入方向；"问题的边界"一节只列 `question.md` 入口，不重复结论。

| 编号 | 你的问题 | 结论 | 先读 | 再深入 |
|---|---|---|---|---|
| 01 | 我该用 `/poteto-mode`，还是直接调单个 skill？ | 有顺序用 mode；没顺序用单 skill | [01：mode 还是单 skill](./01_mode-or-single-skill/answer.md) | [mode 与 playbook](../_digest/system/mode-and-playbooks.md) |
| 02 | 只有一个模型、没有子代理，还能用吗？ | 能用；并行改串行，自己补独立性 | [02：单模型、无子代理](./02_single-model-no-subagents/answer.md) | [harness 可移植性](../_digest/system/harness-portability.md) |
| 03 | 24 条 principle 要背下来吗？ | 不用背；触发时读 leaf 并说明它改了什么 | [03：principle 怎么用](./03_do-i-need-to-memorize-principles/answer.md) | [principles 索引](../_digest/principles/README.md) |
| 04 | role line 怎么配，budget 选哪个？ | 先探测 slug；预算 large；角色别全填同一模型 | [04：模型与预算](./04_model-panel-and-budget/answer.md) | [role line](../_digest/system/model-panel.md) |
| 05 | 能只装几个 skill 吗？要装哪些？ | 按能力层装；跑 mode 就要全量 | [05：安装范围](./05_which-skills-to-install/answer.md) | [分发与安装](../_digest/system/distribution.md) |
| 06 | 全自动、自主运行安全吗？怎么审？ | 小授权起步；证据与门不随授权缩水 | [06：自主边界](./06_how-much-autonomy-is-safe/answer.md) | [自主与门](../_digest/system/autonomy-and-gates.md) |
| 07 | 为什么要搞 22 份 playbook？直接让 agent 做不行吗？ | playbook 买的是顺序、可归责和交付面 | [07：为什么要 playbook](./07_why-playbooks-exist/answer.md) | [为什么会有 playbook 这个类别](../_digest/playbooks/why-playbooks.md) |
| 08 | 24 条 principle 背后在思考什么？为什么不写成规则？ | 名字保留判断；写成规则会拿走判断 | [08：为什么要 principle](./08_why-principles-exist/answer.md) | [为什么会有 principle 这个类别](../_digest/principles/why-principles.md) |
| 09 | 测试都绿了、CI 也过了，为什么还不能说完成？ | 绿只证明没弄坏；完成要真实表面与非作者 verdict | [09：什么算完成](./09_when-is-it-actually-done/answer.md) | [验证与 verdict](../_digest/patterns/evidence-first.md) |
| 10 | 碰到岔口，我该问人还是自己扛？ | 先分五类；只有两类要问人 | [10：问还是做](./10_ask-or-decide/answer.md) | [自主与 gate](../_digest/system/autonomy-and-gates.md) |
| 11 | 什么时候该派 subagent，派了跑偏怎么办？ | 四种情况才派；brief 缺字段就别派 | [11：什么时候派](./11_when-to-delegate/answer.md) | [Subagent 与 brief](../_digest/patterns/subagent-topology.md) |
| 12 | 为什么连我怎么写回复都要管？ | 回复是交付面；规则各防一种失真 | [12：文字纪律](./12_why-the-writing-rules/answer.md) | [unslop 与 technical-writing](../_digest/patterns/prose-discipline.md) |
| 13 | 上下文快满了，停下来还是硬撑？ | 先分派；真停用 Pause safely；接手用 Session pickup | [13：上下文与暂停](./13_context-running-out/answer.md) | [`pause-safely`](../skills/poteto-mode/playbooks/pause-safely.md) |
| 14 | 怎么把 pstack 改成适合我们团队的样子？ | 按会不会再发生选路径；一次性别建 skill | [14：改造 pstack](./14_adapting-pstack/answer.md) | [correct、reflect 与验证 skill](../_digest/patterns/correct-reflect-verification.md) |
| 15 | 这套东西是不是太重了？改一行字也要走一遍？ | 按风险缩放；能自己发现、能撤回就别启动 | [15：是不是过度设计](./15_is-it-over-engineered/answer.md) | [反面的声音](../_digest/landscape/critiques.md) |
| 16 | 这些规则是拍脑袋定的，还是有依据？ | 分三层看：结构事实、设计判断、外部证据 | [16：有没有依据](./16_is-there-evidence/answer.md) | [共鸣与分歧](../_digest/landscape/corroboration.md) |
| 17 | 同类框架这么多，为什么要选 pstack？ | 先看返工是做错东西还是不敢合；pstack 只修后者 | [17：为什么不用别的](./17_why-not-another-framework/answer.md) | [同类做法](../_digest/landscape/alternatives.md) |
| 18 | 用 pstack 会把代码、对话或 secret 发到哪里去？ | 本地默认；brief 与 cloud verifier 是外流面 | [18：数据与隐私](./18_data-and-privacy/answer.md) | [harness 可移植性](../_digest/system/harness-portability.md) |
| 19 | 怎么在团队里试点和推广 pstack？ | 先共享约束与验收，再共享流程与授权 | [19：团队试点](./19_team-rollout/answer.md) | [分发与安装](../_digest/system/distribution.md) |

## 阅读路径

**只想马上开始。** 先读 [05](./05_which-skills-to-install/answer.md) 决定装什么，再读 [01](./01_mode-or-single-skill/answer.md) 决定用 mode 还是单 skill。模型配置见 [04](./04_model-panel-and-budget/answer.md)。

**想理解完整系统。** 先读 [系统总览](../_digest/system/README.md)，再读 [mode 与 playbook](../_digest/system/mode-and-playbooks.md) 和 [验证与 verdict](../_digest/patterns/evidence-first.md)。需要落到具体动作时，回到本目录。

**想知道这些设计为什么长成这样。** 先读 [07](./07_why-playbooks-exist/answer.md)（为什么要 23 份流程）和 [08](./08_why-principles-exist/answer.md)（为什么把判断做成名字），再读 [03](./03_do-i-need-to-memorize-principles/answer.md) 看实际怎么用。

**想跑长任务或自主运行。** 从 [06](./06_how-much-autonomy-is-safe/answer.md) 开始，再读 [09](./09_when-is-it-actually-done/answer.md) 与 [`autonomous-run`](../skills/poteto-mode/playbooks/autonomous-run.md)、[`shipping`](../skills/poteto-mode/playbooks/shipping.md)。先确认验证与审计，再谈自动化程度。

**想带团队用。** 先读 [19](./19_team-rollout/answer.md) 的分层，再读 [18](./18_data-and-privacy/answer.md) 确认数据边界，最后用 [06](./06_how-much-autonomy-is-safe/answer.md) 与 [09](./09_when-is-it-actually-done/answer.md) 定授权和验收。

**每天都在撞的四个决定。** 什么算完成 [09](./09_when-is-it-actually-done/answer.md)、要不要问人 [10](./10_ask-or-decide/answer.md)、要不要派 subagent [11](./11_when-to-delegate/answer.md)、上下文满了怎么办 [13](./13_context-running-out/answer.md)。

**想判断它值不值得用。** 先读 [16](./16_is-there-evidence/answer.md) 看依据分几层，再读 [15](./15_is-it-over-engineered/answer.md) 看代价，最后读 [17](./17_why-not-another-framework/answer.md) 确认瓶颈是否在同一层。

**想改 pstack。** 读 [`_digest/MAINTAINING.md`](../_digest/MAINTAINING.md) 和 [`authoring-a-skill`](../skills/poteto-mode/playbooks/authoring-a-skill.md)，再用 [`reflect`](../skills/reflect/SKILL.md) 决定改动是否值得。

## 问题的边界

每个问题都在自己的 `question.md` 里写清前提与不在范围内的事。下面逐条是这些边界的摘要，**以各自的 `question.md` 为准**：

- **01** [用 mode 还是单 skill？](./01_mode-or-single-skill/question.md)：比较一次任务的开场选择，不讨论长任务的编排。
- **02** [单模型、无子代理时的可用性](./02_single-model-no-subagents/question.md)：假设只有一个模型、没有 subagent 工具，不讨论如何获取更多模型。
- **03** [principle 的用法](./03_do-i-need-to-memorize-principles/question.md)：怎么按需调用 24 条 principle；完整正文在各 leaf skill 里，本文不逐条重述。
- **04** [role line 与预算](./04_model-panel-and-budget/question.md)：角色怎么分、预算怎么选，不涉及具体 agent 的任务委派。
- **05** [安装范围与依赖](./05_which-skills-to-install/question.md)：装哪些目录、依赖怎么跟，不涉及模型配置。
- **06** [自主边界与审计](./06_how-much-autonomy-is-safe/question.md)：可以授权到哪一步、事后怎么审，不讨论具体代码质量。
- **07** [为什么要 playbook](./07_why-playbooks-exist/question.md)：讨论这个类别换来什么、什么时候可以不用；不讨论具体选哪一份，也不展开 gate 的写法。
- **08** [为什么要 principle](./08_why-principles-exist/question.md)：讨论"名字而不是规则"这个设计赌注；不讨论要不要背、某次任务用哪条（那是 03）。
- **09** [什么算完成](./09_when-is-it-actually-done/question.md)：讨论哪几样能算证据；不讨论授权到哪一步（那是 06），也不展开每个验证 skill 的步骤。
- **10** [问还是做](./10_ask-or-decide/question.md)：讨论提问之前的五类分类；不讨论长任务的 grant 怎么给（那是 06）。
- **11** [什么时候派 subagent](./11_when-to-delegate/question.md)：讨论派与不派、brief 怎么让成果收得回来；不讨论多天 program 的编排。
- **12** [文字纪律](./12_why-the-writing-rules/question.md)：讨论回复为什么算交付面、规则各防什么；不逐条列写作规则（见 `unslop`）。
- **13** [上下文与暂停](./13_context-running-out/question.md)：讨论分派 / 暂停 / 接管三种情况怎么分；不讨论并行时的隔离。
- **14** [改造 pstack](./14_adapting-pstack/question.md)：讨论四条改造路径怎么选；不讨论安装与模型配置（见 05、04）。
- **15** [是不是过度设计](./15_is-it-over-engineered/question.md)：讨论这套流程该在什么规模上启动、从哪里退出；不讨论授权程度（见 06），也不讨论证据要几层（见 09）。
- **16** [有没有依据](./16_is-there-evidence/question.md)：讨论依据分成哪几层、各自怎样检验；不列举外部材料本身（见 digest 的图景层）。
- **17** [为什么不用别的](./17_why-not-another-framework/question.md)：讨论 spec-first / 访谈式 / evidence-first 三条路线与返工分层；不做逐项功能评测，也不评比具体框架的高下。
- **18** [数据与隐私边界](./18_data-and-privacy/question.md)：讨论数据流出与可控动作；不讨论 harness 的条款、合规认证或保留政策。
- **19** [团队试点](./19_team-rollout/question.md)：讨论小团队从一个人到多人的落地顺序；不讨论采购、合规、培训，也不改 pstack 本身（那是 14）。

## 以后怎样追加问题

1. 用 [`_TEMPLATE.md`](./_TEMPLATE.md) 建 `NN_slug/` 目录，编号递增。
2. `question.md` 写读者真正会问的问题，不是代号。
3. `answer.md` 先给一句可执行结论，再解释条件、例外和下一步。
4. 只有一个维度会让主回答明显变长时，才加补充页。
5. 结论必须与 `README.md`、相关 `SKILL.md` 和相邻 FAQ 一致；涉及版本或模型名时标注基线。
6. 需要图时放 `NN_slug/figures/*.svg`，用相对路径嵌进 `answer.md`；每张图至少被引用一次，路径由 `check_docs.py` 验。
