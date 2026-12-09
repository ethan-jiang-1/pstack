# pstack 手册：源码映射

这本手册的每一页都必须能落到 pstack 的源码。落不回去的话题，不写；pstack 没有的机制，明确说"不覆盖"，不起新名字。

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
| 1.1 | prompt 的最多五项；done check 与 proof | `docs/guide/02-poteto-mode.md` |
| 1.2 | mode 与单 skill；22 个 playbook 的匹配 | `skills/poteto-mode/SKILL.md#Playbooks` |
| 1.3 | 步骤进 todo；`feature` 的 `n/a: <reason>` | `skills/poteto-mode/SKILL.md#Playbooks`、`playbooks/feature.md` |
| 1.4 | 复述、`sharpen`、`reframe` | `skills/in-your-own-words/SKILL.md`、`skills/sharpen/SKILL.md`、`skills/reframe/SKILL.md` |
| 1.5 | 不写 spec；prompt、plan、kickoff 三处意图 | `README.md#why-are-there-no-planning-skills`、`playbooks/multi-phase-plan.md`、`skills/poteto-mode/worker.md` |
| 2.1 | named data shape；model the domain | `principle-model-the-domain`、`principle-foundational-thinking`、`skills/poteto-mode/SKILL.md#Non-negotiables` |
| 2.2 | `architect`：追系统、两个形状、三条标准 | `skills/architect/SKILL.md` |
| 2.3 | `prototype`；`arena` 的 Frame / Fan out / Cross-judge / Pick / Graft / Verify / Outputs | `playbooks/prototype.md`、`skills/arena/SKILL.md` |
| 2.4 | `feature` 四个 checkpoint；`multi-phase-plan` 的 per-PR 计划、unit/live/perf | `playbooks/feature.md`、`playbooks/multi-phase-plan.md` |
| 3.1 | `poteto-agent` 与 `generalPurpose`；fresh / resume | `skills/poteto-mode/SKILL.md#Subagents`、`agents/poteto-agent.md` |
| 3.2 | brief 五件事；`worker.md` 的 bar 与 PR 形状 | `skills/poteto-mode/worker.md`、`playbooks/opening-a-pr.md` |
| 3.3 | 九行角色、预算、跨厂商 judge、验证模型 | `skills/setup-pstack/SKILL.md`、`skills/arena/SKILL.md` |
| 3.4 | 可逆 / 不可逆 / 产品取舍 / 点名 gate | `skills/poteto-mode/SKILL.md#Autonomy`、`playbooks/autonomous-run.md`、`playbooks/multi-phase-plan.md` |
| 3.5 | 上下文分派；`pause safely`；`session pickup` | `principle-guard-the-context-window`、`playbooks/pause-safely.md`、`playbooks/session-pickup.md` |
| 3.6 | `Autonomous run`、`Autopilot-full`、`Autopilot-stack` | `playbooks/autonomous-run.md`、`playbooks/autopilot-full.md`、`playbooks/autopilot-stack.md` |
| 4.1 | `tdd` 红绿；何时跳过新测试 | `skills/tdd/SKILL.md`、`playbooks/bug-fix.md` |
| 4.2 | 真实产物；`create-verification-skill` / `maintain-verification-skill` | 对应 SKILL.md |
| 4.3 | `benchmark-checklist` 七问；四种结论；`inconclusive` 条件 | `skills/benchmark-checklist/SKILL.md`、`principle-explain-the-number` |
| 4.4 | verdict、`PASS+NOTES`、连续段、patch-id、forge | `playbooks/shipping.md` |
| 4.5 | `show-me-your-work` 的 TSV、transcript 审计、Attention | `skills/show-me-your-work/SKILL.md` |
| 5.1 | `interrogate`：Intent / Findings / Dropped；只留被证实的发现 | `skills/interrogate/SKILL.md` |
| 5.2 | `blast-radius` | `skills/blast-radius/SKILL.md` |
| 5.3 | `no-comments` 与 Comment Sicko | `skills/no-comments/SKILL.md`、`agents/comment-sicko.md` |
| 5.4 | `create-formal-verification-skill` / `maintain-formal-verification-skill`；`statechart` | 对应 SKILL.md |
| 5.5 | `babysit` 的 drive / threads-only / check；冲突 → 线程 → CI；不合并 | `playbooks/babysit.md` |
| 6.1 | `correct` 的四级；证明检查会失败；规则表 | `skills/correct/SKILL.md` |
| 6.2 | `reflect` 的五类；Accepted / Rejected / Backlog；批准门 | `skills/reflect/SKILL.md` |
| 6.3 | `automate-me`；`encode-lessons-in-structure`；`figure-it-out` | 对应 SKILL.md |
| 6.4 | 验证 skill 维护；团队共享约束与验收；试点 | `skills/create-verification-skill/SKILL.md`、`maintain-verification-skill`、`worker.md` |
| 7.1 | 不写 spec；code 是事实源 | `README.md#why-are-there-no-planning-skills`、`docs/guide/02-poteto-mode.md` |
| 7.2 | 单一手动 router；步骤进 todo | `skills/poteto-mode/SKILL.md#Playbooks` |
| 7.3 | 非作者 verdict、patch-id、连续段 | `playbooks/shipping.md` 第 1–3 步 |
| 7.4 | 拥有流程但保留单点：mode、单 skill、`figure-it-out` | `skills/poteto-mode/SKILL.md`、`skills/figure-it-out/SKILL.md` |
| 7.5 | 买什么 / 不买什么 | 7.1–7.4 的源码，加 `_digest/system/harness-portability.md` |
| 7.6 | spec-first / 追问式 / evidence-first 的差别 | `README.md#why-are-there-no-planning-skills`、`_digest/landscape/alternatives.md` |

## 硬核附录

| 页面 | 讲的 pstack 机制 | 源码 |
|---|---|---|
| `hardcore/source.md` | 计数、调用模型、playbook 骨架、brief、角色、harness | `check_docs.py`、`skills/poteto-mode/SKILL.md`、`worker.md`、`setup-pstack`、`agents/poteto-agent.md` |
| `hardcore/checker.md` | 十项检查、页面契约、图、计数、新增页面 | `_digest/tools/check_docs.py`、`_digest/MAINTAINING.md`、`PLAN.md`、`STYLE.md` |

## 明确不覆盖

- **spec**：pstack 不写 spec。`docs/guide/02-poteto-mode.md` 的原话是 "You don't write a spec"；根 `README.md` 说 "the best spec is code"。手册只讲 prompt 五项、`multi-phase-plan` 的计划文件和 kickoff；第 7 章解释为什么不写 spec。
- **发布 / 灰度 / 回滚 / 发布后监控**：pstack 停在 verified landing。部署只是 **Always pause** 里的一个不可逆动作（`skills/poteto-mode/SKILL.md#Autonomy`）。
- **需求发现 / 组织级协作协议**：pstack 不提供；第 7 章给边界。

这些话题如果出现在别的方法里，不要写成 pstack 的能力；手册里只保留一句边界说明。
