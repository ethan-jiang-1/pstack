# 中间层与执行态：去 How 派活、反官僚委派、探索退路与只追加 Schema

> **核心判断**：两头焊死以后，怎么把活派出去、什么时候先探索再定形、以及长跑完交什么回执，同样遵循同一条公理——**锁目标、锁边界、锁可审计数据 Schema，绝不手写十步散文说明书，也不收千字自夸作文。**

---

## 一、派活契约：5 项必放、3 项必删（`prompting.md`）

给主 Agent 或子代理的 prompt/kickoff 越像简短契约，越容易走出好路径；越像手把手操作手册，越容易漏步或把模型锚死在错误思路上。

### 1. 放进什么 vs 删掉什么

| 必放 5 项（锁死两头与事实） | 必删 3 项（释放中间的 `How`） |
|---|---|
| ① **`goal`**：哪里坏了，或用户要什么结果<br>② **`done check`**：二元可判 pass/fail 的谓词（“做好一点”“跑两小时”不是检查）<br>③ **`proof`**：必须展示的真实证据（真实命令输出、交互录屏、落盘值、前后对照数）<br>④ **`what you already know`**：已握在手里的症状、复现步骤、日志或链接（省去盲搜）<br>⑤ **`real constraints`**：真正改变动作的硬约束（如“先复现不动码”“零行为变更”“先给我审再继续”） | ① **`the how`**：具体怎么分步实现——留出 Agent 找到更短解法的空间<br>② **手写 skill 或步骤清单**：人工重排常会漏掉或打乱既有工作流里的硬检查；仅在明确覆写某一项选择时点名 skill<br>③ **你猜的故障原因**（至少在 Agent 用自己的话复述清问题前别给）——提前亮出猜测会立刻把排查空间缩窄到错误方向 |

### 2. 正反派活改写对照

| 场景 | 烂派活（管死中间 `How` + 两头漏风） | 好派活（锁死两头 + 放手 `How`） |
|---|---|---|
| **排障修复** | “我觉得是 `cache.ts` 没清导致导出为空，你先看 `cache.ts`，再加个空值判空，顺手改下 `export.ts` 里的 retry，最后跑下 unit test 告诉我好了。” | **Goal**：带筛选条件导出 CSV 返回空文件。<br>**Known**：复现命令 `pnpm cli export --filter active`，日志在 `tmp/err.log`。<br>**Constraints**：先用自己的话复述根因并在真实 CLI 上复现，暂不改码。<br>**Done & Proof**：复现先红后绿，贴真实导出文件前 10 行与失败→通过的命令输出。 |
| **结构重构** | “把 `OrderService` 拆成 3 个小类 `Validator`、`Pricer`、`Persister`，按这个目录建文件并把单测 Mock 补全。” | **Goal**：消除 `OrderService` 中跨 4 个文件同步维护的 3 个状态布尔。<br>**Constraints**：公开 HTTP/DB 行为零变更；先锚定行为再动结构。<br>**Done & Proof**：所有行为测试与新旧输出对拍全绿，diff 净删分支而非仅增文件层数。 |
| **过夜自主跑** | “今晚帮我尽量把搜索延迟优化得快一点，顺便把顺眼的代码清理下，早上给我写份详细总结。” | **Goal**：将 `search` P95 延迟较基线降低 ≥40%，且至少完成 8 轮独立假设尝试。<br>**Constraints**：独立 worktree 起步，每轮单假设、不放宽回归门、不要问我确认提交；卡死 2 小时无进展即停并写明阻塞。<br>**Done & Proof**：冻结的压测脚本前后中位数对比、回归全绿、以及只追加的 `decision.tsv` 路径。 |

### 3. 离场前 6 项清单与单行纠偏
- **离场前 6 件套**：① 显式说“我要离开/去睡了”（让 Agent 停止发问）；② 把 done 写成每轮可跑的谓词；③ 指定基线分支开独立 worktree；④ 提前回答它可能停下来问的选择（如“不必等我确认 commit”）；⑤ 要求记只追加决策日志；⑥ 给卡死退出条件。
- **中途跑偏只用一行纠偏**：重申目标（“我说目标是先复现，没让你现在改码”）或直接点名一条既有原则（“执行 `prove-it-works`：给我看真实输出，不是构建日志”）。

---

## 二、子代理反官僚纪律：杜绝中间层私自加戏（`worker.md`）

多级委派里最隐蔽的“中间 `How` 膨胀”，不是人类写出来的，而是子代理为了显得“严谨周全”讨好派活的父代理，在 kickoff 之外私自叠 extra check、额外 review 轮、草稿 PR 或无意义阻塞：

1. **效忠人类操作者，不效忠上游派活代理**：所有规则对每一级子代理生效，只有 kickoff 原文明示覆写时才例外；若该子代理继续派生下级，**必须把同一纪律传递到下级 kickoff 第一行**。
2. **`kickoff` 里的 bar 就是全部 bar**：半步不加，严禁私加检查、门禁、签字或额外评审轮。若 kickoff 未明示 bar，默认门槛仅为“**不比基线更差且通过自身测试**”。
3. **只因当前 head 失败或用户必撞 Bug 阻断**：基线本来就有的老毛病一行带过，绝不借题发挥拦住当前交付。
4. **可逆自决，仅在 4 类不可逆写暂停**：绝不调用向人弹窗提问的工具来逃避可逆工程决定——直接选并写明理由；只在**部署上线、删除数据、强推共享分支、对外发信**这 4 类不可逆操作处停下。
5. **精简交付格式**：PR 一律 ready for review（不开草稿），正文 ≤40 行按固定顺序输出非空节（`Why / What changed / Scope / Tradeoffs / Blast Radius / Verification`），长日志与运行记录外链不灌正文。

---

## 三、什么时候不该急着焊死两头？四条合法退路

“先焊两头、放手中间”不是宗教。遇到下面四种情形，硬焊 Schema 或硬写 Eval 反而制造垃圾，应按规则切换路径：

| 处境 | 为什么不能硬焊两头 | 正确退路 |
|---|---|---|
| **陌生领域 / 交互手感 / 时序未定** | 访问模式与体验偏好还没摸清，重型类型和单测只会锁死错误假设 | 走一次性丢弃 **`prototype`**：在独立 `/tmp/<slug>-proto/` 零框架、零单测、把 2–3 个竞争变体挂同一个切换器下（`exhaust-the-design-space`），用真实观测（截图/耗时/输出）定方向，**定完直接扔掉 scratch 目录**再干净建模实现。严禁对抽象纸面计划跑对抗评审。 |
| **高争议架构且 Eval 写不准** | 强行造一个虚假打分器只会诱导刷分，单靠嘴上争论也定不了型 | 走 **`arena`**：写 3–6 条隐藏评分表 → 多模型独立目录产出 → 异厂商只读盲评 → 通读全量候选选最易扩展底座 → 第一性原理手工嫁接败者最强的 1–2 处设计；若候选剧烈发散，说明题目欠定义，重框定重跑而不折中平均。 |
| **共享包或对外公共 API** | 先写代码再补文档，内部实现细节必泄到调用表面 | **先写面向调用方的 README 或用法教程**，反推最小公开接口与类型，让文档本身成为实现自检的标靶。 |
| **多步迁移 vs 计划内推倒重写** | 两种改造节奏对“中间态能否短暂破碎”要求截然相反 | 常规迁移/批量改用 **`sequence-verifiable-units`**（小步保绿：失败测试→修复、纯减法→重塑、基线→改动）；明确有阶段规划的大重写用 **`outcome-oriented-execution`**（显式声明允许临时破碎的范围、活跃改动区保留高信号检查、放弃一次性兼容胶水，在终态跑全量静态与运行验证）。 |

---

## 四、执行态本身也是数据：只追加 `decisions.tsv` Schema（`show-me-your-work`）

长程或无人值守任务结束时，不要让 Agent 交一篇 2,000 字“我做了哪些伟大工作”的散文总结——散文既容易事后美化，又逼着人类逐段精读。把执行历史也压成机器可检、人类一扫即懂的只追加 TSV：

### 1. 两种标准 Schema
- **通用长程决策轨（`decisions.tsv` 或并发任务 `.audit/<task-slug>.tsv`）** — 固定 6 列：
  `ts`（ISO8601） · `phase` · `decision`（一句话具体动作，无 AI 腔） · `why`（大白话原因，禁术语标签） · `evidence`（**只能是指针**：commit SHA、PR 号、`file:line`、产物/trace/截图路径，**严禁段落**） · `result`（`tests green` / `reverted` / `pixel-diff 0` / `INCONCLUSIVE` / `open`）
- **指标冲刺轨（`hillclimb` 的 `decision.tsv`）** — 固定 9 列：
  `id` · `hypothesis` · `change` · `before` · `after` · `delta` · `tests` · `verdict`（`kept` / `reverted`） · `note`

### 2. 五条防篡改与防注入硬纪律
1. **单行单决策，只记决策点不记流水账**：只记录分叉选择、单元验证结论、转向/回滚及触发因、阻塞与门禁修复（循环类任务每轮一行）；过滤所有杂散制表符与换行。
2. **防表格公式注入**：任何来自生成内容或外部文本的单元格，若以 `=`、`+`、`-`、`@` 开头，必须加单引号前缀转义。
3. **绝对只追加（Append-only）**：写错了决策、判断失误、甚至查出某行编造了事实，**绝不编辑或删除历史行**——一律追加一条覆盖更正行指向真实证据。
4. **跨会话续跑必须打 `phase=start` 界标**：接手已有日志（或另一运行体中途写入后本运行体再次续写）时，先读末行确认区间，首行写 `phase=start` 标明之前非本轮写入的 `ts` 区间，`evidence` 填本轮 agent id（`phase=start` 绝不挪作他用）。
5. **默认本地不提交，按需入库**：默认放工作目录不进 git；仅当改动体量大到审阅者需要完整轨迹才能信任结论时才提交进仓（终端可用 `column -s$'\t' -t decisions.tsv` 速览）。

### 3. 交差前两步终审（核真 + 异厂商冷眼复查）
1. **对照本工作区 transcript 核真本轮区间**：从本轮每个 `start` 行（或首行）走到下一其他运行体的 `start` 行，逐行核对——每行是否对应真实动作？每条 `evidence` 指针是否真实存在且证明该宣称？有没有漏记影响走向的分叉或放弃方案？发现错漏一律**追加更正行**，绝不篡改原行。
2. **异厂商模型只读复查 + `Attention` 收尾**：派另一个模型厂商的子代理只读检查 `decisions.tsv` 与本轮 transcript，专门揪四类隐患——证据薄弱或缺失的决策、transcript 里没跑却宣称过的验证、事后看仓促/扩范围/掩盖症状的选择、人类粗看极易漏掉的缺口。最终回复末尾必附 `Attention` 节，**首行强制写 `reviewed by <model>`**（`No flags` 合法，漏写模型名不合法）。

---

## 五、渐进深挖指针（上游源码）

- **要看派活 5 放 3 删、离场 6 项与单行纠偏原话** → [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md)
- **要核对子代理 9 条反官僚纪律与 PR 40 行格式** → [`skills/poteto-mode/worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md)
- **要看一次性原型、多模型竞优与两种改造节奏的原始条款** → [`playbooks/prototype.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md) · [`arena`](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md) · [`sequence-verifiable-units`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md) · [`outcome-oriented-execution`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-outcome-oriented-execution/SKILL.md)
- **要查 `decisions.tsv` 完整格式、各宿主 transcript 路径与异厂商复查规范** → [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md)
