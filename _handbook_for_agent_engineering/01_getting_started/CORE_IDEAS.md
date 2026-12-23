# 核心思想与正反取舍：从 pstack 抽象出的 Agent Engineering 骨架

> **一句话：** pstack 真正要解决的不是“如何让 AI 写得更快”，而是**“如何敢合并你不逐行审的 PR”**。把它剥离出 Cursor 和 60 个 skill 的外壳，留下的是一套关于**信任隔离、确定性路由、实跑证伪、反散文升维和分布式容错**的工程方法论——同时带着同样鲜明的代价、盲区与营销泡沫，正面直接继承，反面明确绕开。

![pstack 信任架构全景](./figures/trust-architecture.svg)

> **读图判断：** 整张图真正值钱的是中间那堵红墙：`NO SELF`——生产平面和裁判平面物理隔开，绝不许写代码的人给自己发绿灯。

---

## 一、先看清它在解决什么问题

绝大多数 AI 编程工具在优化**生产侧吞吐**（更快的补全、更长的上下文、更多的并行窗口）。pstack 的起点完全相反：README 开篇直接写明 *“i don't want to ship like a team of twenty slop artists… if you want to go fast, go deep first.”*

只要把注意力从“生成代码”转到“**能不能信任一次落地**”，整套系统的设计立刻收束成一条底层公理：

> **把判断权从执行者手里拿走一部分，交给一个不会替它说话的东西。**

不靠作者自证，不靠模型猜路由，不靠提示词乞求记忆，不靠嘴炮评审——凡是能用物理隔离、真实运行、补丁指纹、编译报错和盲测消融锁死的，绝不留给概率。

---

## 二、七条最鲜明的核心思想（剥离工具外壳仍成立）

### 1. 瓶颈重构：验证才是长杆，并行只是验证过关后的副产品

Poteto 在长文里借 Andy Grove 的早餐工厂指出：验证才是软件开发的限制步骤（limiting step）。吐司和咖啡再快，蛋熟不了，早餐还是端不上桌。如果单个 Agent 都还没深到你能信任，开十个并行窗口只会把十倍未经验证的 slop 堆到你的 review 队列里。

- **源码落点：**
  - [`create-verification-skill`](../../skills/create-verification-skill/SKILL.md) 把“像真实用户一样启动、检查、驱动、留证、清理”做成项目级基础设施 `verify-<app>`，并要求**交付前自己跑通一遍且清理不得吞掉证据**；
  - `feature map` 把每个用户可见功能的到达路径与坑点物化成仓库记忆；
  - [`principle-prove-it-works`](../../skills/principle-prove-it-works/SKILL.md) 把“完成”锚定在你能打开看的真实产物，而非“测试绿了”或“我检查过了”。
- **可迁移法则：** 先为一个仓库建好可脚本化驱动真实表面的验证基建，再谈多 Agent 并行。验证工具本身的杠杆，远大于任何提示词技巧。

### 2. 确定性路由反转：放弃“语义自动发现”，显式前门 + 逐字步骤锁

业界主流都在教大家“把 skill description 写清楚，让模型自己挑”。pstack 反其道而行：**60 个 skill 里 59 个写死 `disable-model-invocation: true`**，唯一允许模型从自然语言加载的只有装配置用的 `setup-pstack`。全部多步路由收拢进唯一手动入口 `/poteto-mode`，匹配到 22 份 playbook 之一后，把步骤**逐字复制**进 todo。

- **为什么反常识却有效：** 外部可复现实验（ThinhDA 跨 3 个模型 × 10 次对照，见 [共鸣与分歧](../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-1让一个人来选路别让模型猜)）直接证伪了自动发现——哪怕把两个 skill 的 description 互换，模型依然每次都选错；改用显式 router 后每次都选对。而“原样进 todo”堵的是另一个洞：模型最常见的偷工减料是把 5 步门禁概括成“修一下并验证”，顺手蒸发掉复现和同表面核查。
- **源码落点：** [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Playbooks、`feature.md` 第 3–4 步（不适用项保留写 `n/a: <reason>`，且明文 `no skip-with-reason escape`）。
- **可迁移法则：** 对顺序敏感、跳过一步就会出事故的工作流，别把路由权交给概率匹配；压成单一显式入口 + 外化步骤清单，同时保留单点退出通道。

### 3. 生产权与裁判权物理隔离：作者永远不能给自己发通行证

作者检查的是“我想建的东西”，不是“实际建出来的东西”。同家族模型也会共享盲点（学术侧 EMNLP 2025 已量化 LLM 自评偏好；生产侧 Cognition 也独立收敛到“单写者 + 干净上下文审查者”，见 [共鸣与分歧](../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-4作者不能给自己发通行证)）。

- **源码落点：**
  - [`shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)：每个 PR 必须由**没写这份代码**的 verifier 驱动真实表面给出 `PASS` / `PASS+NOTES` / `FAIL`；作者自证、绿 CI、bot approval 全部不算；
  - [`arena`](../../skills/arena/SKILL.md) 与 [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md)：judge 与轨迹复查强制切到**不同厂商**模型（Fable 归入 Claude 家族，父会话是 Claude 时自动切 Gemini）；
  - [`autopilot-full.md`](../../skills/poteto-mode/playbooks/autopilot-full.md)：Root 层只拥有 verdict 绝不写 PR；Owner 若想放宽门禁（调高预算/加白名单），必须先由独立 verifier 举证，再经 Root 副签（countersign），*“because the owner is the one who wants green”*。
- **可迁移法则：** 把“写代码”和“判通过”拆成两个隔离上下文甚至两个不同模型家族；绝不让想拿绿灯的那个角色自己批放宽门槛。

### 4. 实跑证伪与补丁指纹：用运行失败和 `git patch-id` 替代嘴炮

pstack 对一切没有可执行证据的口头论证保持极高敌意，把审查、影响面分析、性能报告和栈合并全部落到硬数据上：

- **证伪式评审（[`interrogate`](../../skills/interrogate/SKILL.md)）：** 多模型对手在各自独立 worktree 里试图打破改动，**每一条发现必须附真实失败命令与输出**；主流程重跑验真才进 `Findings`，所有风格/命名/未运行的推测全进 `Dropped`（同时公开 `Dropped` 列表，让人可推翻过滤）。
- **单事实爆破半径（[`blast-radius`](../../skills/blast-radius/SKILL.md)）：** 不交“可能影响 A/B/C”的风险清单，而是锁定决定改动安全的那个承重事实，跑代码证明。
- **补丁指纹状态机（[`shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)）：** verdict 绑定的是 `git patch-id`（补丁内容），而非易变的 commit SHA；rebase 后对比 patch-id 决定旧 verdict 是否存活，再配合“底部连续验证段”自底向上逐个落地，堵死 stacked PR 夹带未验底座的漏洞。
- **数据追问（[`benchmark-checklist`](../../skills/benchmark-checklist/SKILL.md) + [`principle-explain-the-number`](../../skills/principle-explain-the-number/SKILL.md)）：** 性能数字先过七问——答不出“为什么不是两倍”（limiter）、没按生产调优、违背 Amdahl 上限或没确认工作真发生在计时区间内，一律判 `inconclusive`。
- **形式验证民主化（[`create-formal-verification-skill`](../../skills/create-formal-verification-skill/SKILL.md) + [`statechart`](../../skills/statechart/SKILL.md)）：** 专打测试几乎摸不到的竞态/乱序/重试不变量（先在故意破坏的代码上见过失败），再用 `/statechart` 把 TLA+/Lean4 反例翻译成 Mermaid 和人话，让 Owner 不用学形式语言也能审。

### 5. 反散文与约束升维：假定贡献者是短视 Agent，把教训编码进结构，用消融砍文档

全仓库最具洞察力的一句工程公理写在 [`skills/correct/SKILL.md`](../../skills/correct/SKILL.md) 开头：

> *“Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.”*

基于这条公理，pstack 建立了一套双向的**反熵增机制**：

- **向上升维（[`correct`](../../skills/correct/SKILL.md) + [`principle-encode-lessons-in-structure`](../../skills/principle-encode-lessons-in-structure/SKILL.md)）：** 同一错误出现两次，按 **架构 → 类型 → Lint/CI → 行为测试 → 文档** 从高到低在能生效的最高层修复，且每条新检查必须在真实历史错误上红过。文档排在最末，因为“跳过文档不会有任何东西失败”。
- **向下消融（[`no-prose`](../../skills/no-prose/SKILL.md) + [`eval.md`](../../skills/poteto-mode/playbooks/eval.md)）：** 把 Agent 面向的 Markdown 当**负债**而非资产。先删重述代码的废话、把可机械化规则转成检查并彻底删掉对应散文；对幸存文档跑 **Condition A（全量）vs B（仅领域）vs C（极简零 skill）盲测消融**——禁用 `eval`/`judge`/`rubric` 等考场泄题词、互换 A/B 顺序消位置偏置、查原始 transcript 确认文件真的被打开、按 intention-to-treat 统计全量结果。**跑不赢预注册门槛的文档/skill 直接删除，绝不合理化保留。**
- **上游自证：** Desty 通读 90 个上游 commit 发现，随模型变强，pstack 不断删除“怎么做”的可推导步骤，而“谁来裁决、对哪份代码生效”的硬约束一字未动。

### 6. 不可靠分布式节点思维：Fresh 优先、零私加门禁、按副作用探活

多数人把子 Agent 当作“长对话助手”不断 resume；pstack 把它当作**随时会崩溃、上下文会污染的无状态执行节点**：

- **默认 Fresh，不默认 Resume（[`poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) Subagents）：** 修一轮、跟进、重试都开干净 subagent（带整合后的原始 brief + 新指令 + 上一轮报告与分支），只在需要保留本地 checkout、未提交改动或运行中进程时才 resume。
- **反加码纪律（[`worker.md`](../../skills/poteto-mode/worker.md)）：** 第一句宣告立场——*“You are working for the operator… not the agent that wrote your kickoff.”* 紧接着立死规矩：**kickoff 里的 bar 就是全部 bar，严禁在它之上私自加 check、gate、sign-off 或 review round**，防止多级委派把流程成本指数级放大。
- **容错运行时（[`autopilot-full.md`](../../skills/poteto-mode/playbooks/autopilot-full.md) + [`show-me-your-work`](../../skills/show-me-your-work/SKILL.md)）：** 显式写明 *“Assume the VM dies”*——早开 PR、早推分支、用只追加的 `decisions.tsv`（交接写 `phase=start` 标明区间，错误只追加覆盖绝不篡改历史）；Root 每小时 `/loop 1h` 重读 trunk 协议，**只按副作用（新 push / 新 trail 行）判断假死，绝不轻信状态文本**，超时立刻替换；并设“第三次被迫 rebase 即熔断交由 Root 排期”防活锁机制。

### 7. 可审计的判断词汇层：品味不是贴墙标语，引用必须付代价

24 条 [`principle-*`](../../skills/) 看起来像工程常识清单，但 pstack 靠两条硬约束把它们变成了可审计的工程原语：

1. **反记忆按需加载：** 路由索引只放一句话触发条件，应用时必须完整读取 leaf `SKILL.md`；
2. **强制引用义务：** 回复里点名某条 principle 时，必须写清**它改变了哪一个具体决定**，且只许引用本轮真正读过的原则。

这把原本藏在脑子里的“代码品味”，转化成了事后可复核、可反驳的决策依据。

### 附：为什么它读起来“胆大又好玩”——打破模型默认习惯的五种推力

如果只看机制骨架，pstack 容易显得很严肃。其实它在社区里出圈，还有一个很容易感受到的“味”：**作者敢把 AI 逼出舒适区，专门对着大模型最常见的五种毛病下狠手。**

| AI 的常见毛病 | pstack 怎么反着逼它 | 为什么有效（源码落点） |
|---|---|---|
| **老好人、爱圆场、替烂代码辩解** | 反拍马屁（`No is an acceptable answer`）；派发疯的 `comment-sicko`（开场 `Yes... Ha ha ha... Yes!`），把坏注释叫“肉”、长辩解叫“供词” | 夸张人设打断模型的客气先验，再靠短白名单当唯一缰绳，把“解释绕路”逼成 `MUST KILL` 重构（[`agents/comment-sicko.md`](../../agents/comment-sicko.md)、[`poteto-mode`](../../skills/poteto-mode/SKILL.md)） |
| **顺着浅需求交差，爱看二手摘要** | `/sharpen` 停下来逼出四问（行家多做什么、最原始的一手材料、具体方法工具、**双方之外**的裁判）再改写 prompt；`/reframe` 跨邻域借词并写出类比断裂处、验真每个链接 | 同一个模型拿到浅问法和深问法，发挥差一个量级；“更深不是更大”同时拦住需求膨胀（[`sharpen`](../../skills/sharpen/SKILL.md)、[`reframe`](../../skills/reframe/SKILL.md)） |
| **同一个错前提连打补丁、第一反应锁死平庸方案** | `attack-the-premise` 规定同前提失败两次就禁止写第三个补丁，直接测前提；`/arena` 开多模型打擂台、异厂商打分、嫁接败者绝招 | 逼模型跳出局部最优和锚定效应，用对比和反证替代“再试一次”（[`principle-attack-the-premise`](../../skills/principle-attack-the-premise/SKILL.md)、[`arena`](../../skills/arena/SKILL.md)） |
| **动不动问人、遇瓶颈就想降标准收工** | `never-block-on-the-human` 规定可逆的事直接做完再汇报；`autonomous-run` 写死 `A plateau is not a stop`（卡瓶颈不准停、不准放松验收） | 把人类注意力留给不可逆操作和产品偏好，用冷酷的退出谓词逼长任务穿过去（[`autonomous-run`](../../skills/poteto-mode/playbooks/autonomous-run.md)） |
| **写废话、端着说话、爱加抽象层** | 一边逼高强度，一边喊 `Laziness Protocol`（能删不加）和 `build-the-lever`（先造工具）；7 行的 `/bro` 喊“说人话”，`/ketchup` 先给图再百词内报变化 | **“狂”和“懒”是互补的**：高标准靠工具、并行和实证扛，不靠堆代码和堆文字扛（[`bro`](../../skills/bro/SKILL.md)、[`ketchup`](../../skills/ketchup/SKILL.md)、[`principle-laziness-protocol`](../../skills/principle-laziness-protocol/SKILL.md)） |

用一句话概括这股味：**她不是靠温柔鼓励哄 AI 干活，也不是靠写三千字作文求 AI 听话，而是用鲜明的角色立场、对抗和硬底线，把 AI 从“听话的实习生”逼成“敢说真话、能自证的工程师”。**

---

## 三、正反面全账本：正面继承什么，反面躲避什么

pstack 在开源社区引发了剧烈分化——赞它的人（Theo、Flavio Copes、kayvane）夸的是“改动小、有证据、可 review”，质疑它的人（Matt Pocock、Rob Shocks、HN、V2EX、Cursor 论坛）打中的几乎全都是**真实代价和边界裂缝**。

![ROI 适用边界四象限与正反面取舍账本](./figures/inherit-vs-avoid.svg)

> **读图判断：** 右上绿框是主战场，右下红框是纯亏本——改一行文案上全套 `/poteto-mode`，就像开坦克去楼下买葱。

### 正面继承（无论你用 Cursor、Claude Code、Codex 还是自建 Agent，都值得立刻带走）

| # | 继承资产 | 核心收益 | 对应机制 / 章节 |
|---|---|---|---|
| 1 | **显式路由 + 步骤锁** | 消除语义盲猜选错路与模型概括偷步 | `poteto-mode`、playbook 进 todo → [第 1 章](../02_hardcore/manual/intent.md) |
| 2 | **验证做成仓库级基建** | 让 Agent 和非工程师都能一键复现与留证 | `create-verification-skill`、`feature map` → [第 4 章](../02_hardcore/manual/verify.md) |
| 3 | **作者与裁判物理分离** | 对冲 LLM 自评偏差与“只测自己想建的”盲区 | 非作者 verdict、异厂商 judge/轨迹审 → [第 4 章](../02_hardcore/manual/verify.md) / [第 5 章](../02_hardcore/manual/review.md) |
| 4 | **实跑证伪 + 补丁指纹** | 消灭嘴炮 review，安全落地 stacked PR | `interrogate`、`blast-radius`、`git patch-id` → [第 4 章](../02_hardcore/manual/verify.md) / [第 5 章](../02_hardcore/manual/review.md) |
| 5 | **约束升维 + 盲测消融删文档** | 让仓库越改越稳，同时清理失效提示词负债 | `correct`、`no-prose`、`eval` → [第 6 章](../02_hardcore/manual/environment.md) |
| 6 | **无状态 Fresh + 副作用探活 + 零私加 bar** | 控制上下文腐化与长任务假死、防成本失控 | `worker.md`、`autopilot-full`、`decisions.tsv` → [第 3 章](../02_hardcore/manual/delegate.md) |
| 7 | **先问限制因素的数据纪律** | 拦截一切伪优化、未调优对比与宣传泡沫 | `benchmark-checklist`、`explain-the-number` → [第 4 章](../02_hardcore/manual/verify.md) |
| 8 | **带引用义务的判断词汇** | 把隐性架构品味变成可复查的决策锚点 | 24 条 `principle-*` → [第 2 章](../02_hardcore/manual/design.md) / [第 6 章](../02_hardcore/manual/environment.md) |

### 反面躲避（社区实测与源码已暴露的真实陷阱，必须主动绕开）

| # | 反面陷阱 | 真实表现与来源 | 怎么躲 |
|---|---|---|---|
| 1 | **静默失效 + 固定上下文税** | 忘了敲 `/poteto-mode` 零报错直接裸奔；巨大 router 文件开工前就吃掉一截上下文（ThinhDA 实验） | 重要项目用粘性模式或工具级 hook；小任务走单 skill，不背整套 router |
| 2 | **过度设计与三笔隐性成本** | Rob Shocks 实测同任务慢一倍（1h vs 30m，换多抓 3 条假声明）；真实成本 = **token 钱包 + 前置验证基建时间 + 心智注意力**。作者自承“在 token 不用算钱的实验室工作，不适合所有人照搬” | 按风险缩放：小、可逆、单文件改动**绝不上完整 mode**；先算三笔账再决定严谨度 |
| 3 | **“2,500 PR/月、不看代码”叙事泡沫** | 自报未审计，口径从 1,000 → 2,000 → 2,500，大量是维护性改动；作者本人澄清是 **post-merge 看 trunk** 而非完全不看代码 | 拿 pstack 自己的 `explain-the-number` 反审宣传数字——学它的机制，别拿 2,500 当 KPI |
| 4 | **Feature Map / 文档腐化债** | Matt Pocock 直击要害：验证文档与 feature map 一旦过时，会系统性误导 Agent 走错路 | 把 `maintain-verification-skill` 纳入日常维护或 CI 门禁；宁可少写，绝不留失修的地图 |
| 5 | **单模型“伪独立性”漏洞** | `shipping` 只要求 verifier 没写代码，不强制跨厂商；全流程单模型时，同族共享盲点（Hashnode 最锋利的追问） | 高危变更不要只信同家族 verifier，叠加跨厂商 `interrogate` 或人工抽检 |
| 6 | **需求前段真空 & 高危不可逆真空** | “the best spec is code” 只治“不敢合”，不治“做错需求”；对金融、医疗等不可回滚、需事前审批链的领域无答案 | 需求不清先走 `grill-me` / SpecKit / OpenSpec；强合规领域保留事前审批与合规工件 |
| 7 | **Harness 强绑定与移植折损** | 原生依赖 Cursor cloud agent、粘性 mode、`/loop` 与 `cursor-team-kit`（`deslop`/`control-ui`/`control-cli`）；第三方移植多停留在旧版本 | 跨平台使用时只搬**模式与协议**，用本地 worktree + Playwright/tmux 替换 Cursor 专有工具（见 [附录 A.7](../02_hardcore/audit/source.md#a7-harness-映射)） |
| 8 | **盲目照搬他人 setup & 流程黑盒** | HN 批评“我要 agent 懂我不是懂 poteto”；Matt Pocock 警告框架接管流程后“流程本身的 bug 很难修”；Theo 反对盲抄配置 | 遵循“每个厨师有自己的刀”：先裸跑观察自己的重复失败，只固化踩过两次的坑，用 `automate-me` / fork 长出自己的最小入口 |

---

## 四、带走一套“最小可落地的继承清单”

如果你今天不想装整个 60-skill 的 pstack，只打算把它的精华装进你自己的项目或 Agent 体系，按性价比从高到低只做四件事：

1. **给核心应用建一条可脚本化的真实表面验证路径**（能启、能驱动、能留证、清理不删证）。
2. **把一次重复出现两次的 Agent 失误升维成编译/Lint/测试报错**，顺手删掉 `AGENTS.md` 里对应的提醒文字。
3. **对重要 PR 强制“作者写、干净上下文（最好异厂商）验、没跑出失败不算 Finding”**。
4. **把长任务的步骤清单和只追加决策日志外化**，并在合并前用 `git patch-id` 核对 rebase 是否改动了已验证补丁。

---

## 继续阅读与溯源

- **想把一次真实任务从头跑通：** 进 [实战教程 00](./tutorial/00-start-here.md)
- **想深挖每个机制的完整规则与边界：** 进 [手册目录](../02_hardcore/manual/README.md)（重点推荐 [第 3 章 委派与容错](../02_hardcore/manual/delegate.md)、[第 4 章 验证与落地](../02_hardcore/manual/verify.md)、[第 6 章 反熵增与消融](../02_hardcore/manual/environment.md)、[第 7 章 定位与边界](../02_hardcore/manual/positioning.md)）
- **想核对外部实证、实验数据与正反评价的来源强度：** 读 [共鸣与分歧](../../_digested/06_comparisons-and-critiques/corroboration.md)、[反面的声音](../../_digested/06_comparisons-and-critiques/critiques.md)、[外部回声](../../_digested/06_comparisons-and-critiques/pstack-reception.md)、[同类做法](../../_digested/06_comparisons-and-critiques/alternatives.md)
- **上游源码依据：** [`README.md`](../../README.md)、[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)、[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)、[`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`skills/poteto-mode/playbooks/autopilot-full.md`](../../skills/poteto-mode/playbooks/autopilot-full.md)、[`skills/correct/SKILL.md`](../../skills/correct/SKILL.md)、[`skills/no-prose/SKILL.md`](../../skills/no-prose/SKILL.md)、[`skills/interrogate/SKILL.md`](../../skills/interrogate/SKILL.md)、[`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)
