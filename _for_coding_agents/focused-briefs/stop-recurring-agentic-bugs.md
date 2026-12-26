# Focused Brief — 根治业务仓与 Agentic 系统边角 Bug 反复复发（单文件自包含）

> **什么时候只看这一页**：当你面对一个反复修补却不断复发边角 Bug 的代码仓（尤其是带 Tool / State / Prompt 的 Agentic 系统），想彻底打破“局部打地鼠 → 往文档补两句软提醒 → 下周换个角落复发”死循环时，直接单用这一页。本页零本地依赖、可直接拷走使用，不依赖 Cursor 或安装 pstack。

## 一、先守四条硬底线

1. **先分轨，不把确定性故障当 Prompt 问题修**：先问“把 LLM 换成一个人按同样接口填参数，这个 Bug 还会把系统搞崩吗？”只要会，就属于确定性周边，必须锁进架构、类型、Lint 或行为测试，严禁用改 Prompt 敷衍。
2. **禁止默认滑回写文档交差**：凡想往 `AGENTS.md` / Prompt 加提醒文字，必须先逐层书面说明为什么架构、类型、Lint 和行为测试都封不住；跳过文档不会有任何东西失败。
3. **同一前提连败 2 次立刻停手打前提**：两个共享同一假设的修法都倒在同一道门前，严禁写第 3 个补丁。
4. **未见过真红的门禁绝不上线**：每条新加的类型/Lint/测试/探针，必须先在真实历史故障或最小破坏改动上跑出预期红灯，再修复跑绿；检查生效后立刻删掉文档里重复提醒同一件事的文字。

## 二、怎么拆、怎么修（`correct` 四阶 + `eval` 概率轨的 L1–L5 组合分流）

> 说明：上游 `correct` 本身是 4 阶（架构 → 类型/Lint → 测试 → 文档）；面对 Agentic 系统，这里把纯 LLM 概率轨单列为 L4，合成 L1–L5 五层自上而下分流。

### 第一步：按根因归类，追到第一次做错决定的位置
- 先扫近期 commit、revert、review 评论与替绕路辩解的注释，把孤立症状按**共同根因**归并成错类（同类错满 **2 次**即成一类）。
- 追到系统第一次走歪的位置；在下游加 `if` 判空或 `try/catch` 吞掉本不该出现的非法状态，是在藏 Bug 不是修 Bug（只有状态本身合法，守卫才算修复）。

### 第二步：确定性轨道（L1–L3：周边代码 / 状态 / Tool 契约 / 并发）
- **L1 架构重切**：用互斥联合类型/状态机消灭多布尔散落组合；外部输入（LLM JSON、Tool 返回、webhook）只在最外层边界解析校验一次，内部全信强类型；引入新内部 API 后**一波迁清全部调用方并立即删旧入口与死代码**，堵死短视 Agent 抄旧例子的通道。连错 2 次先写出共享前提，设计“前提为假时观测截然不同”的实跑检验并看**失败分布**，前提被证伪即按第一天重切边界。
- **L2 类型与 AI 友好 Lint / CI**：让坏代码编不过；编得过的坏写法加自定义 Lint/CI 规则，**报错信息直接点名应改用的文件、类型或函数**。存量违规多时先只对 `git diff` 新增行报红（只降不升）当天落地；临时豁免只准写在违规行并带齐**原因 + 到期日 + 人类审批人**。
- **L3 行为测试与真实运行面驱动**：测试只断言外部可观察行为（重构内部不碎、行为坏了必红）；涉及端到端链路时驱动真实 CLI/API/UI 并核验落盘或 DB 等真实副作用，不用全 Mock 单测替代。

### 第三步：概率性轨道（L4：纯 LLM 规划、工具选择、长程遗忘）
- **建防泄题探索样本**：候选可见目录、文件名与 prompt 严禁出现 `eval` / `test` / `judge` / `rubric` / `score` / `benchmark` / `candidate` / `arena` 等考场词，严禁追问候选“你用了哪些规则”。
- **看稳定性与负向回归**：自动化确定性探针优先判硬指标；主观维度交**异厂商模型**盲评（互换 A/B 顺序抵消位置偏置）；随机性会翻盘时多轮独立重复报 `pass^k` 与分布区间，并配**负向控制任务**防改坏无关场景。
- **只审本工作区原始记录**：核实规则是否真被打开、有无偷读 git 历史或兄弟分支，先报全量分配结果（intention-to-treat），再报剔除后切片。

### 第四步：规则减法与对照表收口（L5）
- 在仓库指令文件维护《规则 ↔ 强制手段》表：没强制手段的规则一旦复发，同一改动内直接升维；错误已物理不可能发生时，删掉原文字规则。

## 三、主动留白

- **只出现过 1 次的偶发小错**：干净修掉并补最小回归测试即可，不必每次单 Bug 都触发全仓架构大扫荡。
- **探索期未定型代码**：方向还没稳定前容忍局部试错，等接口边界定型或同类错复发第 2 次再上硬门禁。

## 四、可选深挖（上游 pstack GitHub 源码）

- [`skills/correct/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`skills/principle-attack-the-premise/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · [`skills/principle-encode-lessons-in-structure/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) · [`skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · [`skills/poteto-mode/playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
- 完整系统治理上下文可另取同套稳态包 `03-anti-entropy-and-harness`。
