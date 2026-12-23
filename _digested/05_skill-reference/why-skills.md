# 为什么会有这么多 Skill：从载体选择、生长法则到写作手艺

## 一句话

pstack 的 60 个 skill（36 个非 principle + 24 个 `principle-*`）**不是坐在白板前规划出来的全家桶**，而是作者把“高级工程师反复撞墙的判断协议”封装成**按需挂载的自然语言函数库**——用脚本拦死机械错误，用 skill 兜住必须靠判断力的重复摩擦，再用“两次法则 + 盲测消融”防止它膨胀成废话墙。

---

## 一、为什么非要用 Skill（而不是 `AGENTS.md`、脚本或临场聊天）？

![为什么选择 Skill 作为工程原语](./figures/why-skill-primitive.svg)

> **读图判断：** 脚本没判断力，`AGENTS.md` 每轮烧常驻税，聊天现敲不可复现——显式 Skill 精准卡在“死脚本”和“废话墙”之间的甜点位。

很多人刚看到 `skills/` 目录时会问：把规则全写进 `AGENTS.md` 不行吗？或者写成脚本不行吗？把四种常见载体放到真实高频工程里压测，很快就能看出各自在哪崩：

1. **全塞 `AGENTS.md` / 全局 rules = 常驻上下文税。** 每轮对话不管你在修一行 typo 还是做并发架构，所有规则全量进窗口。很快膨胀成几百行“废话墙”，模型开始选择性失明——这正是 Poteto 专门写 [`no-prose`](../../skills/no-prose/SKILL.md) 把 root 规则文件按盲测消融砍瘦的原因。
2. **全写成脚本 / Lint = 极硬但没有判断力。** 凡是能静态检查的机械规则（导入边界、类型约束、格式检查），pstack 永远要求优先下沉进代码（[`correct`](../../skills/correct/SKILL.md)）；但脚本写不出“先质疑我的前提”“用三家模型在独立 worktree 里找实跑反例”“把刚才那段黑话用人话重说一遍”。
3. **每次聊天临场现敲 = 人沦为复读机。** 一套严谨纪律（先复述意图、隔离 worktree、异厂商实跑、公开丢弃理由、绝不自动改代码）不可能每次敲 500 字；人一赶时间概括成“帮我仔细 review 一下”，硬约束当场蒸发。
4. **显式 Skill = 按需挂载、有名字、可组合、可 PR 审查且可盲测的自然语言函数。** 更关键的是 pstack 做了反主流的反转：**60 个 skill 里 59 个写死 `disable-model-invocation: true`**——不让模型靠语义黑盒猜，而是由人敲命令或由 `poteto-mode` 的 playbook 在具体步骤里像调函数一样精确点名。

源码：[`skills/no-prose/SKILL.md`](../../skills/no-prose/SKILL.md)、[`skills/correct/SKILL.md`](../../skills/correct/SKILL.md)、[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)。

---

## 二、她为什么会想到这么多 Skill？——“两次法则”与三道反膨胀闸门

![60 个 Skill 的演化与淘汰闭环](./figures/skill-evolution-loop.svg)

> **读图判断：** 60 个 skill 不是囤出来的，是“同一摩擦撞两次才沉淀 + `figure-it-out` 挡一次性垃圾 + `eval`/`no-prose` 定期淘汰”筛出的幸存者。

普通人看到 60 个目录会误以为是“顶层设计出来的方法论大全”。翻开源码里的自述和元 skill，真相恰恰相反——这套体系是从真实工作摩擦里一条一条长出来的，并且刻意装了**三道防膨胀闸门**：

- **生长铁律是“两次法则”，不是“想到就写”。**
  - [`docs/guide/09-make-it-yours.md`](../../docs/guide/09-make-it-yours.md) 开篇直接劝退囤积狂：*"Start smaller than you think. Prompt plainly, watch where agents fail, and add a skill or a check when the same failure shows up twice."*
  - [`automate-me/SKILL.md`](../../skills/automate-me/SKILL.md) 挖历史对话提炼个人 `-mode` 时明文要求跨分片交叉印证（2+ slices 才算信号，单次出现直接丢弃）。
  - [`playbooks/authoring-a-skill.md`](../../skills/poteto-mode/playbooks/authoring-a-skill.md) 也只对 *"A workflow you keep hitting but isn't captured"* 才提议建新 skill。
- **闸门 1（防一次性僵尸 skill）：`figure-it-out`。** 遇到复杂但只做一次的大迁移或长任务，绝不为了它写死一个新 skill，而是调用 [`figure-it-out`](../../skills/figure-it-out/SKILL.md) 现场造一份一次性可审计协议，用完即散。
- **闸门 2（防拿文档替代码兜底）：`correct`。** 同一类低级错误出现两次时，先按“架构 → 类型/lint → 测试 → 文档”阶梯往代码里封死，只有代码实在拦不住的判断类流程才配长成 skill。
- **闸门 3（防越改越烂和僵尸膨胀）：`eval` + `no-prose`。** 任何 skill 改动禁止夹带在业务 PR 里，须按 [Eval playbook](../../skills/poteto-mode/playbooks/eval.md) 跑防观察者效应盲测；存量文档与 skill 还要定期过 `no-prose` 的 A/B/C 三组对照消融，没带来可测提升的直接删。

源码：[`docs/guide/09-make-it-yours.md`](../../docs/guide/09-make-it-yours.md)、[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)、[`skills/automate-me/SKILL.md`](../../skills/automate-me/SKILL.md)、[`skills/poteto-mode/playbooks/authoring-a-skill.md`](../../skills/poteto-mode/playbooks/authoring-a-skill.md)。

---

## 三、这些 Skill 到底帮她做了什么工作？——把高级工程师从“AI 保姆”升维成“总控者”

![36 个非 principle Skill 的六大杠杆与角色升维图](./figures/skill-leverage-map.svg)

> **读图判断：** 没这套 skill 时，工程师在当复读机、保姆和人肉胶水；36 个非 principle skill 按六大杠杆接管了全部重复苦力，把人的脑力只留给最值钱的 10%。

把 36 个非 principle skill 摊开看，每一批都在精准接管一种让资深工程师最烦的日常苦力：

| 杠杆区块 | 数量 | 代表 Skill | 接管了哪类苦力 / 堵住了哪种 AI 失控 |
|---|---|---|---|
| **1. 逼出深问题与说人话** | 9 | `sharpen`、`reframe`、`in-your-own-words`、`bro`、`ketchup`、`poteto-mode`、`poteto-help`、`setup-pstack`、`ketchup-video` | 不再反复追问“行家会怎么做”、不再把 AI 黑话翻译成人话、挂机回来不用翻 200 轮对话补课 |
| **2. 改前摸清地基与爆炸半径** | 5 | `how`、`why`、`teach`、`recall`、`blast-radius` | 拦住 AI 没搞懂上下文就瞎写补丁、拦住修 A 炸 B、帮自己秒重建昨日状态 |
| **3. 把单模型盲点变多模型互殴** | 4 | `architect`、`arena`、`interrogate`、`swarm` | 不再人肉开三个窗口比方案，也不再忍受单模型自我催眠或满屏风格嘴炮评审 |
| **4. 专治 AI 的 Slop 垃圾病** | 6 | `tdd`、`no-comments`、`unslop`、`no-prose`、`technical-writing`、`typescript-best-practices` | 不再人肉删废注释、改长破折号 AI 腔、给膨胀的 `AGENTS.md` 做大扫除 |
| **5. 用真实产物替代口头自证** | 8 | `create/maintain-verification-skill`、`create/maintain-formal-verification-skill`、`statechart`、`benchmark-checklist`、`show-me-your-work`、`figure-it-out` | 把“我测过了”换成可打开看的真实产物、七问性能核查、形式化反例图和可审计 `decisions.tsv` |
| **6. 让昨天的坑明天再也踩不到** | 4 | `correct`、`reflect`、`automate-me`、`make-bot-ui`（场景工具） | 终结在每个 PR 里反复纠正同一错误的循环，把会话教训和个人习惯自动压回仓库与环境 |

同时，它们不是 36 座孤岛，而是**相互复用的小型标准库**：`interrogate` 和 `blast-radius` 直接复用 `arena` 的隔离 worktree 扇出骨架；`teach` 组合 `how` + `why`；`ketchup` 借用 `bro` 的语域；`technical-writing` 叠加 `unslop`；验证与形式验证各成 `create` / `maintain` 双生配对。结果正如 [`README.md`](../../README.md) 开篇所写：先把单个 Agent 做深到敢信任，才谈得上无惧并行（*“if you want to go fast, go deep first”*）。

---

## 四、她是怎么写 Skill 的？质量客观打几分？

![Poteto 写 Skill 的六条手艺与四道客观裂缝](./figures/skill-craft-audit.svg)

> **读图判断：** 写好 skill 极难——pstack 是开源社区 T0 级标杆（极度克制 + 极强反作弊意识），但同样带着跨文件编号耦合与高度依赖顶级模型的真实代价。

统计仓库全部 60 份真实 `SKILL.md`（基线 `0.15.51`），数据本身就很说明问题：
- **36 个非 principle skill**：最短 **7 行**（`bro`、`in-your-own-words`），中位数 **41 行**（`swarm`），平均 **49.7 行**，最长不过 165 行（`poteto-help`）；
- **24 个 `principle-*`**：最短 **9 行**，中位数 **14 行**，最长仅 21 行；
- **重材料严格外置**：60 个目录里只有 7 个带 `references/`、3 个带 `scripts/`。

### 源码反推的 6 条写作手艺（为什么她的 Skill 这么管用）

1. **删到骨头，只留“改变决策”的句子。** [`authoring-a-skill.md`](../../skills/poteto-mode/playbooks/authoring-a-skill.md) 直接写死心法：*"When in doubt, delete. Keep only prose that changes a decision. Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one."* 绝大多数人把 skill 写成 200 行的“教学讲义”，她写成 30 行的**高密度执行协议**。
2. **像调函数一样做“基类 + Diff 覆写”，绝不复制粘贴。** [`interrogate/SKILL.md`](../../skills/interrogate/SKILL.md) 全篇才 31 行，却撑起了一套多模型独立 worktree 实跑证伪系统——因为它直接写 *"Run Phase A steps 3 and 4 and Phase B of the **arena** skill, with four changes... Skip arena Phases C, D, and E"*，零重复抄写，单一事实源。
3. **锁死负面边界与“合法空结果”。** 很多 AI 评审胡编 10 条风格建议，是因为没人告诉它“没找到 bug 是可以交卷的”。`interrogate` 开篇写死 *"Report the findings. Do not apply fixes."* + *"No findings is a valid result."*；`no-prose` 写死早停退出门；`no-comments` 写死“拒两次直接失败”，连熔断路径都提前封死。
4. **用硬公理或极端人设，把模型从 RLHF“老好人默认态”硬拽出来。** 普通人写“请认真检查代码”，她写的是可判真假的行为锚点：`correct` 用一句世界观公理定调（*“假定每个贡献者都是只看当前打开文件、走最短编译路径的短视 Agent”*）；`comment-sicko` 甚至用反派狂笑人设（`Yes... Ha ha ha... Yes!`）把模型不敢删坏注释的软弱惯性彻底打碎；`eval` 严禁考场词防模型演戏。
5. **渐进披露（Progressive Disclosure）。** 大段人设（`comment-sicko.md`）、长案例和脚本一律放进 `references/` 与 `scripts/`，只在跑到那一步才加载，主文件永远干净。
6. **把改 Skill 当改代码一样走盲测实验。** 禁止在业务任务中途顺手修 skill，必须单独开 PR，按 `eval` 盲评（查真实打开了哪些文件，而不听它自述读了没读），不合格当场删。

### 客观质量审计：开源 T0 级标杆，但有 4 道真实裂缝

如果客观打分，pstack 的 skill 工艺处于目前公开工程实践的 **T0 级标杆**——几乎没有常见 prompt 库的咒语水分，反作弊和防偷懒意识极其老辣。但站在维护工程师视角，它绝非完美，存在 **4 道清晰可见的裂缝**：

1. **脆弱的跨 Skill 步骤编号耦合。** 类似 `interrogate` 里 *"Run Phase A steps 3 and 4"* 的自然语言硬引用没有编译器校验；一旦 `arena` 重排步骤号，下游会静默错位。
2. **局部指令密度过载，中小模型极易漏项。** 例如 [`skills/no-comments/SKILL.md`](../../skills/no-comments/SKILL.md) 第 2 步单段无换行连塞十余条强约束判断，人读起来吃力，也高度依赖 Opus 5.5 xhigh 这类强推理模型硬吃密度；换较弱模型很容易跳过中段规则。
3. **刻意省略“为什么”是一把双刃剑。** *"Tell it to do the thing and skip the reason"* 在顶级模型上极省 token 且执行精准，但在弱模型或边缘场景下，缺少理由更容易机械照搬或理解跑偏。
4. **偶发细节微漂移 + 深度 Cursor 基因。** 例如 `bro` 的 description 写 `the last message` 而正文写 `your last message`；尽管本镜像补齐了跨 harness 映射，但像 `poteto-agent`、cloud verifier、automations 等核心爽点仍深深扎根在 Cursor 运行时里。

---

## 代价

- **学习曲线先陡后平。** 看到 36 个非 principle skill 容易产生“我全得学会”的压迫感；其实平时只需记住 `/poteto-mode` 和 `/poteto-help`，其余都是按痛点逐步解锁的按需工具。
- **跨 skill 物理路径与步骤号没有静态编译保护。** 部分安装容易断链，修改基类 skill（如 `arena`）时必须手工核查下游复用者。
- **高密度写法吃模型上限。** 这套 skill 默认跑在顶级推理模型（如 `claude-opus-5-5-xhigh-fast`、跨厂商面板）上；在低成本小模型上直接照搬，收益会明显打折。

## 关键洞察

1. **Skill 的本质是“按需挂载的自然语言函数”，不是把文档换个地方放。** 能写成代码/类型/lint 的一律走 `correct`，只有必须靠判断力且重复出现的摩擦才配成为 skill。
2. **数量多不是因为爱囤，而是高频工作流 + 严厉淘汰共同作用的结果。** 有 `figure-it-out` 挡一次性任务、有 `no-prose` 定期消融删废话，能留在仓库里的 60 个目录都是幸存者。
3. **写好 Skill 最难的不是“写全”，而是“删干净”和“堵住 AI 的偷懒路径”。** 锁死负面边界、承认“无发现也是合法结果”、用基类覆写代替复制、拿盲测验真，才是 pstack 真正拉开差距的手艺。
4. **看这套目录的正确姿势是先看本页抓全局，重炮进单页深读，十几行的小工具直接点开原版 `SKILL.md` 更快。** 全部 36 篇按场景检索见 [技能索引](./README.md)。
