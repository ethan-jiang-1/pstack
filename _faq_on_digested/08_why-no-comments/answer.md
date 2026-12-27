# 08：土豆姐不仅反 Spec，还主张“代码里不要留注释”——她到底怎么想的？这观点有道理吗？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：工程哲学 · 反影子散文 · 独立批判

## 直接回答

土豆姐（Poteto）的 `no-comments` **绝不是传统意义上的“代码洁癖”，也不是孤立的一条编码规范**——它是她整套**“向不可执行的影子散文（Unenforceable Shadow Prose）宣战”**哲学在代码行级上的最激进落点：动码前砍掉会漂移的重型 Spec，仓库级用 `no-prose` 砍掉常驻废话规则，**代码行级再用 `no-comments` + `comment-sicko` 剥掉坏代码赖以存活的注释伪装**。

而且，她不是盲目“一刀切删光所有注释”，而是把传统教科书奉为圭臬的“注释要解释 Why”拦腰劈成了两半：
- **外部世界强加的、我们重塑不了的怪癖**（OS、厂商、第三方依赖、协议、公开 API 契约、RFC/Issue 链接）→ **放行**；
- **自家代码自己的反直觉行为、绕路与恐吓式约束**（`// IMPORTANT: do not remove`）→ **一律判死，并倒逼两件事：重构到自明，或者把约束升维成类型、运行时检查、测试、CI Lint 后再删注释**。

剥掉权威滤镜、把它当作一家之言（Opinion）冷静审视，结论非常清晰：

> **这套观点在 AI 编程时代有 80% 极硬的道理**（大模型彻底反转了注释供需、引发“废话通胀”，且过时注释对 LLM 来说是比“没有注释”毒得多的隐形 prompt 注入）；**但剩下最激进的 20% 悄悄依赖了强类型、高测试覆盖与干净 git/PR 历史等昂贵底座**——在动态语言遗留仓、复杂并发/算法不变量，以及“代码无法自证为何故意不做某项优化（负空间决策）”的场景里，教条照搬反而会拆掉最后一块警示牌。

---

## 一、抽离她的思想骨架：不只是反 Spec，而是三层“反影子散文”体系

为什么很多人对“反 Spec”能点头，对“不要留注释”却浑身难受？

因为“反重型 Spec”在敏捷时代早有共识（纸面规划跟不上代码，审 Markdown 只会引出假想风险）；但几乎所有软件工程经典教材——从《代码大全》到 John Ousterhout 的 *A Philosophy of Software Design*——都教我们：“别注释 What，要注释 Why。”乍一看，土豆姐连“注释 Why”都要杀，像是走火入魔了。

但把她的三处实践并排看，你会发现她瞄准的其实是**同一个敌人**：**与可执行真相脱节、跳过也不会报错的“影子散文（Shadow Prose）”**。

![土豆姐反影子散文三层一体图谱与 no-comments 注释命运分流机](./figures/anti-prose-triad-and-filter.svg)

> **读图判断：** `against spec`、`no-prose`、`no-comments` 不是三条零散怪癖，而是同一条工程公理在**动码前、仓库级、代码行级**三个海拔上的贯通执行；而 `/no-comments` 真正干的不是“清文字”，而是把注释当作**反推重构与约束升维的探针**。

顺着 [`skills/no-comments/SKILL.md`](../../skills/no-comments/SKILL.md)、[`agents/comment-sicko.md`](../../agents/comment-sicko.md) 与 [`docs/guide/05-build-and-clean.md`](../../docs/guide/05-build-and-clean.md) 的源码，可以把她的注释哲学精准抽离成 **5 条硬骨头判断**：

### 1. 把 “Why” 拦腰斩断：外部怪癖放行，自家意外是“供词”

这是整套思想里最锋利的一刀。传统观点把所有 “Why” 混为一谈；[`agents/comment-sicko.md`](../../agents/comment-sicko.md) 却强行按**所有权与可控边界**一分为二：

- **无法重塑的外部怪癖（Foreign Quirk）**——外部依赖、操作系统、厂商 API、第三方协议逼出来的反直觉写法，我们改不动对方，只能留注释给后人避坑，**准予存活**。
- **自家代码的意外与绕路（Our-Code Surprise）**——原文用词极狠：*“Surprises in our own code are meat. Kill them and mark the exact symbol `MUST KILL` for rename, extract, type, or rearchitecture that makes the behavior obvious without prose.”* 以及 *“A long justification without a proven keep-list exception is a confession. Kill it. Never polish meat into a shorter alibi.”*

翻译成架构语言就是：**替自家烂代码写长注释，不是在帮读者，而是在给坏设计发免罪金牌（alibi）。** 一旦允许用三行注释解释“为什么这里传 `null` 会触发副作用”，就没有人会去把接口重命名、抽离或改类型。删掉注释不是目的，**撤掉止痛药、让坏代码赤裸裸地痛起来从而逼出重构**，才是目的。

### 2. 约束注释只有一条正路：编码进机制；编不了宁可暴露风险，不留虚假安全感

写代码时最让人手抖删不掉的，是那种带着恐吓口气的护身符注释：`// IMPORTANT: do not remove`、`// do not change wording`、`// talk to X before changing`。

`no-comments` 给出的处理链条非常冷酷：
1. **先怀疑，不轻信：** 源码明说这些大字警告只是“线索不是定罪”（`scent, not conviction`），要求顺着符号追踪真实调用链，或者跑 [`/why`](../../skills/why/SKILL.md) 查 git 历史，核实这条警告今天在活路径上是不是还成立——大量历史遗留的 `IMPORTANT` 早就名存实亡。
2. **真约束就升维编码（Encode then Delete）：** 确认是真的自家约束后，提出范围内最便宜的**类型、运行时断言、行为测试或 CI Lint** 方案；一旦编成代码并跑通，**彻底删掉注释**（呼应 [`principle-encode-lessons-in-structure`](../../skills/principle-encode-lessons-in-structure/SKILL.md)——文字规则只是症状，结构防线才是解药）。
3. **编不了也删，把风险摊在台面上：** 这是最反直觉的一步——如果人没批准编码、或者超范围暂时编不了，**依然删掉注释**，但在报告里把这条约束显式记为 `unenforced constraint（未执行约束）`。在她的世界观里，**“靠注释假装有约束”是最危险的虚假安全感**，因为明天进来一个失忆的 Agent 跳过注释不会触发任何红灯。

### 3. 历史的 “Why” 属于 `git` 与 PR 记录，不属于源码正文

很多人问：“把注释删光，半年后谁知道当年为什么改成这样？”

pstack 的解法是**按时间轴拆分事实源**：
- **此刻系统必须遵守的契约** → 活在强类型、清晰命名、公开 API 文档注释与行为测试里；
- **历史上的决策动机、取舍和排错过程** → 活在 `git commit`、PR 的 `## Why` / `## Tradeoffs`（见 [`playbooks/opening-a-pr.md`](../../skills/poteto-mode/playbooks/opening-a-pr.md)）和 issue/RFC 里，需要时用 [`/why`](../../skills/why/SKILL.md) **从记录里按需查证**（引作者原话、不看代码编故事）。
- 只有代码根本表达不了的跨系统约束，才在白名单第 5 条开了一道窄缝：**允许留一个指向 Issue 或 RFC 的链接**，而不是在源码里手抄第二份散文。

### 4. 抑制指令单独审判：撕掉 AI 塞进来的“闭嘴胶布”

`eslint-disable`、`@ts-ignore`、`@ts-expect-error` 在 AI 写代码时极易泛滥——模型为了快速让检查变绿，最爱随手贴一张抑制注释把报警捂死。

`comment-sicko` 对这类注释不按普通文字处理，而是要求**查原规则**：
- 只有 `// prettier-ignore` 或确属规则本身有缺陷、迂腐、纯风格的抑制才放行；
- 凡是抓真 bug、保护正确性或安全性的规则，**直接撕掉抑制并把有罪符号标为 `MUST KILL`**，倒逼主代理按 [`principle-fix-root-causes`](../../skills/principle-fix-root-causes/SKILL.md) 修根因。

### 5. 为什么必须用独立反派 `comment-sicko`？对抗“作者辩护偏差”与老好人态

[`docs/guide/05-build-and-clean.md`](../../docs/guide/05-build-and-clean.md) 里有一句一针见血的话：

> *“An author defends its comments the way you'd defend yours. So before review, hand them to fresh eyes.”*

让刚写完代码的 Agent（或人类自己）顺手删注释，几乎注定失败——作者脑子里还留着写作时的情绪和上下文，看自己写的每句注释都觉得“留着挺贴心”。更麻烦的是，现代 LLM 经过对齐后默认礼貌、保守、怕删错担责。

所以她刻意把流程拆成**极端进攻 + 理性复核**的对抗结构：
- **进攻方（`comment-sicko`）：** 没写过这份代码的独立子代理，开场就是夸张反派人设 `Yes... Ha ha ha... Yes!`，把坏注释叫 `meat`、把长辩解叫 `confession`，**只删注释、绝不碰应用代码**，遇歧义一律按死判，唯一能拉住它的缰绳是那张 5 条短白名单；
- **复核方（`/no-comments` 主代理）：** 逐条审查它的 diff 与 `MUST KILL` 清单，对薄弱的 `IMPORTANT` 跑 `/why` 验真，只对拿得出白名单实证的误删做恢复，再针对被接受的 `MUST KILL` 跑 `/architect`（仅到 sketch）并做范围内最小根因修复。

---

## 二、源码实测：她自己写的代码，真的照做了吗？

光听理念容易觉得像口号，最硬的验证是直接翻开本仓库里土豆姐亲手维护的真实工程代码（截至 `0.15.51`，2026-12-09），数一数到底留下了多少注释：

| 本仓真实代码目录 | 代码规模 | 实际存活注释量 | 存活注释到底在写什么（一手核查） |
|---|---|---|---|
| [`skills/statechart/scripts/`](../../skills/statechart/scripts/)（TLA+ / Lean 4 解析、流水线、渲染与 fuzz 测试） | **71 个文件，18,154 行** | **仅 2 处（共 3 行！）** | ① [`test/cli.test.ts`](../../skills/statechart/scripts/test/cli.test.ts)：macOS 对纯僵尸进程组返回 `EPERM`；② [`test/ConfigOracle.java`](../../skills/statechart/scripts/test/ConfigOracle.java)：TLC 用静态字段保存注释深度且永不重置。**100% 命中“无法重塑的外部平台/依赖怪癖”白名单！** |
| [`skills/poteto-mode/scripts/`](../../skills/poteto-mode/scripts/)（PR 监控状态机、worktree 审计与类型负向测试） | **12 个文件，4,005 行** | **19 块（共 53 行）** | 外部 `gh pr view` 返回 `""` 而非 `null` 的怪癖、shell 脚本头部 CLI 用法与 GNU/BSD `stat`/`date` 差异、跨组件契约文档注释，以及 [`watch-pr/types.compile.ts`](../../skills/poteto-mode/scripts/watch-pr/types.compile.ts) 里的 4 条编译期负向类型测试。 |

这个实测结果里藏着**两处极其耐人寻味的细节**：

1. **完美示范了“把约束注释升维成类型”：** 在 [`watch-pr/types.compile.ts`](../../skills/poteto-mode/scripts/watch-pr/types.compile.ts) 里，她没有写一句 `// IMPORTANT: BLOCKED with failing rollup must never be treated as allowed`，而是直接构造非法对象并挂上 4 个 `@ts-expect-error` 负向编译断言——一旦未来有人改坏类型定义让非法态合法化，`tsc` 直接编译报错！
2. **同时也暴露了一个诚实的真实边界：** 在 [`watch-pr/types.ts`](../../skills/poteto-mode/scripts/watch-pr/types.ts)（`frontier` 与 `pending` 字段定义上方）和 [`watch-pr/github.ts`](../../skills/poteto-mode/scripts/watch-pr/github.ts)（owner-approval 归类处），她自己还是留下了几行精炼的契约注释，用来解释**“queued 模式故意忽略上游 pending，这是与 Python watcher 对齐的契约，不是归因 bug”**——注意，这恰好触及了下一节我们要批判的核心盲区：**负空间设计意图**。

---

## 三、独立拆评：作为一家之言（Opinion），它背后到底有没有道理？

抛开“大神光环”，站在系统架构师和维护工程师的立场冷静评估：**土豆姐的这套 `no-comments` 观点，究竟是洞察了 AI 时代的本质变化，还是在用自己的特殊工作环境以偏概全？**

答案是：**两者皆有。它把 AI 时代的新毒瘤切得极准，但也把一批昂贵的前提悄悄藏在了水面下。**

![对无注释观点的正反拆评与四类注释务实取舍标尺](./figures/comment-opinion-verdict.svg)

> **读图判断：** 判断一个工程观点值不值得采纳，不要问它“绝对正确与否”，要问**“它的前提在我的仓库里成不成立，它的失败模式我扛不扛得住”**。

### 正方：为什么它在 AI 编程时代**比 20 年前更有道理**（3 条硬逻辑）

#### 1. LLM 彻底反转了注释的供需经济学，引发了“废话通胀”

人类写代码的年代，工程师普遍懒得写注释，真正的问题是**供给不足**；所以前辈大师们拼命倡导“多写好注释”。

**Coding Agent 彻底把供需倒了个个儿。** 大模型写注释几乎零边际成本，而且天然有三大恶习：
- 爱当“体育赛事解说员”，每三行配一句 `// Check if user exists`、`// Return early if empty`；
- 遇到边界报错或绕路补丁时，**极度擅长用一段语法优雅、充满 `IMPORTANT:` 的注释替垃圾实现自证清白**；
- 改代码时经常只改逻辑不改旁边那行注释，在代码产出提速 5–10 倍的仓库里，**注释腐化（Comment Rot）的速度也同步放大 5–10 倍**。

当垃圾注释从“稀缺”变成“洪灾”，把默认策略从“鼓励写”翻转为**“默认有罪、举证留存”**，其实是极其理性的逆周期调节。

#### 2. 过时注释对 Coding Agent 的毒性，远大于“没有注释”

这是人类视角最容易忽略的一点：**人类老兵看到可疑注释会半信半疑，但大模型是语言模型，对自然语言指令有极强的顺从惯性。**

仓库里留着一条早已过时的 `// IMPORTANT: do not batch these calls because API v1 drops duplicates`：
- **没有这条注释时：** 新进来的 Agent 被迫读真实调用代码、看接口类型、跑测试，反而容易得出准确判断；
- **留着这条过时注释时：** 它几乎像一段**隐形 Prompt 注入**，瞬间锁死失忆 Agent 的心智模型，诱导它围绕早已不存在的旧前提打补丁、写绕路，甚至把坏模式顺手抄进邻近文件（呼应 [`skills/correct/SKILL.md`](../../skills/correct/SKILL.md) 的“短视 Agent 公理”）。

在 AI 充当高频贡献者的代码库里，**“谎言注释”的系统性破坏力远高于“沉默代码”**。

#### 3. 极高价值的认知反转：把注释当“坏设计探测器（Code Smell Probe）”

哪怕你完全不认同她的删注释纪律，这一条思想也绝对值得偷走：**每当你（或 AI）忍不住想在自家代码里写一段 4 行以上的解释性注释时，别急着润色文字，先停 10 秒反问——“是因为外部世界本来就脏，还是因为我的命名、状态形状或职责边界没划好？”**

把“写注释解释”转成“重构到不言自明”，加上“独立视角 + 反派人设打破作者辩护偏置”的审查机制，单这一项就能清掉大量 AI 产出的防御性死代码和绕路补丁。

---

### 反方：冷静泼冷水——它悄悄依赖的 4 个昂贵前提与会翻车的盲区

如果把土豆姐的做法当教条直接套到所有仓库，很快会在下面 4 处撞墙：

#### 1. 昂贵底座前提：强类型 + 高覆盖测试 + 快捷 CI + 纪律严明的 git/PR 历史

Poteto 的主战场是现代强类型栈（TypeScript 等）+ 极其规范的 PR 写作纪律（每条 PR 都有清晰的 `## Why` 与 `## Tradeoffs`）+ 随时可查的 `/why`。

但现实世界里大量代码库并不长这样：
- 动态语言（Python、JavaScript、Shell、SQL、Lua）里，很多形状与顺序约束根本编不进静态类型；
- 大量业务仓经历过**仓库迁移/合并、粗暴 squash-merge 丢细节、旧工单系统下线**，git log 里只剩 `fix bug`、`wip`、`merge PR #412`；
- 许多遗留模块缺乏快速可靠的测试网。

**在历史记录残缺、类型系统又兜不住的仓库里，把注释删光并指望后人靠 `/why` 考古，等于亲手销毁仅存的组织记忆（Institutional Memory）。**

#### 2. 最激进一刀的组织学漏洞：“编不了也删，只记在报告里”会拆掉现场警示牌

`no-comments` 第 5 步规定：面对约束型注释，如果当前没获批编码或超出本次范围，**依然删掉注释，只在当次报告里记为未执行约束**。

这里存在一个很尖锐的介质不对称：**PR 报告和对话记录是瞬态的（ephemeral），源码文件是持久的（persistent）。**
- 三个月后，另一个工程师或 Fresh Agent 打开这个文件改逻辑时，**绝不会先去翻三个月前某次 `/no-comments` 运行日志里的 open work 清单**；
- 土豆姐厌恶注释带来的“虚假安全感”，可是在围栏（类型/Lint/测试）还没建起来之前，**先把代码现场的“小心有雷”警示牌拆掉，会让后来者在零预警状态下直接一脚踩爆**。

从风险管理角度看，留着一条未编码的约束注释确实不完美；但在真正编码落地的空窗期，**“现场短警示牌 + 指向跟进 Issue 的链接”往往比“删掉牌子、把风险藏进没人再读的对话报告”更诚实也更安全**。

#### 3. 代码永远无法自证“负空间决策（Negative Knowledge）”与复杂数学/并发不变量

“好代码能自解释”有一个硬性的逻辑上限：**代码只能展示“现在做了什么”，永远无法证明“我们试过那个看起来更聪明的做法，但它在什么极端条件下炸了，所以这里故意写得蠢”。**

典型反例在系统工程和复杂业务里随处可见：
- **防“好心办坏事”的负空间知识：** 例如“这里**故意**不用并发/不加缓存/不做对象复用，因为曾触发尾部延迟毛刺或内存碎片”（连 pstack 自己的 [`watch-pr/types.ts`](../../skills/poteto-mode/scripts/watch-pr/types.ts) 也专门留了 10 行注释解释“故意不汇总 upstack pending，别当成 bug 修掉”）；
- **算法与并发不变量证明：** 为什么二分边界用 `<` 不用 `<=`？为什么这段 lock-free CAS 顺序满足线性一致性（happens-before 推导）？为什么哈希魔数或退避因子取这个数？这些是纯数学与内存模型证明，重命名和类型系统根本装不下；
- **任意的商业/合规/产品契约：** 为什么计费四舍五入采用银行家舍入、为什么老版本宽限期恰好是 14 天——业务规则本身往往就是任意的（arbitrary），既不是代码写丑了，也不是外部依赖怪癖。

如果没有 2–3 行直指要害的契约注释，**下一个聪明又勤快的 AI 读到这段“看似笨拙”的代码时，极容易顺手把它“优化”坏**。

#### 4. 跨文件复杂状态机的“冷启动考古税”

单一纯函数很容易靠好命名做到零注释自明；但当一个核心机制横跨 15 个文件、涉及异步回调、重试队列和隐式生命周期时，完全没有高层契约与不变量说明，迫使每个新读者（无论人类还是按 token 计费的 Agent）每次都从零拼装全局心智模型。这也是为什么 SQLite、Linux 内核、Go 标准库、TigerBeetle 这些公认代码质量极高的工程项目，反而把**极度精炼、只讲不变量与设计权衡的注释**视为核心资产——它们同样痛恨复述代码的废话注释，但从不把高密度契约注释和废话一锅端。

---

## 四、两派其实有 80% 共识：4 档务实取舍标尺 + 今天能抄的一句 Prompt

把“土豆姐极简无注释派”和“Ousterhout / 系统编程高密度契约注释派”放到同一张表里对齐，你会发现**吵架全在边角，两派在 80% 的场景里完全一致**：

| 注释类别 | 经典契约注释派（Ousterhout 等） | 土豆姐 `no-comments` 派 | 给一线团队的务实取舍建议 |
|---|---|---|---|
| **1. 旁白 / 复述 / 死代码 / 烂设计辩解 / 捂真 bug 的抑制** | **坚决删** | **坚决删 + 标 `MUST KILL` 逼重构** | **100% 全抄土豆姐。** AI 改完 diff 后单独过一遍去注释与查 `eslint-disable`，收益极高、几乎零副作用。 |
| **2. 外部平台/依赖/协议怪癖、公开 API 契约、License、RFC/Issue 链接** | **坚决留** | **明确放行（5 条白名单）** | **100% 共识。** 连 `comment-sicko` 也放行，关键是写清外部原因且必须与活代码一致。 |
| **3. 可编码约束（`do not remove` / 调用顺序 / 非法组合）** | 常见做法是留注释提醒 | **先编码进类型/测试/Lint 后删文；编不了也删、记入报告** | **改良采纳：** “凡能廉价编码的，立刻编码并删注释”坚决照做；但若当前实在编不了，**保留 1–2 行现场警示 + 跟进 Issue 链接**，别把风险只丢进瞬态报告。 |
| **4. 负空间决策（为何故意不优化）/ 算法与并发不变量 / 任意商业规则** | **最值钱的注释，必须精炼留存** | 极度克制，倾向放进 git/PR + `/why` 或 API 文档，不散落行内 | **按底座与领域分流：** 普通业务 CRUD 且 PR 历史干净，可跟土豆姐；涉及并发、底层算法、计费合规或缺少干净 git 历史的仓，**留 2–3 行直击不变量的短注释**（最好再配回归测试防 AI 改坏）。 |

### 今天零安装就能抄走的“改良版 Comment Audit Prompt”

不想照搬整套 `comment-sicko` 的极端教条，但想立刻吃掉它 80% 的红利（清 AI 废话 + 撕危险抑制 + 逼出隐藏重构与约束升维），在提交 PR 前把下面这段直接发给一个**新开的只读/独立会话**即可：

```text
以独立陌生评审者的身份审查我当前分支的 diff 里所有新增或改动的注释与 lint/type 抑制指令（先不要改应用代码，只给报告与注释清理建议）：

1. 噪音与坏代码伪装：列出所有复述代码、死代码注释、以及替自家反直觉写法/绕路辩解的长注释。不要帮它们缩句润色——直接标出对应符号，说明怎么靠重命名、抽离、改类型或修根因让行为不靠注释也显然。
2. 抑制指令核查：逐条检查新增的 eslint-disable / @ts-ignore / @ts-expect-error / noqa 等抑制，查清原规则；凡压制了真实 bug、正确性或安全检查的，标为必须根治。
3. 约束升维：遇到 “do not remove / 必须先 X 后 Y” 这类约束注释，先核实它在当前活路径上是否仍为真；若为真，提出最便宜的类型、运行时检查、测试或 lint 编码方案（编完再删注释）；若当前无法编码，给出带原因与跟进编号的极短现场警示写法。
4. 明确保留：外部平台/依赖/协议怪癖、公开 API 契约、算法/并发不变量证明，以及“为何故意不做某项优化”的负空间短注，核实准确后保留。
```

---

## 一句话收束

**土豆姐的 `no-comments` 不是在教人“把文档删光”，而是在 AI 时代重划了一条极清醒的防线：别用注释给坏设计打止痛药，也别用注释替代编译器和测试；把她 80% 的“默认怀疑 + 约束升维 + 独立清理”抄走，同时为你仓库里的负空间决策、核心不变量和未编码的雷区守住那 20% 精炼的现场警示牌，才是最稳的工程姿势。**

## 继续阅读

- [05 问：围绕“熵”，pstack 到底做了啥？从信息论与热力学看“反熵增”和“信噪比”的本质差异](../05_entropy-vs-snr/answer.md)：看 `no-comments`、`no-prose` 与 `correct` 如何在“平时 0 token、犯错毫秒弹出的硬门禁”处合龙
- [02 问：用的一样是大模型，凭什么她的 Skill 能逼出超级发挥？](../02_why-does-it-beat-my-prompts/answer.md)：看 `comment-sicko` 夸张人设与独立视角如何破除模型的默认老好人态
- 机制拆解：[`no-comments` 单页机制与 8 条核心规则](../../_digested/05_skill-reference/04_build-and-deslop/no-comments.md) · [`unslop` 与写作纪律](../../_digested/02_core-mechanisms/prose-discipline.md) · [反重型 Spec 与冷启动短路径](../../_for_coding_agents/06-progressive-disclosure-and-discoverability/code-over-spec-and-fresh-discovery.md)
- 源码与实测对象：[`skills/no-comments/SKILL.md`](../../skills/no-comments/SKILL.md) · [`agents/comment-sicko.md`](../../agents/comment-sicko.md) · [`docs/guide/05-build-and-clean.md`](../../docs/guide/05-build-and-clean.md) · [`skills/no-prose/SKILL.md`](../../skills/no-prose/SKILL.md) · [`skills/why/SKILL.md`](../../skills/why/SKILL.md) · [`skills/poteto-mode/scripts/watch-pr/types.compile.ts`](../../skills/poteto-mode/scripts/watch-pr/types.compile.ts) · [`skills/statechart/scripts/test/ConfigOracle.java`](../../skills/statechart/scripts/test/ConfigOracle.java)
