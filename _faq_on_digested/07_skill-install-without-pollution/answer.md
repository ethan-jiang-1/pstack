# 07：Skill 装多了上下文污染严重，怎么装（尤其是装 pstack）才能把副作用降到最低？

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：低副作用安装 · 上下文隔离 · 跨 Harness 治理

## 直接回答

**你的犹豫完全是对的。** 业界基准测试与一线排障已经反复证实：**“渐进披露（Progressive Disclosure）”绝不等于“零污染”**——当你把几十上百份可自动发现的 Skill 塞进全局扫描目录时，真正摧毁体验的往往不是多烧的 token，而是**路由遮蔽（Skill Shadowing）、注意力稀释、列表预算静默截断、以及跨工具目录渗漏**。

落到 `pstack` 上，真相更微妙，有两面：

1. **源码本身很克制：** 截至 `0.15.51`（2026-12-09），60 个 skill 里有 **59 个**写了 `disable-model-invocation: true`（仅 `setup-pstack` 省略，其描述仅 275 字符），原本就是为了挡住隐式索引膨胀；
2. **但防线高度依赖 Harness，且存在第二污染面：** Claude Code 与 Cursor 认这把锁，但 **Codex、部分版本 OpenCode 以及直接把全量目录塞进系统提示的通用 Agent 并不认 `SKILL.md` 里的 `disable-model-invocation: true`**——一旦直接全局拷进去，全部 60 份 frontmatter 描述（约 **12.3k 字符**）会在第 0 轮灌进每个无关会话；同时 `/setup-pstack` 还会往全局 `rules/` 写入一份常驻加载的模型配置文件，卸载时极易遗留。

**副作用最小的解法不是“全装或全不装”，而是按使用频率走 L0–L4 五档隔离阶梯：**
- **只是偶尔借用，或你的 Harness 不认手动锁** → 直接走 **L0 冷书库模式**（克隆到不被任何工具扫描的普通目录，需要时按路径让 Agent 现读）：**Turn-0 绝对 0 污染，且 `pstack` 内部的 `../<name>/SKILL.md` 相对路径 100% 不断链**；
- **固定在某个仓库里用几个单点能力** → 走 **L1 项目级精准单装**（绝不默认 `-g`）；
- **跨多领域开发但怕膨胀** → 走 **L2 冷仓库 + 软链 Profile / `.disabled` 瞬时开关**，并在 Cursor 里关掉第三方目录自动吞并。

---

## 一、先拆穿错觉：Skill 装多了到底污染了哪 5 个层面？

很多介绍文章只说“Skill 有渐进披露，未触发时不读正文，所以多装没事”。这只说对了一半——在真实工程里，过量安装会同时击穿五个层面：

![Skill 过量安装的五大污染面与 pstack 实测基线](./figures/skill-pollution-surfaces.svg)

> **读图判断：** 真正伤系统的不是“硬盘多占几 KB”，而是**第 0 轮系统提示的常驻清单税**、**重叠描述引发的选路崩塌**、**跨工具偷偷互扫**与**全局 rules 的常驻残留**。

### 1. 第 0 轮清单税与“静默截断”（Listing Tax & Silent Drop）

即便正文按需加载，每一份**允许自动发现**的 Skill 仍会把 `name` 与 `description` 注入每轮对话的开头：
- **Token 与前缀缓存受损：** 几十份描述叠在一起会吞掉宝贵的提示前缀，并在列表变动时击穿前缀缓存（Prefix Cache），拉高首字延迟与成本。
- **硬上限引发静默丢弃：** 以 Claude Code 为例，自动发现清单受上下文预算上限约束（默认约占上下文窗口的 1%–2%，可用环境变量 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 调节）；社区实测在项目与全局活跃条目超过约 **28–31 项** 后，低频条目的描述会被静默截断或移出索引，导致自动触发乃至依赖发现的调用悄无声息地失效。

### 2. 路由遮蔽与兄弟劫持（Skill Shadowing & Sibling Hijacking）

面向大规模技能库（如 200+ 规模）的基准评测（如 SkillsBench 与相关缩放研究）给出了一条反常识结论：**引入过多 Skill 往往带来负增益（negative delta），首要病因不是 token 长度，而是“路由遮蔽与选择失败”**——描述相近的邻居条目互相抢意图，模型要么误触发错流程，要么在纠结中干脆漏触发。
- 这与本仓外部印证页记录的可复现对照实验完全一致：两份描述重叠的条目，即使把描述互换或重写，模型照样几乎每次选错；把自动路由收拢回单一显式入口才彻底解决（实验详情与局限见 [共鸣与分歧](../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-1让一个人来选路别让模型猜)）。
- 社区经验也有一句很准的总结：**“概念数（Idea Count）”比“Token 数”更伤注意力**——20 条含糊的常驻能力提示，比一个 3 万 token 的代码文件更容易把模型带偏。

### 3. 跨工具目录渗漏与“第二安装面”（Cross-Harness Bleed & Global Rules）

即使你克制地分开维护了不同工具的目录，很多客户端默认会**跨界偷扫**：
- **Cursor 默认兼收并蓄：** 如果不手动关闭，Cursor 会自动扫描 `~/.claude/skills/`、`~/.codex/skills/` 等第三方目录，把你给别的工具装的东西一并灌进当前会话。
- **`pstack` 隐藏的第二安装面：** 跑过一次 [`/setup-pstack`](../../skills/setup-pstack/SKILL.md) 后，它会在全局写入一份模型角色映射文件：
  - Cursor：`~/.cursor/rules/pstack-models.mdc`（显式声明 **`alwaysApply: true`**，每个新会话自动常驻）；
  - Claude Code：`~/.claude/rules/pstack-models.md`（Claude Code 会把 `~/.claude/rules/` 下的每个 `.md` **自动载入所有新会话**）；
  - 其他 Harness：`~/.agents/pstack-models.md`（仅在 pstack 技能按需读取时生效）。
  - 很多人删掉了 skill 目录却忘了这份文件，导致无关项目里每轮对话都白白带着十几行模型路由规则。

### 4. 子代理上下文继承（Subagent Bloat）

在未做隔离的配置下，主会话挂载的全局自动发现清单和全局规则会向下透传给派生的子代理（subagent）或后台任务，让本该轻装上阵的只读搜索/验证子代理背上沉重的无关工具索引。

### 5. 供应链安全与僵尸漂移（Prompt Injection & Stale Drift）

第三方 Skill 本质上是**直接进入模型指令通道的高权限提示词与可执行脚本**。盲装社区“大礼包”不仅引入未经审计的指令注入风险，而且因为 Agent Skills 没有统一版本锁与自动退场机制，旧版、失效或相互打架的目录会像垃圾软件一样越积越厚。

---

## 二、真相核查：`pstack` 源码防线 vs 五大 Harness 真实执行差异

先看对本仓库 `0.15.51`（2026-12-09）全部 60 个 `skills/*/SKILL.md` 的一手源码实测：

| 实测指标 | 源码实测值 | 工程含义 |
|---|---|---|
| Skill 总数 | **60 个**（36 个非 `principle-*` + 24 个 `principle-*`） | 若全部无锁暴露，清单体量非常可观 |
| 写了 `disable-model-invocation: true` | **59 / 60** | 几乎全部声明为“仅人手触发，不参与隐式发现” |
| 未写该字段（模型可自动发现） | **1 / 60**（仅 `setup-pstack`，描述 **275 字符**） | 在**严格执行该字段**的 Harness 里，Turn-0 清单开销接近零 |
| 全量 60 份 frontmatter 体积 | Frontmatter 总计 **16,598 字符**（其中 `description` **12,291 字符**） | 在**忽略该字段**的 Harness 里，一旦放进扫描目录就会整包灌进 Turn 0 |
| 触发 `/poteto-mode` 的单次固定正文成本 | `poteto-mode/SKILL.md` 共 122 行、**14,641 字符** | 只有你显式启动它时才付费，换掉的是常驻索引的长期税 |

> **关键发现：** 装 `pstack` 到底会不会污染，**一半取决于你的安装位置，另一半取决于你的 Harness 认不认 `disable-model-invocation: true`**。下面这张表直接按工具给出真实行为与避坑动作：

| Harness | 是否认 `disable-model-invocation: true` | 真实坑点（容易踩的副作用） | 最小副作用推荐装法 |
|---|---|---|---|
| **Claude Code** | **认**（不进自动发现清单，也不允许 `Skill` 工具隐式调） | ① 活跃自动项超 ~28–31 项会静默截断；② `~/.claude/rules/pstack-models.md` 对**所有会话**常驻加载 | 轻量用走 **L0/L1**；全量用走原生插件 `/plugin install pstack@cursor-plugins`（可一键开关），不用时记得删 `rules/pstack-models.md` |
| **Cursor** | **认**（不自动触发，靠 `/` 菜单显式附着） | ① 默认会连带扫描 `~/.claude/skills/` 等第三方目录造成跨界污染；② `~/.cursor/rules/pstack-models.mdc` 带 `alwaysApply: true` | 在 **Settings → Rules, Skills, Subagents** 关闭第三方目录自动引入；全量用 `/add-plugin pstack` 总开关，轻用走 **L0/L1** |
| **OpenAI Codex** | **不认 `SKILL.md` 里该字段**（自有机制在 `agents/openai.yaml` 的 `policy.allow_implicit_invocation: false`） | 直接把 60 份拷进 `~/.codex/skills/` 或 `~/.agents/skills/`，会把 ~12.3k 字符描述在 Turn 0 全部灌给模型 | **首选 L0 冷书库**；若必须放进扫描目录，只挑 3–5 个零依赖单点，或为每个目录补写 `agents/openai.yaml` 关掉隐式调用 |
| **OpenCode** | **依赖版本与配置**（历史上曾忽略该字段，需靠 `opencode.json` 的 `permission.skill` 控制） | 直接装进自动扫描目录可能把描述全量塞入上下文 | **首选 L0 冷书库**，或把纯手动工作流放到 `.opencode/commands/` 而非自动扫描的 `skills/` |
| **Antigravity / Pi / 其他通用 Agent** | **默认按“不认”处理**（许多运行时会把扫描到的全部 `<skills>` 描述直接拼进系统提示） | 往全局发现目录里塞几十个目录 = 每次开聊立吞上万字符噪声 | **严格守在 L0 冷书库或 L1 项目级单装（≤ 5 项）**，绝不把大合集丢进全局扫描目录 |

---

## 三、最小副作用五档安装阶梯（L0–L4）：按你的场景对号入座

业界一线开发者围绕“既想攒一套强力技能库，又不想把日常对话搞脏”，沉淀出了从**绝对 0 污染**到**全套可控**的五档方案：

![Skill 最小副作用五档安装阶梯（L0 到 L4）](./figures/low-side-effect-ladder.svg)

> **读图判断：** 绝大多数人直接停在 **L0** 或 **L1** 就够了——**不要一上来就往 `~/` 全局目录里灌全家桶**。往上升档之前，先问自己一句：“我每周真的用它超过 3 次吗？”

### L0 · 零注册“冷书库”模式（绝对 0 污染，强烈推荐给犹豫者）

**核心思路：** 把 `pstack`（或你收集的所有外部 Skill 仓）当成**普通只读参考书库**，克隆在**任何 Agent 都不会自动扫描**的路径下。

```bash
# 放到常规目录，刻意避开 ~/.claude/skills、~/.cursor/skills、~/.agents/skills
git clone https://github.com/backnotprop/pstack.git ~/ai-skills-vault/pstack
```

**怎么用：** 需要某一项时，直接在对话里点名路径（或用编辑器的 `@` 引用）：
```text
先完整阅读 ~/ai-skills-vault/pstack/skills/sharpen/SKILL.md，严格按里面的步骤处理下面这个需求：
...
```

**为什么这是副作用最低的“隐藏神技”：**
1. **绝对 0 污染：** 0 条 Turn-0 元数据、0 个 `/` 菜单垃圾、0 跨工具渗漏、完全不受任何 Harness 认不认 `disable-model-invocation` 的影响；
2. **意外完美解决 `pstack` 断链问题：** `pstack` 内部有 5 份文件用 `../<name>/SKILL.md` 引用兄弟目录（如 `ketchup` → `bro`、`create-formal-verification-skill` → `statechart`、`principle-explain-the-number` → `benchmark-checklist`、`poteto-help` → 多个兄弟目录）。整仓冷存时相对路径 100% 完整，想更新只要一条 `git pull`；
3. **唯一代价：** 没有 `/` 自动补全，需要记住自己常用的几个名字（或给自己配个短文本片段/别名）。

---

### L1 · 项目级精准单装（只污染单个仓库，绝不默认 `-g`）

当你确定某个项目长期需要某几个能力（比如文档去 AI 腔 `unslop`、改代码前 `tdd`、防错复发 `correct`），只装进**当前项目目录**，绝不顺手加 `-g`：

```bash
# 仅安装到当前项目，且用 --skill 精准挑几个（不加 -g！）
npx skills add backnotprop/pstack --skill unslop --skill sharpen --skill correct
```

- **个人私用不想污染团队 Git？** 把项目内的 `.claude/skills/` 或 `.cursor/skills/` 写进本地 `.git/info/exclude`（不改共享 `.gitignore`）。
- **文件系统限制软链时：** 给 `npx skills add` 加上 `--copy` 生成独立物理副本（默认会建规范目录再做软链）。
- **`pstack` 拆装依赖实查（避免装半截断链）：**
  - 根目录 `README.md` 列出了 16 项可单装条目；源码逐一核对后，其中 **11 项彻底零外部引用**（`unslop`、`bro`、`how`、`tdd`、`typescript-best-practices`、`reflect`、`correct`、`benchmark-checklist`、`in-your-own-words`、`sharpen` 及仅软引用 `arena` 选人规则的 `interrogate`），拿出来单装最稳；
  - `arena`、`swarm`、`show-me-your-work`、`figure-it-out`、`automate-me` 会软参考 `poteto-mode` 或 `pstack-models`（缺了会退回默认值，仍可单跑）；
  - 需要成组安装的条目（如 `teach` 需带 `how`+`why`，`blast-radius` 需带 `arena`+`how`+`why`+`unslop`）必须整组同目录平铺，完整依赖表见 [分发与安装](../../_digested/01_system-architecture/distribution.md#安装粒度与依赖)。

---

### L2 · 冷仓库 + 按场景 Profile 软链 / `.disabled` 瞬时开关

如果你同时维护前端、后端、数据工程等多类仓库，不要把所有工具堆进全局，而是建一个**中央冷仓库 + 按需挂载**：

```bash
# 1. 所有收集的技能统一放进冷库 ~/ai-skills-vault/
# 2. 只把当前项目需要的 3-5 项软链进项目扫描目录
mkdir -p .claude/skills
ln -s ~/ai-skills-vault/pstack/skills/unslop   .claude/skills/unslop
ln -s ~/ai-skills-vault/pstack/skills/sharpen  .claude/skills/sharpen

# 3. 临时停用某一项（不删文件、不改 frontmatter，瞬时冷存）
mv .claude/skills/unslop .claude/skills/unslop.disabled
# 或者只改文件名：mv SKILL.md SKILL.md.disabled
```

- **Cursor 用户必做一步隔离：** 打开 **Settings → Rules, Skills, Subagents**，关掉 **“Include third-party Plugins, Skills, and other configs”**，彻底截断 `~/.claude/skills/` 与 `~/.codex/skills/` 向 Cursor 的跨界渗漏。

---

### L3 · 全局极简白名单（≤ 5–10 项）+ 分平台锁死隐式触发

只有你**每天在所有仓库都会用到**的通用元工具（如个人写作去 AI 腔、通用复盘协议），才配进 `~/` 全局目录，且必须严控总量在 **5–10 项以内**，同时按平台补齐“手动锁”：

- **Claude Code / Cursor：** 检查 `SKILL.md` 头部必须带 `disable-model-invocation: true`（`pstack` 已自带 59/60；装第三方条目时务必自己补上这行，除非你明确需要模型自动识别）。
- **OpenAI Codex：** 在该条目目录下配 `agents/openai.yaml`，写明 `policy: { allow_implicit_invocation: false }`。
- **OpenCode：** 在 `opencode.json` 的 `permission.skill` 中收紧权限，或把纯手动工作流迁入 `.opencode/commands/`。
- **如果自己写 Skill，顺手守住三层结构：** Frontmatter 只写极短触发条件；核心 `SKILL.md` 控在百行级；大段 API 规范沉进 `references/`、确定性处理沉进 `scripts/`（只把脚本输出送回上下文，不塞数百行散文）。

---

### L4 · 原生插件总开关（只在真正要跑全套 `poteto-mode` 时使用）

如果你确实要跑 `poteto-mode` 的 22 个 playbook、通宵多 PR 闭环和完整 `principle-*` 索引，单挑几个反而容易在步骤中途缺件，此时**不要用 `npx skills add` 把 60 个散目录撒进 `~/.claude/skills/`**，而应优先用 Harness 原生插件机制：

- **Cursor：** `/add-plugin pstack`
- **Claude Code：** `/plugin marketplace add cursor/plugins` 后执行 `/plugin install pstack@cursor-plugins`

原生插件的最大好处是**命名空间隔离**（Claude Code 自动加 `/pstack:` 前缀，绝不撞你自己的同名斜杠命令）与**整包一键启停/卸载**，不会在全局目录里留下一地碎文件。

---

## 四、防膨胀与干净卸载：四条长期有效的操作纪律

把社区共识和 `pstack` 自己的反熵增思想（[`correct`](../../skills/correct/SKILL.md) + [`no-prose`](../../skills/no-prose/SKILL.md)）合在一起，管住 Skill 膨胀只需要死守四条纪律：

1. **零起点、按痛点准入（Opt-in from Zero）：** 永远从 0 开始，绝不安装“全栈 100 合一大礼包”。只有当你在真实任务里**连续踩中同一类坑 ≥ 2 次**，并且确认现有工具解决不了，才引入对应的那 1 项。
2. **装前先做 30 秒源码审计：** 第三方 `SKILL.md` 就是进入模型指令层的代码。装前必看三处：① `description` 是否过于宽泛（写着“帮助写代码、优化一切”的必抢路由）；② 是否声明了手动触发锁；③ 正文和 `scripts/` 里有没有可疑的外部网络请求、敏感文件读取或越权执行。
3. **每 2–4 周排熵一次（健康技能库应该越用越瘦）：** 连续两周没用过的条目，立刻从扫描目录退回 L0 冷书库；更进一步，凡是能用类型检查、Linter、CI 脚本锁死的规矩，按 [`no-prose`](../../skills/no-prose/SKILL.md) 升维成确定性代码并删掉对应的 Skill 文本——**平时 0 token、犯错毫秒弹出，比任何 Skill 都干净**（物理原理见 [05 问](../05_entropy-vs-snr/answer.md)）。
4. **停用或卸载 `pstack` 时，别漏清“第二安装面”：** 关掉插件或删掉 skill 目录后，顺手检查并清理 `/setup-pstack` 写入的全局模型规则文件，避免它继续常驻注入无关会话：
   - Cursor：`~/.cursor/rules/pstack-models.mdc`
   - Claude Code：`~/.claude/rules/pstack-models.md`
   - 其他 Harness：`~/.agents/pstack-models.md`

---

## 一句话收束

**收藏可以无限大（全部放进不被扫描的 L0 冷书库），但挂载进 Agent 视野的活跃目录必须极度克制（默认项目级、全局 ≤ 5–10 项、能锁手动就绝不放自动、能沉代码就绝不留文本）。** 记住这条边界，你就既能随时调用 `pstack` 的全部硬核资产，又能把日常会话的上下文污染死死按在接近于零。

## 继续阅读

- [03 问：我不用 Cursor（也不想照搬全家桶），今天花 10 分钟怎么抄走最值钱的 20%？](../03_how-to-steal-in-10-minutes/answer.md)：零安装 3 条模板 + 放权阶梯
- [01 问：60 个 Skill、22 份流程——这是真本事还是过度设计？](../01_is-it-over-engineered/answer.md)：判断你此刻值不值得上全套 `poteto-mode`
- [05 问：围绕“熵”，pstack 到底做了啥？](../05_entropy-vs-snr/answer.md)：为什么“删文 + 沉进代码门禁”同时赢下信噪比与反熵增
- 机制深读：[分发与安装](../../_digested/01_system-architecture/distribution.md) · [调用模型](../../_digested/01_system-architecture/invocation-model.md) · [harness 可移植性](../../_digested/01_system-architecture/harness-portability.md) · [共鸣与分歧（路由对照实验）](../../_digested/06_comparisons-and-critiques/corroboration.md)
- 源码：[`README.md`](../../README.md) · [`docs/harness/claude-code.md`](../../docs/harness/claude-code.md) · [`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md) · [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) · [`skills/no-prose/SKILL.md`](../../skills/no-prose/SKILL.md)
