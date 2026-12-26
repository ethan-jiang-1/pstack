# 围绕两头的数据、Schema 与验收做文章，放手中间的 How

> **核心判断**：无论开发**传统软件**还是**智能体系统**，决定上限与稳定性的都不是你把中间步骤教得多细，而是**左头的数据形状与 Schema 边界、右头的不可作弊验收、以及中间把确定性搬进脚本的底座**。在智能体开发里这条定律尤其残酷——**中间模型每 3–6 个月换代，手写的提示词步骤与编排胶水折旧最快，只有焊死在两头的 Data/Schema 与 Eval 跨代复利**；而 **Schema 只防“结构非法”、防不住“语义胡说”**，两头必须同时焊死，缺一头都会漏风。

---

## 一、四条鲜明立场

1. **派活删掉 `How`，但先钉死 `named data shape` 与二元 `done check`**：输入只留目标、可判 pass/fail 的完成谓词、真实产物证据、已知事实与硬约束，删光步骤清单与故障猜测；委派写码前由主控先拍定具名数据形状与组织结构，且 **`kickoff` 写明的 bar 就是全部 bar，严禁子代理私加流程**。
2. **中间不是真空——确定性进脚本，判断靠“命名原则 + 改变了哪个决定”审计**：只要一步工作每次都该同样发生，就写成可重跑脚本或只读 delegate skill（`build-the-lever`），把 Agent 省给真正的判断；判断不用死板步骤管，而是用命名原则拦停并强制回报“它改变了哪一个具体决策”，封死喊口号。**放手跑无人闭环前，必须先满足赢得信任 4 条件，且每阶段有权限拉停产线。**
3. **左头按“短视 Agent 投毒公理”建模：权威 Schema 唯一解析，守卫只为合法状态存在**：把未来每个进仓者当成只看两三个文件、专抄最近例子的失忆 Agent——删旧 API、消灭平行接口与可选字段大杂烩、在边界一次性解析进强类型纯核心。**非法状态绝不用内部 `if` / `try-catch` 吞掉，追到第一次走歪处根治**（`fix-root-causes`）。
4. **右头用双编辑标尺、`explain-the-number` 与零泄题盲测锁行为，长程状态按只追加 Schema 治理**：每条测试过“破行为必红 / 改内部必绿”两刀（宁要真实命令，不硬写脆 Mock 单测）；性能与 Eval 分数缺 limiter 或噪底一律判 `INCONCLUSIVE`；长任务拒绝散文汇报，只交只追加 `decisions.tsv` 与异厂商 `Attention` 复查。

---

## 二、传统软件 × 智能体系统：同一条公理落在这两头

传统软件靠确定性代码跑中间，写脏了偶尔还能靠编译器和老员工经验硬扛；**一旦换成智能体系统（或让失忆的 Coding Agent 长期维护传统软件），中间变成概率型、失忆且善走捷径的执行者**，两头任何一道 Schema 或验收缝隙都会被成倍放大：

| 工程面 | 传统软件（确定性代码仓）把文章做在哪 | 智能体系统（Agent / Tool / Harness / 多代理）把文章做在哪 | 放手什么中间 `How` |
|---|---|---|---|
| **左头：Data & Schema** | 外部输入（HTTP/RPC/CLI/配置/DB）唯一边界解析；权威 Schema 单源派生；构造式类型、状态机与幂等写消灭内部 `if/else` | 四道缝隙全焊 Schema：① 派活五项与结构化回执（`PASS/FAIL/ISSUES/BLOCKED` + 必报字段缺则丢弃）；② Tool 入出参与真表面 `feature map`；③ 上下文传路径指针、独立写目标与内容绑定（如 `git patch-id`）；④ 只追加 `decisions.tsv` 轨迹 | 内部 helper 拆分、具体算法实现、十步 CoT / 散文步骤编排与易过时的提示词微调 |
| **中间底座** | 重复改写/核对/迁移抽成最小可重跑脚本（`build-the-lever`），新旧 API 一波迁清删旧 | 确定性步骤进脚本或只读 delegate skill，把 LLM 省给判断；判断靠命名原则 + “改变了哪个决定”审计；闭环前过 4 条信任前置且每阶段可拉停产线 | 靠 LLM 徒手重复确定性活、多级委派里子代理私自叠 gate/review 轮 |
| **右头：验收与 Eval** | 双编辑标尺行为测（宁要真命令不要坏单测）、冷启动真表面验证、`benchmark-checklist` 性能七问 | Schema 合法仍可能语义胡说 → 叠加确定性探针 + 零泄题盲测 Eval（10 禁词/负向控制/异厂商双序盲评/transcript 核真）+ `explain-the-number` Eval 三追问 + 人类亲读终审 | 锁死内部调用顺序的脆 Mock、要求候选自述用了哪些原则/步骤 |

---

## 三、把中间 `How` 删掉后，它到底迁去了哪？（总路由表）

删掉中间的 `How` 不是放任自流，而是把六类脆弱的过程代码与散文，精准迁往对应的硬资产：

| 你正在删掉的中间 `How` | 它精准迁去哪件硬资产（pstack 原语） | 按分支深挖（同目录） |
|---|---|---|
| 反复靠人或 LLM 重复做的确定性步骤 | **最小可重跑脚本 / codemod / 子代理不可改的 delegate skill**（`build-the-lever`） | [`delegation-and-state-schema.md`](delegation-and-state-schema.md) |
| 跨文件 `if/else`、同步布尔、内部判空与旧兼容层 | **边界权威 Schema + 构造式类型 + 状态机/注册表 + 一波删旧 API**（`model-the-domain` + `correct`） | [`input-data-and-schema.md`](input-data-and-schema.md) |
| 并发写同一文件/状态对象、崩溃后半成品残留 | **按执行者拆独立写入目标 + 幂等差量收敛 + 临时文件原子重命名** | [`input-data-and-schema.md`](input-data-and-schema.md) |
| 派活里的十步 SOP、技能顺序与故障原因猜测 | **先钉 `named data shape` + 5 放 3 删契约 + 命名原则转向审计**（`prompting.md` + `feature.md`） | [`delegation-and-state-schema.md`](delegation-and-state-schema.md) |
| 锁内部调用的脆 Mock、假 Eval 与人工逐行盯梢 | **双编辑行为测 + 零泄题盲测 Eval + `explain-the-number` + 冻结谓词循环** | [`output-behavior-and-evals.md`](output-behavior-and-evals.md) |
| 长跑结束后的千字自我表扬报告 | **只追加 `decisions.tsv` / `decision.tsv` + transcript 核真 + 异厂商 `Attention`** | [`delegation-and-state-schema.md`](delegation-and-state-schema.md) |

---

## 四、最容易搞混的硬分界：放手“实现 How” vs 锁死“验收不失真”

| 维度 | 大胆放手：**实现怎么走（Implementation How）** | 绝不放手：**验收本身防作弊（Verification Integrity）** |
|---|---|---|
| **典型内容** | 选用什么算法、内部 helper 怎么拆、重构走哪条中间路径、循环里每轮先试哪个机理假设 | 作者与裁判物理隔离、真实运行面取证、Eval 去考场词与防污染、测量脚本先证灵敏度与 limiter、禁放宽谓词 |
| **干预效果** | 管得越细，越用当下局部视野封死 Agent、催生脆弱过程分支与官僚步骤 | 放得越松，Agent 越会沿阻力最小路径向代理信号、弱断言或考场提示过拟合刷绿 |
| **唯一红线** | 只要数据形状定清、确定性已入脚本且外部行为不破，中间越简洁越好 | 只要出现作者自审发绿、缺 limiter/噪底、跳过负向控制或留“也许有用”搭车改动，立刻判 `INCONCLUSIVE` 或回滚 |

---

## 五、六个“正在中间 How 里空转”的红灯诊断镜

撞见下面任意一条，立刻停下来修两头或补脚本底座，别继续往中间糊泥巴：

1. **每加一个小需求，就在 `if/else` 多拼分支、加第二个同步布尔，或在内部顺手加 `if (!x) return` 吞掉非法态** → 跳过了左头状态机与边界解析，正在用守卫藏 Bug。
2. **明确是确定性重复动作，却放给 LLM 每次手做或开多子代理 fan-out 硬扛** → 违反 `build-the-lever`；把脚本写出来，把模型留给判断。
3. **Prompt / Skill 里写满“先查 A、再调 B、然后判断 C”，或提前塞进用户猜的故障原因** → 正在用脆弱散文与锚定猜测封死解法空间。
4. **Agent 回复里一口气点名五条原则，却说不出任何一条到底改变了哪一个具体决定** → 喊口号表演，未真实应用原则。
5. **一重构内部实现，单测成片飘红；或改坏一行关键落盘、Eval 分数缺 limiter 与噪底，却依然宣布通过** → 右头要么锁死了 `How`，要么在对着代理信号刷绿。
6. **没手跑过一次、也没让中间阶段有权拉停产线，就急着开过夜无人循环** → 信任前置未齐，只会成倍加速产出未核验垃圾。

---

## 六、四道真实失灵边界与三笔真账（不神话银弹）

1. **探索期过早形式化**：访问模式与交互手感还没看清时，绝不提前焊死重型 Schema 与全套 Eval——pstack 刻意不设“纸面规划 skill”（**用代码规划**），先在独立 scratch 跑一次性丢弃 `prototype` 看清形状，扔掉后再焊死两头。
2. **品味与无先例架构写不出可靠 Eval**：改用带统一切换器的原型凭观测拍板，或走 `arena` 盲评底座 + 手工嫁接亮点；**主控必须亲读每一份候选产出，与裁判分歧时先怀疑评分表而非先怀疑自己判断**。
3. **不可逆一次性高危决策（如金融、医疗等无法回滚的事前审批链）**：这套靠“小步可验 + 事后审计轨迹 + 可回滚”建立信任的范式并不覆盖，必须外挂人工事前审批。
4. **必须认清的三笔真账**：这套打法慢且贵——你得同时付**多模型验证的 token 账**、**搭建真表面 `verify-<app>` 与灵敏度校验脚本的前置基建账**、以及**团队具备测试/类型/rebase 基本功的门槛账**；改个文案或琐碎小修，直接轻量做完，不上重武器。

---

## 七、渐进深挖指针（撞到具体分支时按需打开）

- **左头（防短视 Agent 投毒、守卫合法性、边界 Schema、构造式建模、并发幂等与多语言落点）** → [`input-data-and-schema.md`](input-data-and-schema.md)
- **右头（双编辑标尺、宁要真命令不要坏单测、`explain-the-number` 管 Eval、盲测与冻结谓词）** → [`output-behavior-and-evals.md`](output-behavior-and-evals.md)
- **中间底座与执行态（`build-the-lever`、5 放 3 删改写、命名原则审计、赢得信任 4 条件与 `decisions.tsv`）** → [`delegation-and-state-schema.md`](delegation-and-state-schema.md)
- **源码级边角细则、跨 Harness 降级补救与 3 把反问刀** → [`ideas-and-source-map.md`](ideas-and-source-map.md)
- **直读上游英文原条款** → [`poteto-mode/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) · [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`build-the-lever`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md) · [`explain-the-number`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md)
