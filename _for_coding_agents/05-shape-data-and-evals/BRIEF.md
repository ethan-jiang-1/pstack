# 围绕两头的数据、Schema 与验收做文章，放手中间的 How

> **核心判断**：开发智能体或软件系统时，决定上限与稳定性的不是你把中间步骤教得多细，而是**你围绕两头的数据形状、Schema 边界与不可作弊的验收契约把文章做得多透**。两头一焊死，中间的 `How` 自然变薄、可替换、敢放手；**你老忍不住管中间，几乎总是因为两头漏风。**

---

## 一、四条鲜明立场

1. **派活删掉 `How`，只锁 `goal + done check + proof + real constraints`**：输入只钉目标、二元可判真假的完成谓词、必须打开看的真实产物证据、已知事实与硬边界；把“具体分几步做”“手写 skill 调用顺序”和“你猜的故障原因”从输入里删掉。多写一句 `How`，都在用当下的局部视野封死 Agent 找到更短路径的空间；子代理委派同样只给目标与门槛，**`kickoff` 写明的 bar 就是全部 bar，严禁中间层私自加流程**。
2. **左头用权威 Schema、构造式类型与领域数据结构直接消灭中间代码**：外部数据（LLM JSON、Tool 返回、RPC、CLI、配置、环境变量、DB 行）在跨系统边界那一毫秒一次性解析成强类型领域模型，且**直接从权威 Schema 派生类型**（绝不维护平行接口 + 手写守卫三头漂移）。跨边界后内部全信类型——删光重复判空与兜底 `if`，把领域变换压成无框架依赖的纯核心；用构造式类型、可辨识联合、状态机与注册表让非法状态**根本构造不出来**。**数据形状定对了，下游实现几乎是显而易见的。**
3. **右头用双编辑标尺与防作弊验收锁死可观察行为，绝不锁中间调用链**：每条测试过两刀——① 改坏外部可见返回值、调用方分支所依赖的错误类型或真实外部副作用，测试必红；② 大改私有 helper、内部调用顺序或中间数据结构而外部结果不变，测试必须全绿。过不了这两刀的测试直接重写或删除；概率型 Agent/Prompt 改动必过零考场泄题的盲测 Eval。
4. **中间循环与长程执行态本身，也按冻结谓词 + 只追加 Schema 治理**：无人值守与指标迭代只冻住退出谓词与经灵敏度验证的测量脚本，每轮单假设、赢过噪声且回归绿才按精确文件提交，否则彻底回滚；拒绝千字自我表扬报告，长任务只交只追加的 6 列 `decisions.tsv`（证据只写指针不写段落），让事后审计变成结构化核对而非阅读作文。

---

## 二、五种工程状态与硬动作

### 状态 A｜给 Agent / 子代理派活，或写 Prompt / Skill
- **5 项必放、3 项必删**：放 `goal / done check / proof / what you already know / real constraints`；删 `the how`、手写步骤/skill 顺序、以及 Agent 复述问题前的故障原因猜测（`done check` 必须能判 pass/fail，“做得更好”和“跑 2 小时”不是检查）。
- **反官僚铁律**：子代理效忠人类操作者而非上游派活代理；未明示 bar 时默认门槛仅为“不比基线更差且过自身测试”；可逆决策自主落地并说明理由，只在 4 类不可逆写（部署、删数据、强推共享分支、对外发信）停下。→ 完整对照表与改写范例见 [`delegation-and-state-schema.md`](delegation-and-state-schema.md)

### 状态 B｜接外部脏数据、定领域类型与状态建模
- **边界两问**：每遇到一处校验或判空先问——① **数据此刻正在跨系统边界吗？**（不是 → 删）；② **这段逻辑能抽成无框架纯函数由薄壳调用吗？**（能 → 抽）。`unknown` 与 `Record<string, unknown>` 必须止步于边界解析器。
- **构造式建模 + 最简全函数刹车**：用可辨识联合（配 `const _exhaustive: never = x`）消灭可选字段大杂烩；用 `NonEmpty<T>`、`Pairs<T>`、`start + durationMs` 让非法值无法构造；品牌原始类型只由真实校验守卫产出，严禁 `as` 强转；操作全定义时保持 `T[]` 不过度类型体操，局部清晰无聊代码直接保留。→ 完整代码正反例与跨语言落点见 [`input-data-and-schema.md`](input-data-and-schema.md)

### 状态 C｜并发写与可重启状态机（广义左头契约）
- **先拆写再谈锁**：多执行者共享状态前先问“另一执行者并发改它会怎样？”——只要答案不是“毫无影响”，先按执行者拆独立文件/key/分支/worktree、读时汇聚，最后才用锁/CAS。
- **幂等差量收敛**：状态变更必须从**当前真实状态**与目标的差量推导，绝不依赖“上一轮本来打算干什么”；锁/临时文件/半写入记录在任意崩溃点都须可判过期，落盘走临时文件 + 原子重命名。→ 详尽模式见 [`input-data-and-schema.md`](input-data-and-schema.md)

### 状态 D｜写/删测试、建 Eval 与跑长程/指标闭环
- **双编辑标尺清假测试**：用公开接口 + 具体输入 + 需求推导的期望值驱动测试；把“绝不发生”配一条“真实发生”的用例；断言调用方分支的错误类型而非报错文案；优先跑真实框架测试原语，只 Mock 本地真跑不起来的外部依赖。
- **零泄题 Eval + 灵敏度先证再冻结**：候选可见路径与 prompt 禁绝 10 个考场词，严禁追问“你用了哪些 skill”；配未改基线 + 负向控制 + 留一消融 + 1 次基线试跑防天花板/地板效应；先跑确定性探针再交异厂商双序互换盲评，只读本工作区 transcript 核真并先报全量结果（intention-to-treat）。指标循环把目标值与最少尝试轮数配对，先证测量脚本分辨力再冻结，赢过噪声才留、败则全回滚、绝不放宽退出谓词。→ 完整协议见 [`output-behavior-and-evals.md`](output-behavior-and-evals.md)

### 状态 E｜长程执行态审计与跨会话交接
- **只追加 `decisions.tsv`**：6 列单行制表符（`ts / phase / decision / why / evidence / result`），`evidence` 只放 SHA / PR / `file:line` / 产物路径指针，转义 `=`/`+`/`-`/`@` 防公式注入，错行只追加覆盖行绝不篡改历史；续跑首行记 `phase=start` 划清他人区间；收尾先对照本工作区 transcript 核真，再交**异厂商模型**只读复查并在回复末尾附 `Attention`（首行 `reviewed by <model>`）。→ 完整格式与核真步骤见 [`delegation-and-state-schema.md`](delegation-and-state-schema.md)

---

## 三、最容易搞混的硬分界：放手“实现 How” vs 锁死“验收不失真”

很多人试过“只给 Goal + Eval”却一放手就翻车，根源是把两件事混为一谈：

| 维度 | 大胆放手：**实现怎么走（Implementation How）** | 绝不放手：**验收本身防作弊（Verification Integrity）** |
|---|---|---|
| **典型内容** | 选用什么算法、内部 helper 怎么拆、重构走哪条中间路径、循环里每轮先试哪个机理假设 | 作者与裁判物理隔离、真实运行面取证、Eval 去考场词与防污染、测量脚本先证灵敏度、禁止实现者篡改或放宽谓词 |
| **干预效果** | 管得越细，越用人类当下的局部视野锁死 Agent、催生脆弱过程分支与官僚步骤 | 放得越松，Agent 越会沿阻力最小路径向代理信号/弱断言/考场提示过拟合刷绿 |
| **唯一红线** | 只要两头契约不动、每步可验证且不破坏外部行为，中间越简洁越好 | 只要出现自审发绿、未验灵敏度、跳过负面控制或留“也许有用”搭车改动，立刻判 `INCONCLUSIVE` 或回滚 |

---

## 四、六个“正在中间 How 里空转”的红灯诊断镜

只要在目标代码仓里撞见下面任意一条，立刻停下来先修两头，别继续往中间糊泥巴：

1. **每加一个小需求，就在 `if/else` 链多拼一个分支，或加第二个必须与第一个同步的布尔旗标** → 跳过了状态机与可辨识联合建模，在用过程分支硬扛本不该存在的非法状态。
2. **Prompt / Skill 里写满“先查 A、再调 B、然后判断 C”，或塞进用户猜的故障原因** → 用脆弱的散文流程编排与锚定猜测替代清晰的数据契约与二元 done check。
3. **核心业务逻辑里到处是判空、`!`/`as` 强转、可选链和兜底默认值** → 边界没做唯一 Schema 解析，或类型过松把部分函数偷渡过了编译器。
4. **一重构内部实现，单测成片飘红，但用户可见行为丝毫未变** → 测试锁死了中间的 `How`（Mock 内部 helper / 断言调用顺序），不是在验行为契约。
5. **改坏一行关键业务或删掉一次外部落盘，测试/Eval 依然全绿** → 断言过松、期望值由被测代码自算、或在验证测试自己构造的假数据，属于无效防线。
6. **不敢放手让 Agent 自主推进，必须逐行盯着每步怎么写** → 不是模型不够聪明，而是两头没焊死：要么状态空间允许构造非法中间态，要么 Eval 太软、可被作弊，或由写代码的人自己发绿灯。

---

## 五、三道真实失灵边界（不神话“纯 Goal + Eval”）

1. **探索期过早形式化**：面对陌生领域还没摸清真实访问模式时，不要一上来花几天焊死品牌类型、重型 Schema 与全套 Eval——先在独立 scratch 目录用一次性丢弃 `prototype` 把形状看清，形状落定后扔掉原型再焊死两头；对抽象纸面方案跑对抗评审只会发明现实里不发生的假想风险。
2. **Eval 本身写不准或极贵时（交互手感、文字品味、无先例架构）**：别硬造虚假打分器诱导刷分——交互/布局改用带统一开关的丢弃原型凭观测拍板；复杂架构用 `arena`（隐藏评分表 + 异厂商盲评 + 选底座后手工嫁接亮点）；给人读的散文/判断必附脱敏基线 vs 变体成对样本让人亲眼盲审。
3. **中间藏着不可逆外部副作用或并发共享写时**：只验最终返回值远远不够——把外部写副作用、并发写入隔离、幂等差量收敛与 4 类不可逆写停机红线，直接升级为广义边界契约的一部分。

---

## 六、渐进深挖指针（撞到具体分支时按需打开）

- **要看左头全部落地范式（构造式类型正反代码、Schema 单源派生与双向钉死、收窄层级、薄壳纯核、并发隔离与幂等、Python/Go/Rust 等价落点）** → 同目录 [`input-data-and-schema.md`](input-data-and-schema.md)
- **要看右头全部落地范式（双编辑标尺失效解剖、零泄题 Eval 盲法全清单、灵敏度先证与 `hillclimb` / `autonomous-run` 闭环）** → 同目录 [`output-behavior-and-evals.md`](output-behavior-and-evals.md)
- **要看中间层派活改写正反例、`worker.md` 反官僚、探索退路选择与 `decisions.tsv` 完整 Schema 与审计脚本规则** → 同目录 [`delegation-and-state-schema.md`](delegation-and-state-schema.md)
- **要查本域源码级边角细则、跨 Harness 降级补救与 3 把动刀前反问刀** → 同目录 [`ideas-and-source-map.md`](ideas-and-source-map.md)
- **要直读上游英文原条款（派活 / 领域与类型 / 行为测试 / 盲测与长程循环）** → [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`principle-type-system-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md) · [`principle-test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
