# `no-prose`

> 源码：[`skills/no-prose/SKILL.md`](../../../skills/no-prose/SKILL.md)
> 调用：**U**（user-invoked，只有人能触发）
> 索引：[技能索引](../README.md) · [用约束代替重复纠正](../06_evolve-and-automate/correct.md)

## 一句话

对 agent 可见的非结构化 prose 逐条 claim 做盘点：能强制执行的搬进 code、type、lint 或 test，搬不动的必须通过盲法 ablation（消融）证明价值，过不了预注册门槛就删。

## 它解决什么

仓库里面向 agent 的文本会不断累积：`AGENTS.md`、`CLAUDE.md`、`.cursor/rules/**`、`.cursor/skills/**`，以及架构与 spec 文档。这些文本不是说明，而是指令——[`docs/guide/09-make-it-yours.md`](../../../docs/guide/09-make-it-yours.md) 把理由写得很直白：一句没用的句子会变成未来某个 agent 照着执行的规则，所以 agent-facing prose 的门槛高于人类 prose。

`no-prose` 处理的是存量，而不是一次新的纠正。它和 [`/correct`](../06_evolve-and-automate/correct.md) 的分工在 [`poteto-help`](../../../skills/poteto-help/SKILL.md) 里被明确写成：`correct` 从反复出现的 agent 错误出发编码修复；`no-prose` 自上而下审计已有的 docs、rules 和 skills，删除过不了盲测的 prose。

它的判断粒度是单个 claim，不是整个文件（[Inventory and classify](../../../skills/no-prose/SKILL.md#1-inventory-and-classify)）。一份整体有用的文档里可以有三类句子：复述代码或类型的、可机械强制的、以及不可还原的判断；只有第三类有资格留下，且仍要过测。

## 核心机制

### 1. 盘点并逐条分类

[Inventory and classify](../../../skills/no-prose/SKILL.md#1-inventory-and-classify)：列出 scope 内每个非结构化 agent-facing 文件，包括 `AGENTS.md`、`CLAUDE.md`、`.cursor/rules/**`、`.cursor/skills/**` 和架构或 spec 文档。多文件审计要记录每个文件编辑前后的 byte size（字节数）与总字节数。每个 claim 归入三类之一：复述 code 或 types；可机械强制；不可还原的判断。

### 2. 先强制，再删死文本

[Enforce first and delete dead prose](../../../skills/no-prose/SKILL.md#2-enforce-first-and-delete-dead-prose) 在动任何 prose 之前先应用 [`principle-encode-lessons-in-structure`](../../../skills/principle-encode-lessons-in-structure/SKILL.md)，然后按四条执行：

- 删除复述 code、types、package scripts，或已有 linter / compiler 检查所强制的 claim。
- 把 scope 内其余可机械强制的 claim 转成 types、typed APIs、错误信息点名替代物的 lints，或 tests。每条新检查都要先在真实违规上失败，然后**完整删除**被替代的 prose；检查旁边不留重复文本。
- 不因为"一个尚未检查、尚未编辑的代码草图"就删除 operational、runtime 或 security 规则；这些 guardrails（护栏）要保留到真实强制代码存在并通过验证。
- 把 `AGENTS.md`、`CLAUDE.md` 这类 always-on 根文件缩到"检查抓不到的幸存句"。任务特定的判断放进按需加载的 skills 或 path-scoped rules，不要搬进常驻根文件。

源码同时给了提前停止条件：零 prose 幸存，或审查的是一个短文件且幸存者只是简短的、不可编码的 operational / policy guardrails，就停在第 2 步，简短回复，不加 ablation 小节、不做 byte-count 仪式。如果调用者只要审计、而已经跨多个文档做了修剪，结尾给一句指向第 3 步的下一步即可，不要用一份没跑过的计划填充回复。

### 3. 对幸存 prose 跑盲法 ablation

[Run a blinded ablation eval](../../../skills/no-prose/SKILL.md#3-run-a-blinded-ablation-eval-on-surviving-prose) 要求按 [`poteto-mode` 的 Eval playbook](../../../skills/poteto-mode/playbooks/eval.md) 处理 blinding（盲法）与评分卫生：

1. 从仓库选 1–2 个有代表性的真实任务，每个都有客观 rubric（评分细则）和自动化 stress 或 probe 测试。
2. 在跑任何 arm（实验臂）之前预注册 prune rule（删除规则）。源码给的例子：除非较大文本集的中位数比小的高至少 2 分且没有 probe 回归，否则删掉大集。
3. 每种条件跑 3 个全新的隔离重复，落在只差被测文本的干净 commit 上。条件 A 有完整当前 instructions 与 skills；B 只有 domain-only instructions；C 只有最小根 instructions，零 skills、零额外文档。
4. 审计每次运行的原始 transcript，找实际的 file opens 与 leaks：区分 agent 真打开的文件和仅仅躺在 system prompt 里的文件；标出任何跨条件读取 git history、sibling branches 或其他 runs 的行为。
5. 只对 blinded diffs 与构建产物评分。评分前剥掉 branch names、commit SHA、agent notes；用自动化 probe tests 加一个来自其他 vendor 的独立 judge model；成对比较要交换顺序以抵消位置偏差。

### 4. 报告、按规则修剪、把失败编码

[Report, prune by the rule, and encode failures](../../../skills/no-prose/SKILL.md#4-report-prune-by-the-rule-and-encode-failures)：

- 报告 A、B、C 三条件的计分卡：中位数、重复间散布、probe 通过率、编辑前后的 byte sizes。
- 列出每个从未被打开过的 doc 与 skill、transcript 或产物里发现的每个 leak 与 blinding 缺陷、以及额外文本帮助或伤害的每个 case。
- 删除每个过不了预注册 prune rule 的 doc、rule 或 skill；不为留下的 prose 找理由。
- 把跨重复复现的失败模式转成 test、type 或 lint，而不是新增 prose。

## 设计意图

- **按 claim 分类，不按文件。** 整份文档的"有用"不能保护其中复述代码的句子；粒度决定了能删掉多少。
- **先强制后删除。** 可编码的规则留在文字里，就只剩读者自觉；源码的顺序要求先把规则变成会失败的东西，再删文本。
- **替换前先看检查变红。** "在真实违规上失败"防止用一条永远绿的检查换掉一段 prose，这与 `create`、`correct` 的"没失败过的检查没有证明力"是同一条标准。
- **guardrail 例外是硬约束。** operational、runtime、security 规则在没有真实强制代码前不能删；这把"快速清扫"限制在可验证的范围内。
- **常驻文本按任务收费。** always-on 根文件对每个任务都占用注意力，所以任务特定的判断被推到按需加载或 path-scoped 的位置。
- **用对照臂而不是作者直觉判断文本价值。** 盲法、预注册、三次重复、独立 vendor judge，把"这段文档有没有用"变成可测命题；条件 C（零 skills、零额外文档）是下界对照。
- **失败模式回写成检查。** 重复出现的问题变成 test、type 或 lint，而不是一段新的说明；这与 skill 的主题一致，也避免下一次审计再删同一段话。
- **记录 byte size。** 删除量可核对，避免"感觉精简了"。

## 依赖关系

- **上游**：[`principle-encode-lessons-in-structure`](../../../skills/principle-encode-lessons-in-structure/SKILL.md) 是第 2 步之前的必读依据：能编码的就编码，指令只是症状。
- **共享**：[`poteto-mode/playbooks/eval.md`](../../../skills/poteto-mode/playbooks/eval.md) 提供 blinding、隔离环境、独立 judge 与成对比较的顺序平衡规则。第 3 步的 3×3 条件依赖这套实验设计。
- **被调用**：[`poteto-help`](../../../skills/poteto-help/SKILL.md) 的技能表与 recipes 把它列为入口；[`docs/guide/09-make-it-yours.md`](../../../docs/guide/09-make-it-yours.md#prune-agent-facing-prose-with-no-prose) 给出完整用法，并把与 `/correct` 的分工写进正文。没有其它 skill 的正文调用它。
- **对照**：`/correct` 从错误类出发改仓库；`/no-prose` 从既有文本出发做自上而下的审计。前者新增约束，后者删除失效的说明。

## 使用边界

- **scope 有限。** 默认是仓库根，或调用者点名的目录与文件；它不审计面向人类的文档质量。
- **不可编码的 guardrails 不删。** 在真实强制代码存在并通过验证之前，operational、runtime、security 规则保留；这意味着一次 run 可能留下明显冗余的文字。
- **零幸存者与短文件早停。** 这时不做 ablation、不写 byte-count、不加小节；继续跑实验反而是源码明确排除的仪式。
- **第 3 步需要可运行的实验环境。** 3 个条件 × 3 次隔离重复、可用的 probe 测试、另一个 vendor 的 judge model、能审计的 transcript；源码没有给这些条件不满足时的替代流程。
- **只审计不等于全删。** 调用者只要 audit 时，跨多个文档修剪后以一句第 3 步的指针收尾；是否执行删除是下一次决定。
- **判断类句子也要过测。** 第三类 claim 有资格留下，但留下的资格仍由预注册规则判定，不是"这是判断"就自动保留。

## 值得注意

- **预注册必须发生在任何 arm 之前。** 跑完再定门槛，等于没有门槛；源码把这条写进第 3 步的第一条动作。
- **条件 C 可能不差。** 零 skills、零额外文档是一个真实的下界；如果它不差，A、B 的增益就缺少证据。源码没有承诺 C 一定更差。
- **byte count 只对多文件审计强制。** 单个短文件的审计被明确豁免，避免小任务被流程压过。
- **transcript 审计有隐私边界。** Eval playbook 同时禁止 glob 其它项目的目录，因为会读到无关的私人对话；`no-prose` 要求审计原始 transcript，所以范围只能落在当前 workspace 的记录上。
- **guardrail 例外会拉长删除周期。** 一条安全规则要等到真实强制代码写完并通过验证；在此之前它一直占着文本，源码没有给"先删后补"的路径。
- **"永不找理由"与判断类 claim 之间有张力。** 预注册规则负责裁决，执行者不能事后论证某段文字的特殊价值；这正是规则存在的目的，但也意味着门槛设错时没有纠错回路。

## 关键洞察

1. **判断单位是 claim，不是文件。** 一份好文档里也可以有该删的句子。
2. **文字里的可执行规则永远不会失败**，所以能搬进 code、type、lint、test 的就不该留在文字里。
3. **替换前先看新检查变红。** 检查的证明力来自它拒绝过什么。
4. **删文本也要有对照组。** 没有 C 臂，A、B 的差异无法归因于文本。
5. **反复出现的失败模式回写成检查，不写成新段落。** 否则下一轮审计会再次删掉它。
