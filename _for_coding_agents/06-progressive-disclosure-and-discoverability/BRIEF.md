# 渐进式披露、Fresh Agent 短路径发现与反重型 Spec

> **核心判断**：好 Harness 的核心不是把“一切文档、Spec 和工具”提前灌给模型，而是让一个**零记忆的 Fresh Agent 进仓后，每次加载不多不少，用最短、无歧义的跳数直达真相源，而不是在厚重文档、套娃抽象和过时旧代码之间猜来猜去**。pstack 拒绝重型 Spec-Driven 并非放任 Agent 盲摸，而是把本该腐烂在平行 Markdown 里的精力，转投到**自明代码、扁平浅层边界、按需渐进披露与可活体核验的冷读地图**。

---

## 一、四条鲜明立场

1. **“代码即最优 Spec”，但绝不等于放任 Fresh Agent 盲摸**：pstack 刻意不设纸面规划 skill（*"personally, i don't believe in planning. the best spec is code"*），反对在写代码前攒一堆迅速漂移的 Spec 并对抽象计划跑对抗评审。**但这不是让 Fresh Agent 裸奔瞎 grep**——源码明文警告：*“别因为觉得 Agent 反正会读代码就跳过理解步骤；没追踪清模型的 Agent 会在第一个看似合理的地方打表面补丁。”* 正确替代品是：探索用丢弃式 `prototype` 定案、代码机制走只读 `/how`、历史动机查 git 记录 `/why`、跨会话状态走双记录 `/recall`、多 PR 清单放在设计收敛后且**合完即删**。
2. **渐进式披露不是免费午餐——“加载不多不少”必须靠四道物理门锁死**：很多人以为“正文按需读”就高枕无忧，实测几十份可自动发现的 Skill 照样在 Turn 0 引发清单税、路由遮蔽（描述相近甚至互换仍选错）与列表静默截断。真正干净的渐进披露分四层：**Turn-0 极简前门**（pstack 的 60 个 skill 里 59 个禁用模型自动调用，仅留显式入口）→ **路径作用域与薄索引**（如 `paths: ["**/*.ts", "**/*.tsx"]`，主入口只放短索引）→ **带触发条件的叶子全文与 `references/`**（用到才读，未读过不准引用）→ **确定性沉 `scripts/`、大扫描下放只读 subagent 并只传文件路径指针**。
3. **用“30 秒溯源尺”管抽象深度与探索跳数，而非迷信死板目录模板**：pstack **刻意不规定**业务代码仓必须长成某种固定文件夹套娃（如 `domain/application/infra` 几层），因为脱离访问模式的目录规范只会增加跳数。它给的是两把更狠的硬尺：**① 30 秒测试（`minimize-reader-load`）**——新读者能否在 30 秒内答出“X 从哪来、谁能改 X”？答不出就立刻折叠单调用 wrapper、无第二实现的 adapter 与透传层、收缩可变状态作用域；**② 绝不信任只增间接层却没删掉分支或非法状态的抽象（`model-the-domain`）**，再用模块封装隐藏内部使错误 import 编译报错、一波删净旧 API 不留毒饵例子。
4. **只为“代码自身说不清的东西”写冷读活地图，且必须配防腐与退场机制**：Fresh Agent 看代码能读懂逻辑，但读不出**怎么冷启动驱跑真应用、哪个历史 commit 把重试改成了 5、哪些文件被形式验证盖住、上次跑断在哪**。pstack 把这类知识做成**明确写给“任务中途冷读的下一个 Agent”**的紧凑工件（`verify-<app>` + `feature map`、带同步 commit 的形式验证 skill、只追加 `decisions.tsv`），并绑定主动维护循环（`maintain-verification-skill`）或用完即删纪律——**绝不允许静态文档沦为没人维护的第二事实源**。

---

## 二、把“加载不多不少 + 短路径直达”落到四个工程面

| 工程面 | 常见错误（灌爆上下文或让 Agent 猜来猜去） | pstack 硬做法（不多不少 · 最短跳数） | 同目录深挖 |
|---|---|---|---|
| **Harness 渐进装载** | 几十份 Skill 全开自动发现；`AGENTS.md` 堆满目录树、脚本列表与分步教程；规则与 Lint 双份并存；把大日志直接贴进主对话 | 几乎全量锁定仅显式调用，由薄前门按需点名加载；任务专用规则下沉路径作用域或按需 skill；大段范例带明确触发条件进 `references/`；确定性进 `scripts/`；大读取下放 subagent 只传文件路径指针；空壳 stub 参考文件直接删除 | [`progressive-loading-and-harness.md`](progressive-loading-and-harness.md) |
| **反重型 Spec 与冷启动导航** | 写三五份平行 Spec Markdown、对空纸面计划做评审；或走向另一极端，什么都不查直接让 Fresh Agent 盲改代码 | 探索分叉走一次性 `prototype`（定完扔掉）；共享包先写调用方 README 当标靶；改陌生代码前走 `/how`（结构/归属）+ `/why`（git/PR 史）+ `/recall`（本地会话 + 共享记录）；多 PR 计划后置且合完即删 | [`code-over-spec-and-fresh-discovery.md`](code-over-spec-and-fresh-discovery.md) |
| **冷读活地图** | 把启动命令、测试账号与踩坑散落在 Wiki、口头聊天或占位符模板里，新 Agent 每次试错半小时 | 为冷读 Fresh Agent 生成零占位符 `verify-<app>`（6 节固定）+ `features/README.md`（4 节用户视角 + 稳定句柄 + 缺失前置记 `Gotchas`）；形式验证 skill 钉死覆盖文件清单与上次同步 SHA；定期走源码+实跑维护循环防漂移 | [`code-over-spec-and-fresh-discovery.md`](code-over-spec-and-fresh-discovery.md) |
| **抽象深度与布局边界** | 机械堆砌 Controller → Service → Manager → Adapter 四层透传；留着旧版兼容 API 误导搜索；技能/文档嵌套四五层且索引失修 | 守 30 秒溯源尺（数清问题到答案的层数与脑中隐蔽状态）；折叠单调用方 wrapper；隐藏内部模块让错误 import 直接编译报错；一波删旧 API 与死代码；Skill 与活地图守“一级扁平目录 + 最多一层按需子目录 + 严密索引卫生” | [`abstraction-depth-and-layout.md`](abstraction-depth-and-layout.md) |

---

## 三、六个“Fresh Agent 正在迷路或爆窗”的红灯诊断镜

撞见任意一条，说明你的 Harness 或代码拓扑正在拖垮探索效率，立刻动刀修结构：

1. **Fresh Agent 进仓先连读 6–8 个文件、来回 grep 同一个概念，30 秒答不出“值从哪来、谁会改它”** → 抽象层与隐蔽可变状态超标，立刻按 `minimize-reader-load` 折叠透传 wrapper、收缩状态作用域。
2. **你在常驻 `AGENTS.md` / `CLAUDE.md` 里抄了仓库目录树、常用脚本、已有 Lint 规则，或把所有场景规矩全塞进同一个大文件** → 正在对 100% 对话轮次征注意力税，且一改目录文档即腐化；删掉重述代码的文字，按路径或按需下沉。
3. **全局自动扫描目录装了二三十份描述相近的 Skill，结果模型经常选错、漏触发或无视底部条款** → 已触发路由遮蔽与清单预算截断；收回显式入口或退回按需读取冷书库，顺手查全局 `rules/` 残留。
4. **还没跑通原型，团队就花半天评审一份十页纸面 Spec / 架构设计文档** → 评审员正在凭空发明现实里不会发生的风险；先用代码原型定分叉，或为共享包先写调用方 README。
5. **仓库里同时躺着新旧两套类似接口，或散落着只写一句“详见某处”的空壳参考文档** → 短视 Agent 一搜就抄错旧例子，或在空壳 stub 里白走跳数；旧 API 一波迁清删旧，空壳 stub 直接删。
6. **每次新开的 Fresh Agent 修 Bug 都要花十轮重新摸索怎么启动服务、怎么构造登录态、哪里有已知坑** → 缺写给冷读 Agent 的 `verify-<app>` 与 `feature map`，或地图已漂移失修。

---

## 四、四道真实失灵边界（不神话“代码即 Spec”与“纯渐进披露”）

1. **需求本身含糊或跨团队强合规追溯**：pstack 的“代码即 Spec”默认**产品意图已经足够清楚、返工主要出在执行顺序与验证**。若团队真正的问题是需求没想清、或金融/医疗/政企需要跨仓库持久合规 Spec 工件，单靠 pstack 补不了——需前置对话对齐或外挂受控 Spec 仓，并清醒承担双份记账成本。
2. **显式前门把“选错”换成了“忘了触发”**：关掉自动发现后，人在普通对话里忘敲显式入口不会有任何报错，整套约束静默退回裸奔；真正不容漏网的底线必须下沉进编译器、类型系统、CI 与 Git Hook。
3. **跨 Harness 对“手动锁”执行不一**：`disable-model-invocation: true` 在 Claude Code / Cursor 生效，但 Codex、部分版本 OpenCode 及直塞目录的通用 Agent 可能忽略它——在这些宿主里照搬大目录会立刻在 Turn 0 灌爆上下文，必须降级为冷书库按路径读取或按宿主补策略文件。
4. **活地图不维护比没有地图更毒**：`feature map` 与形式验证同步记录一旦落后于代码，就会把 Fresh Agent 精准领进死胡同；建地图时必须同步建维护巡检或同步 SHA 检查，否则宁可不写。

---

## 五、渐进深挖指针（撞到具体分支时按需打开）

- **要搭低污染渐进装载架构（四层装载、Turn-0 实测账、防路由遮蔽、Diátaxis 与 `teach` 分层披露）** → [`progressive-loading-and-harness.md`](progressive-loading-and-harness.md)
- **要校准“反重型 Spec”原意、建 Fresh Agent 四条冷启动短路径与冷读活地图协议** → [`code-over-spec-and-fresh-discovery.md`](code-over-spec-and-fresh-discovery.md)
- **要拿 30 秒溯源尺、反多余抽象四把刀、模块封装与扁平目录实测边界** → [`abstraction-depth-and-layout.md`](abstraction-depth-and-layout.md)
- **要查源码边角细则、跨 Harness 降级补救与 3 把动刀前反问刀** → [`ideas-and-source-map.md`](ideas-and-source-map.md)
- **直读上游英文原条款** → [`README.md`](https://github.com/cursor/plugins/blob/main/pstack/README.md) · [`poteto-mode/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) · [`minimize-reader-load`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md) · [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md)
