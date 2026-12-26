# 我不用 Cursor（也不想照搬全家桶），今天花 10 分钟怎么抄走最值钱的 20%？

> 上一问：[02 凭什么她的 Skill 能逼出超级发挥？](../02_why-does-it-beat-my-prompts/answer.md) · 返回 [FAQ 总览](../README.md) · 下一问：[04 根治 Agentic 智能体边角 Bug 复发（自包含协议）](../04_stop-recurring-agentic-bugs/answer.md)

## 直接回答

**pstack 80% 的威力来自工程纪律和纯文本协议，不绑定 Cursor。** 所有 `skills/<name>/SKILL.md` 都是跨工具通用的 Agent Skills 纯文本目录——你完全不必一口吞下 60 个 skill，按下面的**三档路线**（5 分钟 0 安装 → 15 分钟单装 5 个神 skill → 1 周渐进放权），想拿多少拿多少。

---

## 一、三档零负担偷师路线（+ 不用 Cursor 怎么办）

![三档零负担偷师路线与跨工具平替速查](./figures/steal-3-tiers.svg)

> **读图判断：** 别把“学完 pstack”当门槛——最左边 5 分钟 0 安装就能先拿走一半威力；中档只装 5 个零依赖单点神器就能拿走 80%。

### 跨工具大实话（哪些 100% 通用，哪些是 Cursor 原生爽点）

| 你的工具 | 怎么装 / 怎么用 | 哪些 100% 通用 | 诚实边界（需要平替） |
|---|---|---|---|
| **Claude Code** | `npx skills add <owner>/pstack` 或装到 `.claude/skills/`；角色文件写 `~/.claude/rules/pstack-models.md` | 全部单点 skill、prompt 五格、独立验真、`correct`/`no-prose` | 无粘性 Custom Mode（每轮重活需显式触发 `/pstack:poteto-mode`），无 Cursor Bugbot / automations |
| **Codex / OpenCode / Pi / 其他 Agent** | 装到 `.agents/skills/`（或直接拷贝想用的 `skills/<name>/` 目录）；角色文件写 `~/.agents/pstack-models.md` | 同上；本镜像已将大部分 Cursor 专用写法映射成通用描述 | 无注册的 `poteto-agent` / `comment-sicko` 时，派普通子代理并在首行让它完整读取对应 `.md` 文件 |
| **任何聊天框（0 安装）** | 压根不装目录，只抄下面第 3 节的 3 条模板与五格公式 | 意图压实、先复现再修、另开干净窗口当裁判 | 靠你手动把关，少了 `poteto-mode` 自动编排多步 playbook |

---

## 二、怎么安全放权（哪怕你不逐行看代码也能管住 AI）

![放权往上爬，底线焊死在地上](./figures/autonomy-ladder.svg)

> **读图判断：** 自主授权放大的是“要不要停下来问你”，**绝不是“能不能少交证据”**——底下那根红顶黑梁（先复现、独立验真、`Always pause` 不可逆死红线）哪怕通宵也不准动。

就算你不写代码、或者懒得逐行审 diff，也能照这张阶梯安全推进：
1. **第 1 阶（零风险热身）**：先派只读调查（不改代码不开 PR），看它能不能交出带文件定位的清晰解释；
2. **第 2 阶（单点闭环）**：拿一个真实 bug 练手，强制“先复现出红结果 → 修根因 → 同表面验绿”；
3. **第 3 阶（独立验收落地）**：开一个**没参与写代码的新干净会话**去真实跑一遍功能，拿到能打开看的产物和 `PASS` 再合；
4. **第 4 阶（放手过夜 + 长出你自己的 `-mode`）**：只有当仓库已经建好可脚本化验证的 `verify-*` 基建，才谈多 PR 通宵自治；用顺手后跑一次 [`/automate-me`](../../skills/automate-me/SKILL.md) 从你自己的历史对话里提炼专属 `<your-name>-mode`，而不是生搬硬套土豆姐的脾气。

---

## 三、直接拿走的干货：五格公式 + 3 条复制即用的万能 Prompt

![一份承诺的五个位置](./figures/five-slots.svg)

> **读图判断：** 五格是上限不是必填表——上下文熟时一句 “do it” 也行，但**新任务死守绿格（`done check`）和琥珀格（`proof`）**，AI 就很难糊弄你。

### 模板 1 · 干活起手式（五格压实，防 AI 理解跑偏）

```text
目标：<一句话说清哪里坏了，或你要什么结果>
已知：<报错日志 / 复现入口 / 相关文件路径，省得它瞎搜>
完成标准（done check）：<一句能判真假的话，比如“6 万行导出后行数一致且末行完整”>
验收证据（proof）：<我要打开看的东西，比如真实命令输出、截图或对比前后指标>
硬边界：<先复现再改代码 / 不改数据库 schema / 合并前停下来让我看>
先用你自己的话复述目标和最小改动范围，我确认后再改代码。
```

### 模板 2 · 提问拔高式（抄自 `/sharpen`，16 行源码的精华）

```text
先别动手做这个任务。把它变深，但不要变大。重写我的任务前，先回答四件事：
1. 顶级专业人士做这件事时，会多做哪件我没要求的事？
2. 他们会从哪份最原始的一手材料出发，而不是看二手摘要？
3. 他们会用什么具体方法和工具？
4. 除了你和我之外，什么独立外部证据能证明结果是对的？
答完后给我一版改写后的 prompt：能靠实验定下来的让我先跑原型，产品和偏好选择留给我拍板。
```

### 模板 3 · 独立验真与反嘴炮评审（抄自 `/interrogate` + `shipping`）

```text
你是一个没参与写这段代码的独立评审者。只报告，绝不自动改代码。
请针对当前分支改动，试着用真实运行去打破它（跑失败测试、复现脚本或真实命令）。
每条发现必须给出：标题、精确命令、实际打印输出、以及它如何破坏预期意图。
凡是没有实际运行证实的风格、命名或假设性建议一律忽略；如果确实没找到真 bug，直接回报 no verified findings。
```

## 继续阅读

- **担心 Skill 装多了污染上下文或想找 0 副作用装法**：[07 问：Skill 装多了上下文污染严重，怎么装才能把副作用降到最低？](../07_skill-install-without-pollution/answer.md)（L0 冷书库到 L4 插件总开关）
- 想跟着两条真实任务线从 00 走到 09 完整跑通一遍：[领人入门：15 分钟抓灵魂 + 10 页实战教程](../../_handbook_for_agent_engineering/01_getting_started/README.md)
- 想查跨工具映射精确细节：[harness 可移植性](../../_digested/01_system-architecture/harness-portability.md) · [分发与安装](../../_digested/01_system-architecture/distribution.md)
- 想直接挑那 5 个零依赖神 skill 看源码拆解：[`sharpen`](../../_digested/05_skill-reference/01_entry-and-communication/sharpen.md) · [`interrogate`](../../_digested/05_skill-reference/03_design-and-adversarial/interrogate.md) · [`no-comments`](../../_digested/05_skill-reference/04_build-and-deslop/no-comments.md) · [`correct`](../../_digested/05_skill-reference/06_evolve-and-automate/correct.md) · [`unslop`](../../_digested/05_skill-reference/04_build-and-deslop/unslop.md)
