# pstack 手册：源码映射

这本手册的每一页都必须能落到 pstack 的上游源码（外部实证与正反评价统一链回 `_digested/06_comparisons-and-critiques/`）。写不出源码出处的行为断言一律删除；pstack 不覆盖的能力明确标出边界。

## 核心总纲

| 页面 | 提炼的思想与机制 | 源码与外部对照 |
|---|---|---|
| `01_getting_started/CORE_IDEAS.md` | 7 条核心第一性原理 + 正面继承 / 反面躲避全账本 | `README.md`、`poteto-mode/SKILL.md`、`worker.md`、`shipping.md`、`autopilot-full.md`、`correct`、`no-prose`、`interrogate`、`create-verification-skill`、`_digested/06_comparisons-and-critiques/*` |

## 教程

| 页面 | 讲的 pstack 机制 | 源码 |
|---|---|---|
| `tutorial/00-start-here.md` | prompt 的最多五项；done check；proof | `docs/guide/02-poteto-mode.md#What goes in a prompt` |
| `tutorial/01-choose-entry.md` | mode 与单 skill 的选择；mode 匹配 playbook、步骤进 todo | `skills/poteto-mode/SKILL.md#Playbooks` |
| `tutorial/02-order.md` | 步骤原样复制进 todo；开工前看见路线 | `skills/poteto-mode/SKILL.md#Playbooks` |
| `tutorial/03-shape.md` | 先命名 data shape：输入、输出、失败出口 | `skills/poteto-mode/SKILL.md#Non-negotiables`、`principle-model-the-domain`、`principle-foundational-thinking` |
| `tutorial/04-design.md` | `architect` 两个形状；`prototype`；`arena` | `skills/architect/SKILL.md`、`playbooks/prototype.md`、`skills/arena/SKILL.md` |
| `tutorial/05-slice.md` | `feature` 四个 checkpoint；`multi-phase-plan` 的 one PR = one change | `playbooks/feature.md`、`playbooks/multi-phase-plan.md` |
| `tutorial/06-delegate.md` | subagent 类型、brief、`worker.md`、fresh | `skills/poteto-mode/SKILL.md#Subagents`、`worker.md`、`agents/poteto-agent.md` |
| `tutorial/07-evidence.md` | `tdd`、真实产物、非作者 verdict | `skills/tdd/SKILL.md`、`principle-prove-it-works`、`playbooks/shipping.md` |
| `tutorial/08-land.md` | 连续段、patch-id、`babysit`、Always pause | `playbooks/shipping.md`、`playbooks/babysit.md`、`skills/poteto-mode/SKILL.md#Autonomy` |
| `tutorial/09-learn.md` | `correct`、`reflect`、`automate-me`、一次性工作 | `skills/correct/SKILL.md`、`skills/reflect/SKILL.md`、`skills/automate-me/SKILL.md` |

## 手册

| 单元 | 讲的 pstack 机制 | 源码 |
|---|---|---|
| 1.1–1.5 | 五格 prompt、59/60 手动路由、原样进 todo 与 `n/a`、三把前置工具、正反取舍 | `docs/guide/02-poteto-mode.md`、`skills/poteto-mode/SKILL.md`、`feature.md`、`sharpen`、`reframe`、`in-your-own-words` |
| 2.1–2.5 | named data shape、`architect`、`prototype`、`hillclimb`、`swarm`/`arena`/`interrogate` 三拓扑、四 checkpoint、`multi-phase-plan` | `architect`、`arena`、`swarm`、`interrogate`、`prototype.md`、`hillclimb.md`、`feature.md`、`multi-phase-plan.md` |
| 3.1–3.6 | `worker.md` 反加码契约、fresh 与九行角色、授权边界、`autopilot-full` 分布式容错（副作用探活/副签/三次 rebase 熔断）、pause/pickup | `poteto-mode/SKILL.md`、`worker.md`、`setup-pstack`、`agents/poteto-agent.md`、`autopilot-full.md`、`autopilot-stack.md`、`pause-safely.md`、`session-pickup.md` |
| 4.1–4.6 | `tdd`、四道防线、`create-verification-skill` 与 feature map、`benchmark-checklist` 七问、`shipping` 连续段与 patch-id、`show-me-your-work` | `tdd`、`create-verification-skill`、`maintain-verification-skill`、`benchmark-checklist`、`shipping.md`、`show-me-your-work` |
| 5.1–5.6 | `interrogate` 实跑证伪与 Dropped、`blast-radius`、`no-comments` 与 Comment Sicko、形式验证与 `statechart`、`babysit` 边界墙 | `interrogate`、`blast-radius`、`no-comments`、`agents/comment-sicko.md`、`create-formal-verification-skill`、`maintain-formal-verification-skill`、`statechart`、`babysit.md` |
| 6.1–6.5 | `correct` 短视 Agent 公理与五层升维、`no-prose` 盲测消融与 `eval` 反污染纪律、`reflect`、`automate-me`、团队落地 | `correct`、`no-prose`、`playbooks/eval.md`、`reflect`、`automate-me`、`principle-encode-lessons-in-structure` |
| 7.1–7.3 | 四个定义性取舍、七条外部批评与两条误读拆解、三条路线对照与三道自检题 | `README.md`、`poteto-mode/SKILL.md`、`shipping.md`、`principle-explain-the-number`、`_digested/06_comparisons-and-critiques/*` |

## 硬核附录

| 页面 | 讲的 pstack 机制 | 源码 |
|---|---|---|
| `02_hardcore/audit/source.md` | 计数、调用模型、playbook 骨架、brief、九行角色、跨 Harness 映射、常见失真 | `check_docs.py`、`poteto-mode/SKILL.md`、`worker.md`、`setup-pstack`、`agents/poteto-agent.md` |
| `02_hardcore/audit/checker.md` | 11 道自动检查（含 SVG 门禁）、页面契约、目录结构与渲染核查、计数、新增页面 | `_digested/07_doc-checker/check_docs.py`、`_digested/MAINTAINING.md`、`PLAN.md`、`STYLE.md` |

## 明确不覆盖

- **spec：** pstack 不写 spec（`README.md` 原话 `"the best spec is code"`）。
- **发布 / 灰度 / 回滚 / 发布后监控：** pstack 止步于 verified landing；部署只是 **Always pause** 里的不可逆动作。
- **需求发现 / 组织级合规审批链：** pstack 不提供；第 7 章与 `CORE_IDEAS.md` 明确给出边界与绕行建议。
