# 中间底座与执行态：脚本杠杆、去 How 派活、命名原则审计与只追加 Schema

> **核心判断**：pstack 敢把中间的 `How` 从 prompt 里删掉，不是赌模型永远灵光一现，而是因为四样东西接住了中间——**确定性工作进了脚本、判断靠命名原则审计、放手前过 4 条信任前置与拉停产线、执行历史进了只追加 Schema**。

---

## 一、确定性搬进脚本，判断留给 Agent（`build-the-lever`）

“放手中间 `How`”最常见的反面误用，是把本来每次都该以同样方式执行的确定性动作（批量改写、迁移核对、数据抓证、重复检查）放给 LLM 每次自由发挥，甚至开多子代理 fan-out 硬扛。pstack 的硬原则是：**如果脚本每次都能做同一件事，就用脚本，把 Agent 省给真正的判断。**

- **触发门槛是非琐碎（triviality），不只是大批量**：除了寥寥两三处一眼看完的小改，一律造最小工具（codemod、校验脚本、生成器或诊断探针）——**绝不造通用框架**。
- **确定性工具打爆 fan-out**：先手做第一个单元看清形状 → 写出可安全重跑的最小脚本 → 在第一个单元上重跑验真再放量。只有确需并发 fan-out 时，把**操作配方、验证契约与边界围栏写成一份子代理只读、不可篡改的 skill**。
- **防伪检验**：工具本身就是审阅者可重跑的证明；**如果 diff 里没有产出脚本、codemod、生成器或 delegate skill 文件，就等于没用 `build-the-lever`**（跨会话有价值的直接提交入库）。

---

## 二、派活契约（5 放 3 删）+ 命名原则反口号转向

### 1. 派活 5 项必放、3 项必删（`prompting.md` + `feature.md`）

| 必放 5 项（锁死两头与事实） | 必删 3 项（释放中间实现 `How`） |
|---|---|
| ① **`goal`**（含写码前主控已拍定的 **`named data shape`** 与组织结构）<br>② **`done check`**：二元可判 pass/fail 谓词（“做好一点”“跑 4 小时”不是检查）<br>③ **`proof`**：必须展示的真实证据（命令输出、录屏、落盘值、前后对照数）<br>④ **`what you already know`**：现成症状、复现步、日志或链接<br>⑤ **`real constraints`**：真正改变动作的硬约束（“先复现不动码”“零行为变更”“`bugs included`”） | ① **`the how`**：具体分步实现指令——把最短路径留给 Agent<br>② **手写 skill 或步骤清单**：人工重排常丢掉既有流程里的硬检查；仅覆写某一步时点名 skill<br>③ **你猜的故障原因**（至少在 Agent 用自己的话复述清问题前别给）——提前给猜测会立刻把搜索窄死在错方向 |

### 2. 正反派活改写对照

| 场景 | 烂派活（管死中间 `How` + 两头漏风） | 好派活（锁两头与形状 + 放手 `How`） |
|---|---|---|
| **排障修复** | “我觉得是 `cache.ts` 没清导致导出为空，先看 `cache.ts` 加判空，再改 `export.ts` retry，跑单测告诉我。” | **Goal**：带筛选导出 CSV 返回空。<br>**Known**：复现 `pnpm cli export --filter active`，日志 `tmp/err.log`。<br>**Constraints**：先用自己的话复述并真表面复现，暂不改码。<br>**Done & Proof**：复现先红后绿，贴真实导出前 10 行与命令输出。 |
| **结构重构** | “把 `OrderService` 拆成 `Validator`/`Pricer`/`Persister` 三个类并补全 Mock 单测。” | **Goal**：用单一显式状态机替换 `OrderService` 跨 4 文件同步的 3 个状态布尔。<br>**Constraints**：公开 HTTP/DB 行为零变更；先锚定行为再动结构。<br>**Done & Proof**：行为测与新旧输出对拍全绿，diff 净删分支而非仅增层数。 |
| **过夜自主跑** | “今晚尽量把搜索优化快点，顺便把顺眼代码清了，明早写详细总结。” | **Goal**：`search` P95 较基线降 ≥40% 且至少 8 轮独立假设。<br>**Constraints**：独立 worktree 起步，每轮单假设、不放宽回归门、不必等我确认 commit；卡死 2 小时即停写阻塞。<br>**Done & Proof**：冻结脚本前后中位数、回归全绿、只追加 `decision.tsv` 路径。 |
| **智能体 / Skill 改造** | “在 review skill 里加三段加粗 `MUST` 提醒检查数据库迁移，跑一遍问它有没有遵守，顺手改在当前业务分支里。” | **Goal**：更新评审 skill 使其稳定捕获漏写的数据库迁移，同时不拖慢无关 PR。<br>**Constraints**：单开独立 PR；按盲测 Eval 对拍未改基线 + 1 个无迁移负向控制任务，路径与 prompt 零考场词。<br>**Done & Proof**：确定性探针结果、异厂商双序盲评、脱敏成对样本与本工作区 transcript 读取核真。 |

### 3. 命名原则转向 + 反口号审计义务（`docs/guide/08-principles.md` + `poteto-mode/SKILL.md`）
为什么 pstack 不用步骤规则管判断，而是把 24 条判断做成按需点名的原则？
- **规则拿走判断权，名字保留判断权**：写“必须做 X”让执行者盲从出错；点名 `subtract before you add` 或 `prove it works` 只把它拦停在决策点上逼它做取舍——而且刻意保留彼此冲突的原则（如 `laziness-protocol` 对抗 `redesign-from-first-principles`），**有张力才逼出真实思考**。
- **反表演审计硬义务**：每次回复必须**点名真正影响决策的原则 + 写明它改变了哪一个具体选择**（且只准引用本会话真读过全文的条款）。**只喊原则名却说不出它改变了哪个决定 = 喊口号破绽**，直接识破假严谨。
- **离场 6 件套与单行纠偏**：离场前给全——停问信号（“我要去睡了”）、可循环谓词、独立 worktree、预答确认项、只追加日志、卡死退出条件；中途跑偏只需一行重申目标或点名原则。

---

## 三、子代理反官僚 + 放手闭环前的“赢得信任 4 条件”

### 1. 子代理反官僚纪律（`worker.md`）
多级委派里最隐蔽的中间膨胀，是子代理为讨好父编排器私自叠 gate、加 review 轮或用提问卡住流程：
1. **效忠人类操作者并逐级传递**：规则对每一级生效，派生下级必须在 kickoff 第一行延续同一约束。
2. **`kickoff` 的 bar 就是全部 bar**：半步不加；未明示 bar 时默认门槛仅为“**不比基线更差且通过自身测试**”。
3. **只因当前 head 失败或用户必撞 Bug 阻断**：基线原有毛病一行带过。
4. **可逆自决，仅 4 类不可逆写暂停**：绝不弹窗请示可逆工程选择——直接定并写明理由；只在**部署上线、删除数据、强推共享分支、对外发信** 4 处停下。

### 2. 放手跑自治循环前的“赢得信任 4 条件”与“拉停产线”（`docs/guide/07-overnight.md`）
把一个还没赢下信任的循环放出去跑整晚，只会把未核验垃圾按迭代次数复利放大。**下面 4 条全满足才准放手，否则只准盯着跑**：
1. 你至少亲手跑过一次（或全程旁观 Agent 跑过一次），清楚“真好”长什么样；
2. Agent 手里已经握有你自己会用的全部工具与信号（真表面验证 skill、profiler、日志）；
3. **每个中间阶段都能证明自己的产出，且有权拉停产线（stop the line）**——分诊可判预期行为、复现可判无法复现、修补可判风险过高，把坏货拦在成本最低的当前阶段，每阶段向下游移交真实产物证据；
4. 你已经读过几轮 transcript，并把反复出现的失败固化成了工具、skill 或硬检查。

---

## 四、用代码规划（无规划技能）：四条不该过早焊死两头的退路

pstack **刻意不设抽象规划 skill**（*"You plan through code"*，`docs/guide/04-design.md`）——纸面计划只会被评审员拿来发明现实里不发生的假想风险。遇到以下四境按规则切换：

| 处境 | 为什么不能硬焊两头 | 正确退路 |
|---|---|---|
| **陌生领域 / 交互手感 / 时序分叉** | 访问模式与体验偏好未定，重类型和单测只会锁死错假设 | 一次性丢弃 **`prototype`**：独立 scratch 目录零框架、零单测，把 2–3 个竞争变体挂统一切换器（`exhaust-the-design-space`），用观测（截图/耗时/输出）拍板，**定完直接扔掉 scratch** 再干净实现。 |
| **高争议架构且 Eval 写不准** | 假打分器诱导刷分，嘴上争论定不了型 | **`arena`**：藏起 3–6 条评分表 → 多模型独立产出 → 异厂商盲评 → 主控亲读全部候选选最易扩展底座 → 第一性原理手工嫁接败者最强 1–2 处；剧烈发散说明题目欠定义，重框定重跑。 |
| **共享包或对外公共 API** | 先写码必把内部细节泄到表面 | **先写面向调用方的 README / 教程**，倒推最小公开接口与类型，让文档成为实现自检的标靶。 |
| **渐进迁移 vs 计划内大重写** | 对中间态能否短暂破碎要求相反 | 常规迁移/批量改用 **`sequence-verifiable-units`**（小步保绿：红测→修、减法→重塑、基线→改动）；有明确阶段规划的大重写用 **`outcome-oriented-execution`**（声明临时破碎范围、活跃改动区保高信号检查、省去一次性兼容胶水，终态全量静态与运行验证）。 |

---

## 五、执行态本身也是数据：只追加 `decisions.tsv` Schema（`show-me-your-work`）

拒绝长跑结束后的千字自我表扬报告——把执行历史压成机器可检、人类一扫即懂的只追加 TSV：

- **通用长程轨（`decisions.tsv` 或并发 `.audit/<task-slug>.tsv`）— 6 列**：`ts`（ISO8601）· `phase` · `decision`（一句话具体动作，无 AI 腔）· `why`（大白话原因，禁术语标签）· `evidence`（**只能是指针**：SHA / PR / `file:line` / 产物或截图路径，禁段落）· `result`（`tests green` / `reverted` / `pixel-diff 0` / `INCONCLUSIVE` / `open`）。
- **指标冲刺轨（`hillclimb` 的 `decision.tsv`）— 9 列**：`id` · `hypothesis` · `change` · `before` · `after` · `delta` · `tests` · `verdict`（`kept` / `reverted`）· `note`。
- **五条防篡改硬纪律**：① 只记决策点（分叉、单元验证、转向/回滚及触发因、阻塞、修门禁），过滤杂散制表符与换行；② 单元格若以 `=`、`+`、`-`、`@` 开头，加单引号前缀防表格公式注入；③ **绝对只追加**——写错或编造绝不改删历史行，一律追加覆盖更正行；④ 跨会话续跑先读末行，首行打 `phase=start` 标明之前非本轮写入的 `ts` 区间，`evidence` 填本轮 agent id（`start` 不作他用）；⑤ 默认本地不入库，体量大到审阅者需轨迹才提交（终端 `column -s$'\t' -t decisions.tsv` 速览）。
- **交差前两步终审**：① 对照本工作区 transcript 核真本轮每个区间（动作真实、指针可解析、补记遗漏分叉，错漏仅追加更正行）；② 派**另一厂商模型**只读复查轨迹与 transcript（专抓弱证据、未实跑宣称、事后仓促/扩范围选择与粗看易漏缺口），最终回复末尾必附 `Attention` 节且首行写 **`reviewed by <model>`**（`No flags` 合法，缺模型名不合法）。

---

## 六、渐进深挖指针（上游源码）

- **要核对确定性脚本杠杆、派活 5 放 3 删与子代理反官僚原话** → [`build-the-lever`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-build-the-lever/SKILL.md) · [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) · [`worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md)
- **要读“赢得信任 4 条件 / 拉停产线”“命名原则审计”与“用代码规划”的原始指南** → [`docs/guide/07-overnight.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) · [`docs/guide/08-principles.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/08-principles.md) · [`docs/guide/04-design.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md)
- **要核对探索退路、两种改造节奏与只追加 `decisions.tsv` 审计协议** → [`playbooks/prototype.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md) · [`arena`](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md) · [`sequence-verifiable-units`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md) · [`outcome-oriented-execution`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-outcome-oriented-execution/SKILL.md) · [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
