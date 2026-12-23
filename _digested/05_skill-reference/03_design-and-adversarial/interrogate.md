# `interrogate`

> 源码：[`skills/interrogate/SKILL.md`](../../../skills/interrogate/SKILL.md)
> 调用：**U**（user-invoked，只有人能触发）
> 索引：[技能索引](../README.md) · [系统总览](../../01_system-architecture/README.md)

## 一句话

多模型对手在各自独立 worktree 里试图用真实运行打破改动或设计；只有经主流程重跑证实失败且破坏意图的发现才留进 `Findings`，风格、命名与未运行的猜测全部丢进 `Dropped`。它只报告，绝不自动改代码。

## 它解决什么

AI 代码评审最常见的两种失效正好对称：要么单模型与作者共享盲点一路放行，要么多模型产出几十条关于风格、命名和“以后万一扩展”的嘴炮意见，把真正会炸的 bug 淹没在噪音里。

0.15.51 的 `interrogate` 彻底舍弃了旧版“只读 rubric 打分 + 四桶分拣”的文字评审模式，直接转成**实跑证伪（Falsification-only）**：拿不出失败命令和打印输出的意见，连上桌的资格都没有；但同时公开各对手被丢弃的条数和理由，防止过滤变成黑盒。

## 核心机制

### 1. Frame：锁定范围与意图

- 范围默认是当前分支从与 base 分支的 merge base 到工作区的全部 diff；若用户点名特定范围则按用户所指。
- 用 [`in-your-own-words`](../../../skills/in-your-own-words/SKILL.md) 从用户消息、commit 与 PR 描述中复述意图；**意图不清时必须先问人**，不让对手基于猜测攻击。

### 2. Fan out：复用 `arena` 隔离机制并发攻破

直接复用 [`arena`](../../../skills/arena/SKILL.md) Phase A 第 3–4 步与 Phase B 的隔离扇出，做四处替换：

1. 读 `interrogate reviewers` 行替代 `arena runners`（默认面板 `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh`）；
2. 把范围内**未提交的工作区改动**一并拷贝进每个对手的独立 worktree；
3. 每个对手统一以 `generalPurpose` 派出（不被 `poteto-agent` 覆盖）；
4. Brief 只有一条铁律：**打破这个改动，每条发现必须用针对真实代码的运行来证明**（失败测试、复现脚本或展示错误行为的命令输出；针对设计或计划则跑原型或探针）。必须回报标题、精确命令、实际输出与意图要求的输出；**凡未实际运行的内容（风格、命名、结构偏好、依赖未来改动才成立的风险）一律不报**；`no findings` 是完全合法的结果。

### 3. Verify：跳过投票择一，主流程逐条重跑验真求并集

按 `arena` Phase F 对每条发现**重跑其精确命令**：

- 只有输出确实显示失败、且该失败确实破坏意图，才保留进 `Findings`；
- 其余全部丢入 `Dropped`；
- 共享同一根因的发现合并为一条，同时记下哪些对手各自发现。

源码明确说明为什么跳过 `arena` 的 C/D/E 阶段（打分、择一、移植）：不同对手会发现不同缺陷，所以评审保留所有被运行证实的发现并集，而不是挑某一个对手的清单。

### 4. Output：固定三节，绝不自动改代码

- **Intent**：复述的意图。
- **Findings**：每条被证实发现的命令、输出、破坏意图的方式、发现对手；无幸存项时明确写 `no verified findings`。
- **Dropped**：每个对手被丢弃的数量及理由。

## 设计意图

- **用运行失败替代主观品味争论。** 风格和命名偏好无法客观裁决；一个可复现的失败命令没有争辩空间。
- **对抗信号来自异模型家族 + 独立 worktree。** 不同家族错误相关性低，独立 worktree 允许对手自由写临时复现脚本而不污染主工作区。
- **求并集而非投票。** 只要一个对手跑出了真实崩溃，即使另两个对手没发现，也绝不能被多数票淹没。
- **公开 `Dropped` 是防误杀机制。** 把被过滤掉的条数与原因摊开，人可以在必要时推翻主流程的裁决。
- **只拆不修。** 裁判不顺手改代码，避免修复动作绕过独立验证门。

## 依赖关系

- **上游**：`poteto-mode` 将“有争议的设计”路由至 `interrogate`；`feature` 第 7 步在设计有争议时调用；`bug-fix` 第 2 步确认机制后可扇出。
- **复用**：`in-your-own-words`（复述意图）；`arena` Phase A steps 3–4、Phase B（隔离扇出）与 Phase F（重跑验真）。
- **共享**：设置文件的 `interrogate reviewers` 行；[模型角色](../../02_core-mechanisms/model-diversity.md) 与 [Subagent 与 kickoff](../../02_core-mechanisms/subagent-topology.md)。
- **对照**：`arena` 产出多份候选并择优移植，`swarm` 做分片覆盖或竞速，`interrogate` 专做实跑证伪评审。

## 使用边界

- **它绝不自动改代码。** 源码开头明文 `Report the findings. Do not apply fixes.`
- **它不替你审“意图本身对不对”。** 意图在 Frame 阶段就被冻结；目标错了，评审只能证明执行符合错误目标。
- **依赖可运行环境。** 无法在独立 worktree 里跑复现脚本或探针的项目，实跑证伪会大幅退化。
- **高成本。** 多模型 × 独立 worktree + 主流程全量重跑，只适合高风险 diff、公共接口或争议改动，不适合普通小修。
- **非运行类长期债务不在范围内。** 可维护性、架构腐化或命名噪音需交给 `architect`、`no-comments` 或人工评审，不能指望 `interrogate` 兜底。

## 关键洞察

1. **0.15.51 的重写是范式跃迁：** 从“读代码写评论再分四桶”彻底转向“独立 worktree 实跑证伪”，用一条硬约束根治了 AI 评审的嘴炮顽疾。
2. **并集语义防少数真相被淹没：** 故意跳过 `arena` 的打分择一，让单个对手跑出的真 bug 也能直接晋级 `Findings`。
3. **未提交改动一并进 worktree：** 让你在 commit 或开 PR 之前就能对本地工作区做对抗施压。
4. **`Dropped` 与 `Findings` 同等重要：** 读报告时扫一眼 `Dropped`，防止真正有价值但一时没写成复现脚本的预警被静默吞掉。
