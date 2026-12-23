# mode 与 playbook

## 一句话

为什么 pstack 需要"流程"这个独立类别、反概括步骤锁与 `figure-it-out` 各解决什么，见 [为什么会有 playbook 这个类别](../03_workflow-playbooks/why-playbooks.md)。

`poteto-mode` 同时是路由器和执行者：它读请求，匹配 22 个 playbook 之一，把步骤逐字复制进 todo，再按步骤调用其他 skill 和 subagent。流程由 playbook 决定，不由模型的临场发挥决定。

## 一次运行

![一次 mode 运行](./figures/mode-routing.svg)

> **读图判断：** 真正掐死 AI 偷工减料的是第 3 站“逐字进 TODO”——别让它概括，否则 5 步硬门禁第一轮就会蒸成一句“修好并测试”。

1. **读请求。** 识别任务类型、要交付的产物、以及用户已经说出的验收方式（"repro first"、"land the stack"、"pixel exact"）。
2. **匹配 playbook。** 从 22 个里选一个。匹配依据是请求里的信号，不是关键词表。
3. **复制步骤。** 打开 `playbooks/<title>.md`，把步骤逐字放进 todo list 的最前面，然后才写任务特有的 todo。
4. **执行。** 每个步骤可能调用解释类 skill、设计类 skill、验证类 skill，或派 subagent。
5. **收口。** 需要开 PR 的 playbook 以 `Opening a PR` 结束；回复按 mode 的 **Writing the reply** 与 `unslop` 写。

### 为什么步骤要逐字复制

- **防转述漂移。** 模型概括步骤时会丢条件。"reproduce it yourself" 被概括成 "reproduce it"，责任主体就没了。
- **防概括偷步与留痕收紧。** 当前源码（0.15.51）已取消旧版通用的跳过口，`feature` 第 4 步甚至明文要求 "no skip-with-reason escape"；`n/a` 只在少数显式标注的位置出现（如 `feature` 第 3 步的 `n/a: <reason>`，以及 `investigation` / `runtime-forensics` / `trace-forensics` 的只读 checkpoint）。
- **让进度可审计。** todo list 是最便宜的状态记录；用户扫一眼就知道现在在第几步。

## 22 个 playbook

按请求信号选哪一份、几对容易混的怎么分，只在 [playbook 索引](../03_workflow-playbooks/README.md#按处境找) 维护，本节不重复。这一节只讲匹配之后发生什么。

三个按名字就能选、不需要信号的：`Authoring or modifying a skill`（写或改 `SKILL.md`）、`Pause safely`（显式暂停）、`Worktree and simulator cleanup`（回收磁盘）。`Opening a PR` 是共享收尾，不由请求直接选。

## 什么时候交给 `figure-it-out`

跨切面的大改（跨多个 call site 的迁移、宏大的多部分改动），或用户会离开后复查的工作，即使有更窄的 playbook（如 Feature）能覆盖，也交给 `figure-it-out`：它为这一件事设计一份一次性 playbook。完全没有 bundled playbook 能用时，也用它。持续多天、多个 PR、几十上百个 subagent 的 standing program 也走 `figure-it-out`，由它为这次工作现设计流程；`Autonomous run` 是把一个任务跑到谓词，队列类工作走 `autopilot-full` / `autopilot-stack`。这几条边界在正文里比名字清楚，选错时先读描述。

## gate 写在步骤里

playbook 的约束不是结尾一句"请谨慎"，而是步骤内的可检查条件：

- **Bug fix step 1**：在 matching surface 上用 control skill 自己复现；只有 control surface 确实够不到目标时才请用户，且要说明具体原因；请之前要先把 control surface 驱动到极限。
- **Bug fix step 2**：存活的机制有运行时证据；继续二分，不猜。
- **Shipping step 1**：每个 PR 由没写这份代码的 verifier 独立验证，`PASS` 或 `PASS+NOTES` 才算数；绿 CI 和 bot approval 都不是 verdict。
- **Shipping step 2**：默认只落地从最低未合并 PR 向上的 contiguous verified run；遇到第一个没有 `PASS` 或 `PASS+NOTES` 的就停。独立 PR 不包含也不依赖下面那段代码时，先拿新 verdict 再单独落地。
- **Babysit step 1**：先声明 `drive`、`threads-only` 或 `check`，再轮询；绝不 rebase、retarget、force-push 或自动合并。
- **Feature step 3**：写 throughput checkpoint（阻塞步骤、可并行工作流、共享可变状态、最小安全拆解），不适用也要留 `n/a`。
- **Benchmark**：正式报告走 `benchmark-checklist` 的七问；用户只要 ballpark 时至少答第 4、7 问，并说明只有一次运行。

这些 gate 只在具体转移处生效，不是把 agent 变成每步都要请示的工作流引擎。

## 共享收尾

`Opening a PR` 自称在每个其他 playbook 的结尾被调用。它统一了 worktree、提交顺序、PR 形状、forge 选择、栈的规则和"开 PR 不等于开始 babysit"。

源码内部有一条张力：Investigation 和 Pause safely 明确说不开 PR；Runtime forensics 与 Trace forensics 只做诊断、未经要求不改代码；但 `opening-a-pr` 的描述写的是 "every other playbook"。合理读法是：它是需要交付改动时的默认收尾，不是无条件收尾。这让"最后一个步骤"只有一个事实来源。

## 边界

- **22 个 playbook 本身是发现成本。** mode 不做交互式澄清，它直接选。选错的代价在长流程里会被放大。
- **描述承担了路由。** playbook 的标题和描述是唯一的匹配信号，措辞变化会影响选择；这里没有单独的 router skill。
- **`poteto-mode` 是重依赖入口。** 它要求大多数 skill 同时在场；部分安装时，步骤会走到不存在的 skill。
- **"逐字复制"依赖执行者愿意照做。** 没有机械检查保证 todo 与 playbook 一致；这是纪律，不是编译器。

## 关键洞察

1. 路由器同时是执行器。选完流程后不换手，减少了"选完就忘"的损耗。
2. 步骤是状态。把步骤搬进 todo，比让模型记住一段长提示更可靠。
3. 兜底不是分类，而是两个真实出口：更窄的 playbook、`figure-it-out`。
4. gate 要贴着转移写。抽象成"要谨慎"没有用；写成"在哪个表面、看到什么、才允许下一步"才有用。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)（Playbooks、Non-negotiables）
- [`skills/poteto-mode/playbooks/`](../../skills/poteto-mode/playbooks/)
- [`playbooks/opening-a-pr.md`](../../skills/poteto-mode/playbooks/opening-a-pr.md)
- [`playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`babysit.md`](../../skills/poteto-mode/playbooks/babysit.md)
