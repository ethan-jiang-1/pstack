# Focused Brief — 围绕两头的数据、Schema 与验收做文章，放手中间的 How（宪章级单页）

> **什么时候只看这一页**：当你正在设计或开发智能体、Agent 工作流或复杂业务模块，发现团队大量精力陷在抠中间的 `How`（写长篇步骤 prompt、堆编排逻辑、补满屏 `if/else`、维护一改就碎的 Mock 测试），却把输入/状态形状和验收做虚时，直接用这一页校准方向。本页零本地依赖、可直接单文件拷走，不依赖 Cursor 或安装 pstack。

> **核心判断**：开发智能体，决定上限与稳定性的不是你把中间步骤教得多细，而是**你围绕两头的数据形状、Schema 边界与不可作弊的验收契约把文章做得多透**。两头一焊死，中间的 `How` 自然变薄、可替换、敢放手；**你老忍不住管中间，几乎总是因为两头漏风。**

---

## 一、四条鲜明立场

1. **派活删掉 `How`，只锁 `goal + done check + proof`**：给 Agent 的任务只定目标、可判真假的完成谓词、必须打开看的真实产物证据与硬边界；把“具体怎么一步步做”和“你猜的故障原因”从输入里删掉。多写一句 `How`，都在用人类当下的局部视野封死 Agent 找到更短路径的空间；委派子代理同样只给 goal、范围、数据形状与验收 bar，且 `kickoff` 里的 bar 就是全部 bar，严禁中间层私自加流程。
2. **输入与状态：用 Schema 和数据形状剪掉中间代码**：外部数据（LLM 输出 JSON、Tool 返回、RPC、CLI、配置、DB 行）在跨过系统边界的那一毫秒一次性校验并转成强类型领域模型，且**直接从权威 Schema 派生类型**（不手抄平行类型），语义不同的同原始类型做品牌类型（Brand primitives）。跨过边界后内部全信类型——删光重复判空和兜底 `if`，核心逻辑压成无框架依赖的纯函数；用状态机、互斥联合、表或注册表把领域规则编码进数据结构。**数据形状定对了，下游实现几乎是显而易见的。**
3. **输出与验收：只锁可观察结果与外部副作用，绝不锁中间调用链**：拿**双编辑标尺**检验每条测试与 Eval——① 改坏外部可见返回值、错误类型或真实副作用（库表/落盘/外部请求），测试必红；② 大改私有 helper、内部调用顺序或中间数据结构而外部结果不变，测试必须全绿。过不了这两刀的测试直接删；长程与过夜迭代只冻住退出谓词与经灵敏度验证的测量脚本，不预写十步行动方案。
4. **连交接与审计本身，也压成最小结构化数据**：拒绝千字自我表扬报告，长任务只交只追加的 6 列 `decisions.tsv`（`ts / phase / decision / why / evidence / result`，证据只写指针不写段落）；合入不听作者自证，只认独立非作者的 `PASS / PASS+NOTES / FAIL` verdict 与 `git patch-id`。

---

## 二、五个“正在中间的 How 里空转”的红灯信号

在目标代码仓里只要撞见下面任意一条，立刻停下来先修两头，别继续往中间糊泥巴：

1. **每加一个小需求，就在 `if/else` 链多拼一个分支，或加第二个必须与第一个同步的布尔旗标** → 跳过了状态机与数据建模，在用过程分支硬扛本不该存在的非法状态。
2. **Prompt / Skill 里写满“先查 A、再调 B、然后判断 C”** → 用脆弱的散文流程编排替代清晰的数据契约与硬门禁。
3. **核心业务逻辑里到处是判空、可选链和兜底默认值** → 边界没做唯一 Schema 解析，脏数据一路流穿内部。
4. **一重构内部实现，单测成片飘红，但用户可见行为丝毫未变** → 验收锁死了中间的 `How`（Mock 内部调用细节），不是在验行为契约。
5. **不敢放手让 Agent 自主推进，必须逐行盯着每步怎么写** → 不是模型不够聪明，而是两头没焊死：要么状态空间允许构造非法中间态，要么 Eval 太软、可被作弊，或由写代码的人自己发绿灯。

---

## 三、最容易搞混的硬分界：放手“实现 How”，锁死“验收不失真”

很多人试过“只给 Goal + Eval”却一放手就翻车，根源是把两件事混为一谈：

- **大胆放手的是“业务怎么实现”（Implementation How）**：用什么算法、怎么拆内部函数、循环里每轮提什么假设——两头焊死后，中间越少干预，解法越简洁。
- **绝不放手的是“验收本身防作弊”（Verification Integrity）**：作者与裁判必须物理分离、复现必须在真实运行面、Eval 必须去考场词防表演、测量脚本必须先证灵敏度且不能被实现者篡改。

把团队精力从“手把手教 Agent 写代码”挪到“把数据/Schema 边界与不可作弊的验收做硬”，才是真正的高杠杆转移。

---

## 四、两道真实边界（不神话“纯 Goal + Eval”）

1. **Eval 本身写不准或极贵时（交互手感、无先例架构品味）**：别硬造一个虚假打分器去诱导刷分——直接做一次性丢弃原型（2–3 个竞争变体挂同一个切换器让人亲眼拍板），或多候选盲评后人工选底座并手工嫁接亮点。
2. **中间藏着不可逆外部副作用或并发共享写时**：只验最终返回值远远不够——把外部写副作用、幂等收敛以及按执行者拆独立写入目标，直接升级为广义边界契约的一部分。

---

## 五、动刀前反问自己的 3 把刀

1. **如果把整段中间实现全删掉重写，只留现有的输入 Schema、领域类型与外部行为验收，新代码有没有可能悄悄写坏业务却依然全绿？** 如果会，漏洞在两头，先补两头再写实现。
2. **我此刻花在写“步骤指令 / 防御分支 / 内部 Mock”的时间，能不能换成删掉一半逻辑的一个状态机、一个边界解析器或一条真表面断言？**
3. **如果一个完全没看过内部实现的新 Agent 只拿到 `goal + done check + proof + 权威 Schema`，它能不能独立交出等价甚至更干净的实现？**

---

## 六、可选深挖（上游 pstack GitHub 源码）

- 任务两头与删去 How：[`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md) · [`playbooks/feature.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md)
- 数据形状与边界 Schema：[`principle-foundational-thinking`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-foundational-thinking/SKILL.md) · [`principle-model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`principle-boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`principle-type-system-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md)
- 行为验收、谓词驱动与结构化审计：[`principle-test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · [`playbooks/autonomous-run.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md) · [`playbooks/hillclimb.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md) · [`skills/show-me-your-work/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
