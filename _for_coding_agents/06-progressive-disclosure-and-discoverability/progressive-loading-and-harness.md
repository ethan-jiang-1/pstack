# 渐进式披露与 Harness 按需装载（每次加载不多不少）

> **核心判断**：渐进式披露真正的难点不是“把文件拆小”，而是把**什么时候载入、谁有权触发、读完做什么、哪些东西平时必须占 0 token**设计成物理层次。把几十份可自动发现的 Skill 塞进扫描目录、或把全仓规矩堆进常驻 `AGENTS.md`，都是在每轮对话里收注意力税并制造路由遮蔽。

---

## 一、四层按需装载架构（从 Turn 0 到执行态）

pstack 把信息从“每轮常驻”到“执行时现取”切成四层，越靠下体积越大、触发越精准，越靠上越瘦：

| 层次 | 物理载体（pstack 真实机制） | 加载时机 | 必须放什么 / 严禁放什么 |
|---|---|---|---|
| **L0 · 常驻零税底盘** | 编译器、类型系统、报错直指替代路径的 Lint / CI；极短 `AGENTS.md` / `CLAUDE.md` | **代码硬检查平时 0 token**，犯错毫秒在精确行弹出；常驻根文件仅留极简不可编码红线 | **放**：真检查挡不住的极简安全/运维红线。<br>**禁**：抄目录树、抄 `package.json` 脚本、重复已有 Lint 或跨文件复述代码（`no-prose`）。 |
| **L1 · 显式前门 + 路径作用域** | `disable-model-invocation: true`（pstack 的 60 个 skill 里 59 个锁定仅手动，仅 `setup-pstack` 留自动发现）+ 显式入口 `poteto-mode`；文件作用域 `paths: ["**/*.ts", "**/*.tsx"]`（如 `typescript-best-practices`） | 仅在用户显式呼出前门、或编辑命中 `paths` glob 时进入上下文 | **放**：单行分流索引（如 24 条 principle 触发一句话、22 份 playbook 名字）与语言/路径专用规则。<br>**禁**：让模型靠几十份近似 `description` 盲猜关键顺序流程。 |
| **L2 · 按需叶子全文与触发式 `references/`** | `playbooks/<title>.md`、`../principle-<name>/SKILL.md`、以及带明确触发条件的 `references/*.md`（如 `bugbot-triage.md`、`patterns.md`、`prompting.md`） | 命中具体任务分支后才打开对应叶子全文；**`poteto-mode` 强制“只准引用本次会话真读过全文的 leaf skill”** | **放**：当前分支完整步骤、具体范例、模板与分诊表；指向 `references/` 必须写清**“何时读 + 读完做什么”**，禁写空泛“详见”。<br>**禁**：保留无新增内容的空壳 stub reference（`subtract-before-you-add` 直接删）。 |
| **L3 · 确定性脚本与只读子代理隔离** | `scripts/`（如 `log.sh`、`worktree-audit.sh`、`statechart/scripts/`）+ `guard-the-context-window` 批量读取下放 | 重复动作跑脚本只回收输出；大文件、长日志、历史会话挖掘全交 subagent，主线程只收紧凑摘要与**文件路径指针** | **放**：可重跑脚本、只读探索/过滤子代理。<br>**禁**：往主线程粘贴几千行原始日志或内联整包历史上下文。 |

---

## 二、拆穿“渐进披露 = 零污染”的四个隐藏坑

很多团队以为“Skill 未触发不读正文，所以多装无害”。在真实 Harness 里，装多了会同时击穿四道暗门：

1. **Turn-0 清单税与静默截断**：每一份允许自动发现的 Skill 都会把 `name` 和 `description` 塞进第 0 轮系统提示。如果把 pstack 全部 60 份描述无锁暴露，仅 `description` 就超过一万二千字符；在带列表预算上限的宿主（如 Claude Code）里，活跃自动发现条目超过约三十项后，低频条目会被静默截断出索引，零报错失效。
2. **路由遮蔽不是写好 `description` 能修的**：外部对照实验（两个描述重叠的 PR 技能，跨多模型各跑 10 轮）证实，即使只改写甚至互换两份 `description`，模型自动路由依然几乎每次选错；把关键流程收回单一显式入口才稳定命中。**概念数量比单文件 token 长度更容易稀释注意力。**
3. **跨工具偷扫与全局 `rules/` 第二安装面**：部分 IDE（如 Cursor）默认会顺手扫描 `~/.claude/skills/` 或 `~/.codex/skills/` 造成跨界污染；而像 `/setup-pstack` 写入的全局模型规则文件（Cursor 的 `alwaysApply: true` 或 Claude Code 的 `~/.claude/rules/`）会在每个无关会话常驻注入，删了 skill 目录仍可能残留。
4. **把动态发现用在无人自动化里极易飘移**：pstack 的 `benny` 自动化明确立了一条反直觉铁律——**每个自动化 prompt 直接读取已提交进仓库的固定相对路径操作文件，严禁依赖插件缓存路径、截断摘录或斜杠技能自动发现**（`automations/benny/FOR_AGENTS.md`）。越需要确定性的入口，越用显式相对路径直达。

---

## 三、写给 Agent 与人类的高信噪比渐进文档纪律

“每次加载不多不少”不只管 Harness 配置，也管你写的每一份 Skill、README 与说明文档：

1. **只指结构化真相源，绝不跨文件复述（`authoring-a-skill` + `no-prose`）**：
   - `authoring-a-skill` 的硬口诀：**`When in doubt, delete. Keep only prose that changes a decision.`** 直接告诉它做什么、省掉多余道理（仅当规则不解释会引起误读时才补原因）；**指向类型、README、配置文件等结构化真相源，按路径委派给其他 skill，绝不抄录复述**。
   - 对现有 `AGENTS.md` / `CLAUDE.md` / `.cursor/rules/**` / 架构与 Spec 文档，按**单条 claim**清查：重述代码的立刻删，可机械强制的转成编译/类型/Lint/测试后**彻底删文（绝不与检查并存）**，任务专用判断下沉到按需 skill 或路径作用域规则。
2. **一页只干一种事（`technical-writing` · Diátaxis 单模式律）**：
   - 混着写“教程 + 原理 + 参数手册”会让只想查一条命令的 Fresh Agent 吞下整篇杂烩。每份文档严格四选一，跨模式拆页互链：
     - **Tutorial**：动手学，每步给可见结果；
     - **How-to**：直达任务目标，只写动作与分支；
     - **Reference**：枯燥、完整、同构映射代码实体的纯事实查阅表；
     - **Explanation**：限定主题讲设计决策、取舍与历史（**只有这一类允许表达观点**）。
   - **代码库本身就是词表**：一律写仓内真实 symbol、文件名、flag、命令，不造同义词也不发明黑话；文档里的计数或目录树声明必须在提交当下为真且附再生命令。
3. **最小完整答案先行，按需加厚（`teach`）**：
   - 解释复杂系统时，先给 1–2 句最小完整答案即停，追问再展开下一层；绝不一上来甩一堵信息墙。
   - 讲 3 个以上协作部件时，拒绝一上来画一张塞满全部节点的全景巨图（那是 Reference 不是教学），改用逐帧叠加图让读者看着系统一步步拼出来。

---

## 四、给外部业务仓的渐进装载落地清单

1. **根指令文件守极瘦**：只留“全仓每个任务都绕不开、且尚未变成编译器/Lint/测试”的硬红线（安全、生产运维、关键路由指针）。
2. **默认禁用自动触发，按路径或按需挂载**：日常项目活跃自动发现项控在个位数；语言/子系统专用规则用 `paths` glob 作用域隔离；大工具库放不被自动扫描的冷目录按路径现读，或靠原生插件命名空间一键开关。
3. **入口与深料物理分离**：高频入口压成薄路由表 + 触发指针（写清“撞到什么分支 → 读哪个文件，里面多了什么”）；长范例、模板、分诊表下沉 `references/`；重复机械动作抽进 `scripts/`。
4. **主线程只留指针与摘要**：凡需跨 5 个以上文件扫描、读长日志或翻历史会话的工作，默认派只读 Fresh subagent 过滤，只把文件路径指针与压缩结论带回主上下文。

---

## 五、渐进深挖指针（上游源码）

- **要核对显式入口、薄原则索引、只读 leaf 引用义务与文件路径指针派活原话** → [`poteto-mode/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) · [`guard-the-context-window`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md)
- **要核对按单条 claim 瘦身根文档、任务规则下沉与 `paths` 路径作用域写法** → [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`typescript-best-practices`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/SKILL.md) · [`setup-pstack`](https://github.com/cursor/plugins/blob/main/pstack/skills/setup-pstack/SKILL.md)
- **要核对写 Skill 禁复述、删空壳 stub、Diátaxis 单模式、渐进解释与自动化直读仓内路径原话** → [`playbooks/authoring-a-skill.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) · [`subtract-before-you-add`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md) · [`technical-writing`](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md) · [`teach`](https://github.com/cursor/plugins/blob/main/pstack/skills/teach/SKILL.md) · [`automations/benny/FOR_AGENTS.md`](https://github.com/cursor/plugins/blob/main/pstack/automations/benny/FOR_AGENTS.md)
