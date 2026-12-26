# 右头深挖：传统软件行为契约 × 智能体语义防胡说 Eval

> **核心判断**：放手中间的 `How` 只有一个前提——**右头的验收既抓得住真坏，又经得起重写，还防得住作弊与自嗨**。在**传统软件**里，右头靠双编辑行为测、真表面验证与性能基准守住确定性行为；在**智能体系统**里，左头 Schema 只防结构非法、防不住 LLM 语义胡说，因此必须叠加零泄题盲测 Eval、`explain-the-number` 与冻结谓词闭环。

---

## 一、传统软件与确定性周边：双编辑标尺 + 宁要真命令、不要坏单测

先划清什么算“可观察行为”、什么算“内部实现”：
- **可观察行为（必须锁死）**：返回值、调用方用来分支的错误类型（**不是错误提示文案**）、调用方可读回的公开状态、以及**外部系统实际收到的请求/落盘/副作用**。
- **内部实现（严禁锁死）**：私有 helper、内部调用顺序、中间数据结构、临时缓存布局。

对每条新建或存量测试过下面两刀，**两刀全过才保留，过不了直接重写或删除**（`test-behavior-not-implementation`）：

| 标尺 | 假设做出的改动 | 合格反应 | 常见元凶与修法 |
|---|---|---|---|
| **第一刀：破坏行为** | 改错返回值、漏发一次外部副作用、或把副作用发重两遍 | **必须变红** | ① 断言过松；② 期望值由被测代码自算；③ 断言测试自己构造的假数据。<br>**修法**：给具体公开输入，**从需求独立推导出期望值**；每条“绝不发生”必配一条“真实发生”的阳性用例 |
| **第二刀：大改内部** | 拆合私有 helper、调换内部顺序、更换中间结构，外部结果丝毫未变 | **必须全绿** | Mock 内部 helper、断言调用次数/顺序、锁私有字段或错误文案。<br>**修法**：只经公开接口驱动；优先用框架自带真实测试原语（含泄漏/资源回收检查），**只 Mock 本地真跑不起来的外部系统** |

两条配套反教条纪律：
- **宁可不加新测试，也绝不加坏测试（`tdd`）**：只有存在清晰廉价本地测试路径时才写先红后绿回归测；如果为了凑测试必须搭脆 Mock、依赖时序/全局状态、为小修架重基建，直接改用**最贴近真相的可执行命令、目标脚本、浏览器驱动或快照对拍**——真命令比假单测证据更硬。
- **等价迁移显式声明 `bugs included`（`docs/guide/04-design.md`）**：把旧 UI、样式系统或核心引擎迁到新实现且需要逐字节/逐像素对拍时，在契约里明写**连原有 Bug 一并保真**，严禁途中顺手“修顺眼”导致新旧输出失去可比性。

---

## 二、防作弊验收防线 + `explain-the-number` 管一切数字（含 Eval！）

### 1. 真表面验收四红线（`prove-it-works` + `create-verification-skill`）
1. **代理信号零信用**：文件时间戳、构建日志、`tsc` 通过、缓存输出与作者自述全不算 verdict；检查失败时先怀疑观测方法，再判系统故障；能脚本化重跑绝不靠人工肉眼看一眼。
2. **作者 ≠ 裁判**：高风险变更必须由未写码的新鲜上下文（关键改动跨厂商模型）在真实运行面对比基线与 head。
3. **冷启动真表面四不准**：**不把端口监听或 DB 200 当真就绪**（须完成迁移、seed 且首条业务路径可服务）；**不凭名字信 `--dry-run`**（必实测它到底跳过了什么，有无暗发请求/写盘/改 git ref）；**seed 缺前置绝不削弱旅程凑绿**（报红并记 `Gotchas`）；**清理只杀自己启动的 PID 且绝不吞掉证据目录**。
4. **故意破坏验活**：每条新检查、Lint 或形式模型落地后（以及业务大改后复用旧检查前），先**故意改坏目标逻辑的一处关键分支，确认立刻红在预期位置**再撤销破坏。

### 2. `explain-the-number`：没解释清楚的数字就是噪声（性能与 Eval 通管）
无论汇报提速、延迟、吞吐还是 **Eval 得分**，跑前与汇报前必过四关（`principle-explain-the-number` + `benchmark-checklist`）：
1. **跑前写决策门槛与 `noise floor`**：先写明什么结果才会改变决策；一旦轮间波动大于宣称差距，立刻停手判无差异。
2. **问“为什么不是两倍？”找真实 limiter**：性能必须从独立 profile/counters（而非读代码猜测）指出瓶颈并防压测端先打满；同时核对双边生产调优一致、未违背物理/Amdahl 上限、至少 5 轮 A/B 交替复现。
3. **逐项排除“其实测到了别的东西”**：必须用证据排除报错拒单极快、未 await Promise / 未迭代生成器 / JIT 消除、缓存/跳过工作或占端到端份额过小。
4. **Eval 分数专属三追问**：汇报任何 Eval 涨跌幅前必答——① **每次运行真的完成了任务吗？** ② **差距能跨多次独立试验与不同模型站住吗？** ③ **被测场景本身真的重要吗？** 数字必须连同 **`run count + spread + limiter`** 一并给出；缺 limiter、单侧未调优或未核报错与实际执行，一律判 `INCONCLUSIVE`。

---

## 三、智能体系统与概率行为：Schema 合法仍可胡说 → 零泄题盲测 Eval 与人类终审权

确定性周边（传统软件逻辑、Tool 解析器、状态机迁移）全部归第一、二节管；一旦进入智能体概率行为（Prompt / Skill / 工具描述 / 编排策略 / 模型切换），**即使输出 100% 过 Schema 校验，语义仍可能编造或退化**，此时必须上盲测 Eval——按规模裁剪、只加能改变合并决策的对照，但防污染铁律零妥协（`playbooks/eval.md`）：

### 1. 去考场痕（抗观察者效应）
- **10 个考场禁词**：候选可见的任何目录名、文件名、slug 与 prompt 中，严禁出现 `eval`、`test`、`judge`、`experiment`、`rubric`、`score`、`compare`、`benchmark`、`candidate`、`arena`——全部改用自然项目名。
- **有机提问，禁链条诱导**：prompt 写成真实用户自然提问，绝不透露正在测评或存在其他候选；**严禁追问“你用了哪些 skill 或原则”**，改从真实打开的文件记录与产出代码形状核验遵循度。
- **脱敏裁判**：裁判只见中性标签与评分表，绝不见模型名或变体名。

### 2. 实验 6 步与反放弃品味铁律
1. **事前预注册**：冻结待测变体、任务集、确定性检查、剔除规则与晋级线；同 `(task, model)` 格对拍未改基线。
2. **负向控制 + 留一消融**：加**负向控制任务**专抓过度触发与无关膨胀；多条款改动跑最小子集或留一消融，踢掉搭车死条款。
3. **1 次基线试跑（Pilot Baseline）**：放量前先试跑排除天花板效应（全满分）与地板效应（全零分）。
4. **`k >= 2` 独立重复看方差**：随机波动可翻盘时跑多轮报分布区间或 `pass^k`，落在噪底内判 `INCONCLUSIVE`。
5. **先确定性探针，后异厂商双序盲评**：硬行为由探针先裁决；主观维度才写 3–6 条隐藏评分表交**另一厂商模型**单次同尺盲评，成对比较跑 **A/B 互换顺序两轮**（换序翻盘记平局）并查长度偏置；给人读的散文/判断必附脱敏基线 vs 变体成对样本由人盲审。
6. **只审本工作区 transcript，先报全量再报切片，且主控亲读全量产出**：从当前工作区会话目录读日志（禁跨项目全局 glob），核实实验组真读了变体且对照组未偷看兄弟变体/git 历史；存在掉线/未遵循时先报 **intention-to-treat** 全量结果再报按协议切片。**收口硬纪律：主控必须从头到尾亲读每一份候选产出；当你和裁判结论分歧时，先怀疑评分表含糊或模型偏置，再怀疑自己的判断。**（切忌在业务任务中途顺手硬改失常的 skill——单开 PR 独立评测。）

---

## 四、用冻结谓词与灵敏度校验驱动长程/指标闭环

目标清晰、需要多轮探索中间 `How` 时（`autonomous-run` / `hillclimb`），只焊死右头，放手每轮单假设迭代：

1. **冻退出谓词 + 尝试轮数下限**：开跑前写死二元可检谓词；`hillclimb` 必把**目标值与最少尝试轮数下限配对**（如“比基线提升 ≥50% 且至少 10 轮”），防早期运气赢一轮收工。
2. **先证灵敏度再冻结脚本**：拿对比真实工作负载实跑，证明目标用例复现痛点且轻对照能拉开预期差距，并用 `benchmark-checklist` 过筛（脚本必打印错误数与完成工作量、跑中位数而非单次跑），记下基线与全绿回归门后再冻结。
3. **单假设 · 赢过噪声才留 · 败则全回滚**：每轮只改一个有架构机理依据的假设（性能类按性能七口诀由廉到贵排序：别做 → 别重复做 → 少做 → 晚做 → 后台做 → 并发 → 做得更便宜）。越过噪声且回归全绿才按精确文件提交（`git add <files>`，禁 `-A`），否则全量回滚——“也许有用”的微调绝不搭车。
4. **正确性与简洁度压倒数字，平台期不认输**：破坏行为的“提速”必回滚，保持数字不变的简化直接留；连败时换类别、组合准成功、重读源码或打前提，**绝不放宽退出谓词宣胜**；途中挡路的坏工具/抖动验证器开独立小 PR 修完立刻回主谓词。

---

## 五、渐进深挖指针（上游源码）

- **要核对双编辑标尺、宁要真命令不凑坏单测与迁移 `bugs included`** → [`test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) · [`tdd`](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) · [`docs/guide/04-design.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md)
- **要核对 `explain-the-number`、七问基准审计与真表面验证四红线** → [`explain-the-number`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-explain-the-number/SKILL.md) · [`benchmark-checklist`](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md) · [`prove-it-works`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) · [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)
- **要拿零泄题 Eval、人类终审权、无人值守循环与指标爬山完整规则** → [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) · [`docs/guide/09-make-it-yours.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md) · [`playbooks/autonomous-run.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md) · [`playbooks/hillclimb.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md)
