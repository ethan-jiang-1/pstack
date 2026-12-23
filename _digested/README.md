# pstack 体系解读

这是对 [pstack](https://github.com/cursor/plugins/tree/main/pstack) 的结构化解读。它不逐句翻译 `SKILL.md`，而是回答四个更大的问题：这套系统怎样组织工作、为什么这样拆 skill、判断与证据在哪里收口，以及每个机制在源码里的位置。另外单设一层 [外部图景](./landscape/README.md)：记录外面的人独立得出了什么结论、在什么地方不同意、还有哪些同类做法——那是本目录唯一引用 pstack 之外材料的地方。

> **一句话理解：** pstack 是一套把"agent 团队"按工程纪律组织起来的协议集。mode 负责选路，playbook 约束流程，principle 提供可点名的判断词汇，role line 与子代理承担并行，证据与验证负责收口。

## 先闻一下它的“味”

光看目录，pstack 容易显得像一本冷冰冰的工程规范。翻开源码才发现，它的脾气很鲜明：**胆子很大、不客气、反套路，但每一步狠招后面都绑着硬约束。**

- **专治 AI 的“老好人病”和废话病。** `comment-sicko` 开场就是 `Yes... Ha ha ha... Yes!`，把坏注释叫“肉”，逼自己删干净；`poteto-mode` 直接写着 `No is an acceptable answer`（反拍马屁）；`unslop` 和 `no-prose` 把长破折号、套话和过不了盲测的文档全当负债砍掉。
- **不满足于你嘴上的浅需求，敢逼 AI 往高处跳。** `sharpen` 逼出顶级专家会多做什么、最原始的一手材料和外部裁判；`reframe` 从你的文件里捞专家词、跨邻域借概念还标出类比哪里断掉；`principle-attack-the-premise` 规定同一个前提失败两次，禁止写第三个补丁，直接开火打前提。
- **敢放手让 AI 通宵干，但骨子里像值班 SRE。** 可逆的事不准问人，遇瓶颈不准降低标准停下（`A plateau is not a stop`），默认机器随时死（`Assume the VM dies`），让几个模型在 `arena` / `interrogate` 里互殴，而写代码的人永远不能给自己发通行证。
- **最绝的反差是又“狂”又“懒”。** 她最爱喊 `Laziness Protocol`（能删不加、能写小脚本绝不手搬砖）；嫌 AI 说话绕就敲 7 行的 `/bro`（“说人话”）；回来敲 `/ketchup`（谐音 catch up，先看图再用百词内说清变了啥）。

想直接看这套性格背后的核心思想，先读 [FAQ：精髓](../_faq_on_digested/06_what-is-the-essence/answer.md) 或 [手册：核心思想与正反取舍](../_handbook_for_agent_engineering/01_getting_started/CORE_IDEAS.md)。

## 五分钟心智模型

大多数工作沿一条主线前进：

```text
请求
  → poteto-mode：读任务，匹配一个 playbook
  → 把 playbook 的步骤逐字复制进 todo list（禁止概括；feature 维度不适用留 `n/a: <reason>`）
  → 步骤内调用 skill（how / why / architect / tdd …）或派 subagent
  → 在真实表面验证（control skill、repro、benchmark checklist）
  → 按 unslop 规则写回复；开 PR 前跑 technical-writing
  → 长任务：show-me-your-work 留下可审计的 decision trail
```

其他入口不会另造一套流程，而是在合适的位置汇入：

- 不知道用哪个 skill：`poteto-help` 回答并给出可以直接发送的 prompt，但不替用户开工。
- 读代码、读历史：`how` 解释运行机制，`why` 追决策动机，`teach` 把两者讲成一段可理解的说明。
- 重建自己的工作上下文：`recall` 重建当前状态；接手别人的在途工作用 Session pickup。`ketchup` 用平实语言补齐这段对话的变化。
- 设计没把握：`architect` 先画形状，`arena` 让多个候选互相竞争，`interrogate` 做多模型对抗评审。
- 环境反复出同一种错：`correct` 先改架构让错误写不出来，再依次用类型、lint、测试、文档，`reflect` 把这次会话的经验写回 skill。

整套系统靠四条原则保持可控：

| 原则 | 解决什么问题 | 去哪里深入 |
|---|---|---|
| **路由边界** | 谁来选流程，mode、playbook 与单点 skill 的职责怎样分开 | [mode 与 playbook](./system/mode-and-playbooks.md) |
| **流程与门** | agent 何时可以从理解进入行动，何时必须停下补证据 | [自主与门](./system/autonomy-and-gates.md) |
| **委派与模型** | 什么时候值得派 subagent，怎样用模型差异换判断质量 | [role line](./system/model-panel.md) |
| **证据与收口** | 怎样算"做完了"，回复、PR 与 decision trail 各自留下什么 | [验证与 verdict](./patterns/evidence-first.md) |

完整图景见 [系统总览](./system/README.md)。不知道该找哪个 skill 时，直接看 [技能索引](./skills/README.md)。

## 选择阅读深度

### 只用五分钟

读 [系统总览](./system/README.md)。它把分发、路由、流程、词汇、委派与证据放在同一张地图上。

### 用二十分钟建立结构

1. [系统总览](./system/README.md)：先知道各层分别负责什么。
2. [机制总览](./patterns/README.md)：按 pstack 机制查 playbook、验证、委派与环境。
3. [技能索引](./skills/README.md)：按手头情境找到具体入口。

### 想知道它站不站得住

读 [外部图景](./landscape/README.md)。它按"赌注"组织：每个设计选择配一条外部印证和一道裂缝，再给同类的其他做法和成立得住的批评。这一层不解释 pstack（那在 `system/`），只回答"凭什么信"。

### 深入设计原理

`system/` 回答"系统由哪些部分组成、每部分的范围和代价是什么"，`patterns/` 回答"这个机制为什么这样设计、具体怎样运作"。同一张表只在前者或后者之一维护，另一处只留索引。

先看部件：

1. [mode 与 playbook](./system/mode-and-playbooks.md)：请求怎样变成一条有步骤、有门的执行协议。
2. [调用模型](./system/invocation-model.md)：为什么几乎全部 skill 都只能由人触发。
3. [SKILL.md 结构解剖](./system/skill-anatomy.md)：frontmatter、正文、reference 与 harness 映射怎样落盘。
4. [role line](./system/model-panel.md)：角色、预算、模型家族与降级规则。
5. [分发与安装](./system/distribution.md)：插件、skills CLI 与部分安装的代价。
6. [harness 可移植性](./system/harness-portability.md)：Cursor 专用写法怎样映射到其他 agent。

再看机制：

- [为什么会有 playbook 这个类别](./playbooks/why-playbooks.md)：为什么瓶颈是顺序而不是能力，反概括步骤锁与 `figure-it-out` 各解决什么。
- [验证与 verdict](./patterns/evidence-first.md)：为什么测试绿了不等于完成。
- [Subagent 与 brief](./patterns/subagent-topology.md)：为什么派发要有固定字段。
- [模型角色](./patterns/model-diversity.md)：多模型在哪里提供独立信号。

## 按问题找入口

| 你想理解什么 | 先读 | 再读 |
|---|---|---|
| 这套系统整体怎样运转？ | [系统总览](./system/README.md) | [mode 与 playbook](./system/mode-and-playbooks.md) |
| 我现在该用哪个 skill 或 playbook？ | [技能索引](./skills/README.md) | [playbook 索引](./playbooks/README.md) |
| 为什么几乎每个 skill 都要手动触发？ | [调用模型](./system/invocation-model.md) | [FAQ：方法与执行](../_faq_on_digested/03_how-should-i-run-it/answer.md) |
| 24 条 principle 到底怎么用？ | [principles 索引](./principles/README.md) | [为什么会有 principle 这个类别](./principles/why-principles.md) |
| 多模型是不是必需的？ | [role line](./system/model-panel.md) | [模型角色](./patterns/model-diversity.md) |
| 怎样防止 agent 跳过复现或过早宣布完成？ | [验证与 verdict](./patterns/evidence-first.md) | [自主与门](./system/autonomy-and-gates.md) |
| 什么时候值得派 subagent？ | [Subagent 与 brief](./patterns/subagent-topology.md) | [子代理调用模型](./system/invocation-model.md) |
| 换到 Claude Code / Codex / Pi 还能用吗？ | [harness 可移植性](./system/harness-portability.md) | [FAQ：方法与执行](../_faq_on_digested/03_how-should-i-run-it/answer.md) |
| 这套设计有没有外部依据、别人怎么看？ | [共鸣与分歧](./landscape/corroboration.md) | [外部图景](./landscape/README.md) |
| 同类框架这么多，差别在哪？ | [同类做法](./landscape/alternatives.md) | [FAQ：复利与边界](../_faq_on_digested/05_when-should-i-stop/answer.md) |
| 它是不是太重了？ | [反面的声音](./landscape/critiques.md) | [FAQ：复利与边界](../_faq_on_digested/05_when-should-i-stop/answer.md) |
| 上游更新后，这些解读怎么跟上？ | [Change Log](./_change_log/README.md) | [维护约定](./MAINTAINING.md) |

## 目录边界

```text
_digested/
├── system/          系统级机制 + figures/（3 张系统图）
├── principles/      24 条原则索引与原理解读 + figures/（2 张原则图）
├── playbooks/       22 份 playbook 索引与解剖 + figures/（2 张流程图）
├── skills/          36 个非 principle skill 的单页解读
├── patterns/        按机制组织的深度解释页 + figures/（4 张机制图）
├── landscape/       外部图景（唯一引用外部来源）+ figures/（2 张对照图）
├── tools/           检查脚本（11 道自动门禁，含 SVG 校验）
└── _change_log/     上游同步记录与本地审订随记
```

### 全目录 13 张图解速查（每张图都放在对应子目录 `figures/` 旁）

| 归属子目录 | 图解 | 对应正文 |
|---|---|---|
| `system/figures/` | [`system-overview.svg`](./system/figures/system-overview.svg) · [`mode-routing.svg`](./system/figures/mode-routing.svg) · [`ask-classification.svg`](./system/figures/ask-classification.svg) | [系统总览](./system/README.md) · [mode 与 playbook](./system/mode-and-playbooks.md) · [Autonomy 与 gate](./system/autonomy-and-gates.md) |
| `patterns/figures/` | [`model-panel.svg`](./patterns/figures/model-panel.svg) · [`evidence-funnel.svg`](./patterns/figures/evidence-funnel.svg) · [`delegate-decision.svg`](./patterns/figures/delegate-decision.svg) · [`environment-ladder.svg`](./patterns/figures/environment-ladder.svg) | [模型角色](./patterns/model-diversity.md) · [验证与 verdict](./patterns/evidence-first.md) · [Subagent 与 kickoff](./patterns/subagent-topology.md) · [环境反熵增](./patterns/correct-reflect-verification.md) |
| `playbooks/figures/` | [`skill-vs-playbook.svg`](./playbooks/figures/skill-vs-playbook.svg) · [`playbook-anatomy.svg`](./playbooks/figures/playbook-anatomy.svg) | [为什么会有 playbook](./playbooks/why-playbooks.md) · [playbook 解剖](./playbooks/anatomy.md) |
| `principles/figures/` | [`name-compression.svg`](./principles/figures/name-compression.svg) · [`principle-lifecycle.svg`](./principles/figures/principle-lifecycle.svg) | [为什么会有 principle](./principles/why-principles.md) |
| `landscape/figures/` | [`landscape-bets.svg`](./landscape/figures/landscape-bets.svg) · [`router-philosophies.svg`](./landscape/figures/router-philosophies.svg) | [共鸣与分歧](./landscape/corroboration.md) · [同类做法](./landscape/alternatives.md) |

`_digested` 是解释层，不是行为的单一事实来源。当前行为以仓库中的 `skills/**/SKILL.md` 与 `skills/poteto-mode/playbooks/` 为准；解读与源码冲突时，应修正解读。历史变化只记录在 [`_change_log`](./_change_log/README.md)，当前页尽量保持无时间依赖。

## 与 `docs/guide/` 的分工

pstack 自带的 `docs/guide/` 是**操作教程**：英文，面向"今天要跑一遍"的使用者，按 setup → mode → understand → design → build → verify → overnight，再到 principles → make it yours → recipes and pitfalls 的顺序走。

本目录是**结构与设计解读**：中文，面向想理解"为什么这样拆、代价是什么、每个机制在源码里的位置"的读者。两者会引用同一批 skill，但不互相复制：guide 教流程，digest 解释机制。

姊妹目录：

- [`_faq_on_digested/`](../_faq_on_digested/README.md)：操作者的判断与动作，从承诺到证据。
- [`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md)：以 pstack 为样本的 Agent Engineering 手册（严格双轨：`01_getting_started/` 领人入门 + `02_hardcore/` 硬核深潜）。

历史变化只在本目录的 [`_change_log/`](./_change_log/README.md) 里，不另设目录。
