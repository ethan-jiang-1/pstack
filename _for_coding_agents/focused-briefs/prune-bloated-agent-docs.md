# Focused Brief — 瘦身膨胀的 `AGENTS.md` / `CLAUDE.md` / Rules / Skills（单文件自包含）

> **什么时候只看这一页**：当目标仓库的 Agent 规则文件越堆越长、每次对话还没开工就吃掉大片注意力，或你想清理历史沉淀下来的过时规则与无用 Skill 但又怕误删关键防线时，直接单用这一页。本页零本地依赖、可直接拷走使用，不依赖 Cursor 或安装 pstack。

## 一、先守四条硬底线

1. **按单条 claim 审查，不按整份文件一刀切**：一份烂文档里可能藏着 2 条救命红线，一份好文档里也可能夹着 60% 废话。
2. **转检查后必须彻底删掉原散文**：可机械强制的条款一旦写成经真红→真绿验证的类型、Lint 或测试，原文字规则立刻删除，**绝不让文字和检查并存**（双事实源必然漂移且白耗 token）。
3. **安全、运行时与运维红线硬豁免（罕见信号 ≠ 噪声）**：在真实强制代码落地并验通之前，**严禁凭纸面草图或猜测删掉任何安全、运行时、权限或生产运维红线**。
4. **未过预注册淘汰线的散文直接删除**：不要替跑不赢基线的文字找理由续命。

## 二、四步瘦身与盲测消融思路

### 1. 盘点字节数并给每条 claim 分类
- 列出范围内全部 Agent 面向的非结构化文本（`AGENTS.md`、`CLAUDE.md`、`.cursor/rules/**`、项目 skills、给 Agent 看的架构约束文档），多文件审计时记录改动前后的文件字节数与总字节数。
- 逐条分进三桶：
  - **桶 A · 重述代码 / 类型 / package 脚本 / 既有 Lint 规则** → 直接删除（环境本身就是单一真相源，抄进文档只会腐化）。
  - **桶 B · 可机械强制但目前靠嘴叮嘱** → 转成类型、强接口、报错点名替代 API 的 Lint 或行为测试；拿真实违规跑出真红→真绿后，彻底删文。
  - **桶 C · 确实不可编码的判断原则或临时运维红线** → 压缩表述；把只针对特定任务的规则从常驻根文件（`AGENTS.md`/`CLAUDE.md`）下沉到按需触发的局部规则或 skill，让根文件保持极短。

### 2. 知道什么时候该提前停手
- 如果第 1 步做完已经没有剩余散文，或者你审的只是一份极短文件、剩下的全是寥寥数条不可编码的硬红线，**直接在这里收口结束**，不要为了走形式硬跑盲测消融。

### 3. 对仍需自证价值的幸存长文本跑 3×3 盲测消融
- 选 1–2 个仓库内真实代表性任务（先跑 1 次基线试跑排除全过/全挂的天花板或地板效应），配客观自动化探针与评分表（对候选隐藏），**先预注册淘汰线**（例如：大文本组中位数若未高出小文本组设定门槛、或出现探针回归，即删）。
- 在**仅待测文本不同**的干净 commit 上各跑 3 次独立干净重复：
  - **Condition A**：当前全量指令与 skills；
  - **Condition B**：仅领域指令；
  - **Condition C**：极简根指令、零 skills、零额外文档。
- 严格防泄题：候选目录/文件/prompt 禁考场词（`eval`/`test`/`judge`/`rubric`/`score`/`benchmark`/`candidate`/`arena`）、禁追问“用了哪些规则”；查本工作区原始 transcript 区分“真被打开读过”与“只躺在系统提示里”，筛除跨分支/git 历史偷看污染；剥离分支名、SHA 与自述后，先跑自动探针再交异厂商裁判盲评（成对比较互换 A/B 顺序，换序翻盘记平局）。

### 4. 按规则删文，并把暴露出的新故障升维成代码
- 列出从未被打开过的文档/skill、每处泄漏缺陷以及文字帮倒忙的案例；凡未达预注册门槛者直接删除。
- 消融过程中跨重复次稳定复现的失败模式，转成测试、类型或 Lint，而不是再补新散文。

## 三、主动留白与风险提醒

- **防模型降级断层**：纯文本减法去掉了“怎么做”的可推导步骤，换弱模型时失去文字提示；高价值约束越早沉进类型/Lint/测试越不挑模型。
- **会后防再次发胖**：长会话结束后若要沉淀经验，把 transcript 当数据读并过三门槛（6 个月仍成立 + 改变未来动作 + 落到本会话用过的 skill），机械项进检查 backlog，不回灌常驻文档。

## 四、可选深挖（上游 pstack GitHub 源码）

- [`skills/no-prose/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`skills/correct/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`skills/reflect/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) · [`skills/poteto-mode/playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
- 完整治理上下文可另取同套稳态包 `03-anti-entropy-and-harness`。
