# 06-progressive-disclosure-and-discoverability 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 与三份主题深挖页的无重叠补充：只收正文未展开的源码级边角细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| Fresh 子代理收到任务却没拿到入口文件的绝对路径 | `poteto-agent` 明确禁止假设“catalog 里没列就是没装”（因为 `disable-model-invocation: true` 会把技能从自动发现目录藏起来）；缺路径时先搜插件目录找 `skills/poteto-mode/SKILL.md`，多份命中按 `plugin.json` 最高 `version` 选取，确实找不到则立刻停下回报父代理而非盲干 | [`agents/poteto-agent.md`](https://github.com/cursor/plugins/blob/main/pstack/agents/poteto-agent.md) |
| 写导航索引或路由器，索引和目标正文发生冲突 | `poteto-help` 定了铁律：**目标文件拥有细节，引用前必须先读路由到的文件，且索引与目标正文冲突时一律以目标正文为准**；对人类看不到插件本地目录的场景，统一把本地相对路径换算成公开 GitHub URL 给出 | [`poteto-help`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/SKILL.md) |
| 审计渐进披露或文档瘦身效果，如何确认 Agent 是真打开了文件而非躺系统提示里 | `playbooks/eval.md` 与 `no-prose` 要求对照当前工作区原始 transcript 核查实际文件读取事件，**严格区分“Agent 真实打开阅读的文件”与“只是被动塞在系统提示里的文本”**，同时排查偷读 git 历史、兄弟分支或其他实验组造成的泄漏 | [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) · [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) |
| 多步流程里担心“按需读了 playbook 后，执行到一半概括偷步” | `poteto-mode` 把“按需打开 `playbooks/<title>.md`”与“把步骤逐字复制进 todo list 最前”绑在一起——把步骤正文留在主入口之外换取低常驻税，打开后再用逐字 todo 防转述漂移与偷步 | [`poteto-mode/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) |
| 清理单份短根文档时，要不要强制跑 3×3 盲测消融 | `no-prose` 明确不用——当单份短文件删完重述与可编码项后，只剩下寥寥几条不可编码的安全/运维/政策红线时，**直接停手并简洁回报，不搞字节数仪式也不强跑消融**；且在真强制代码验通前，严禁凭草图删任何安全或运行红线 | [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) |
| 纠结要不要先写多 PR 计划时，最小跳过门槛是什么 | `multi-phase-plan` 第 1 步硬门槛：**改动只有 1–2 个文件且做法明显时，直接跳过写计划、说明原因并停止**；且该 playbook 只交付计划路径、绝不顺手写代码，必须等操作者明确放行再执行 | [`playbooks/multi-phase-plan.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) |
| 用项目本地技能引用共享外部工具，怕命令或参数升级后地图全断 | `create-formal-verification-skill` 要求只按**名字**引用共享技能（如 `/statechart`），**严禁把外部工具的命令、flag 或文件路径抄死在生成的本地技能里**，避免上游小升级导致地图瞬间失灵 | [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 宿主不认 `SKILL.md` 的 `disable-model-invocation: true`（如 Codex、部分版本 OpenCode 或直灌全量目录的通用 Agent） | 直接把几十份技能放进自动扫描目录会在 Turn 0 灌入上万字符清单税并引发路由遮蔽 | 首选**不被自动扫描的冷书库目录**（需要时按路径现读，Turn-0 绝对零污染且兄弟相对链不断）；必须放进扫描目录时只留 ≤ 5 项，Codex 侧在 `agents/openai.yaml` 补 `allow_implicit_invocation: false`，OpenCode 侧把手动流程放 `.opencode/commands/` |
| 宿主不支持 `paths: [...]` 路径作用域自动加载 | 语言或子系统专属规矩要么被迫塞进常驻根文档污染全仓，要么靠人肉记忆手动加载 | 根 `AGENTS.md` 只留一行触发指针（“编辑 `packages/billing/**` 或 `.sql` 迁移前先读 `<path>`”），把正文留在对应目录旁的局部文件里按分支加载 |
| 宿主没有只读 subagent 隔离（无法把大扫描挡在主上下文之外） | 主对话在读代码、翻日志、挖历史时迅速爆窗并产生压缩失真 | 改用本地短命令先缩小范围（`rg -l` / `git log --oneline -n 20` / 只读关键行段），写进临时摘要后再开干净新会话继续实现，避免在同一会话里既大扫描又写大改动 |
| 业务场景确实需要跨团队持久 Spec 或合规审计，单靠“代码即 Spec”兜不住 | 缺少稳定可追溯的需求基线与跨团队评审锚点 | 前置轻量对话对齐或外挂受控 Spec 目录，并在仓库显式约定**唯一真相源归属与同步检查**（哪份文档只做设计前对齐、合完即删或归档，绝不让过期 Spec 与活代码混放） |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **代码即最优 Spec × 需求歧义与合规追溯**：代码不会与自己漂移，但代码表达的是“系统现在怎么做”，不是“业务本来想要什么”——意图未清时靠代码盲试会烧掉大量返工，意图已清后靠 Spec 叠床架屋则是纯官僚税。
- **Turn-0 极短加载 × 显式入口静默漏用**：把 59/60 关掉自动触发换来了零噪音与确定路由，代价是人忘了叫入口时毫无报错；只有把不可妥协的底线沉进编译/类型/CI，渐进披露才敢放心把文字藏起来。
- **扁平直达 × 模块物理封装**：为了缩短 Fresh Agent 跳数，要砍掉所有只做转发的空心 wrapper 与深套娃目录；但为了防止短视 Agent 乱跨层引用，又必须靠清晰的模块导出边界把内部实现物理藏起来——**该砍的是“无保护力的转发层”，该留的是“编译期会报错的边界墙”**。
- **冷读活地图 × 文档腐化税**：`feature map` 与同步 SHA 让 Fresh Agent 少摸索半小时，但前提是它像代码一样有维护循环；没人护盘的活地图，三个月后就是精准误导 Agent 的毒药。

### 动刀前的 3 把反问刀
1. **如果明天进来一个零记忆、没看过聊天记录的 Fresh Agent，只给它一句话目标，它从进仓到定位该改的那一行代码需要跳几次？哪一跳其实是空心 wrapper、过期旧 API 或过时文档造成的？**
2. **你此刻正准备往常驻 `AGENTS.md` / 全局 Skill 目录里加的这段文字，对仓库里另外 90% 的无关任务是增益还是噪音？能不能改成“平时 0 token 的编译/Lint 报错”或“带触发条件的按需路径文件”？**
3. **你正准备写这份 Spec / 架构文档，是为了解决“还没想清要做什么”的业务分叉，还是在用写 Markdown 逃避跑一个 15 分钟的一次性原型？如果它合入代码后没人负责维护，半年后它会帮你还是害你？**
