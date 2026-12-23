# 60 个 Skill、22 份流程——这是真本事还是过度设计？我值不值得上？

> 返回 [灵魂三问总览](../README.md) · 下一问：[02 凭什么她的 Skill 能逼出超级发挥？](../02_why-does-it-beat-my-prompts/answer.md)

## 直接回答

**看你的活错了能不能随手兜住：** 改一行文案、写个一次性脚本，上整套 pstack **确实是过度设计**；但当你开始修难缠 bug、做跨文件大改、或者想通宵让多个 Agent 开 PR 且**不敢逐行审 diff** 时，这套重流程才真正显出威力。

更关键的真相是：**你第一天根本不需要学 60 个 skill。** Poteto 自己在 [`docs/guide/09-make-it-yours.md`](../../docs/guide/09-make-it-yours.md) 开篇就写着 *"Start smaller than you think"*——日常 90% 的重活只敲一个入口 `/poteto-mode`，轻活甚至连入口都不用敲。

---

## 一、先上天平：什么时候真香，什么时候纯属找罪受？

![先问能不能兜住，再决定要不要启动](./figures/risk-scale.svg)

> **读图判断：** 别拿“代码行数”决定要不要上流程，拿**“如果 AI 悄悄做错了，我能不能 5 分钟发现并低成本兜住”**一刀切。

pstack 确实有三份真实成本，作者从来没藏着掖着：
1. **固定上下文税**：`poteto-mode` 本身 122 行，加上匹配到的 playbook 与点名 skill，开工前就先烧一笔 token。
2. **多模型与重验证账单**：`arena`、`interrogate` 动辄 3 个模型开独立 worktree 并发跑，`shipping` 还要给每个 PR 单独派非作者 verifier。
3. **习惯摩擦**：60 个 skill 里 59 个禁用自动发现，忘了敲 `/poteto-mode` 不会报错，而是静默退化成普通裸聊。

**所以答案非常朴素**：
- **左盘（错了 5 分钟能兜住）**：改文案、单文件小修、探索性小脚本 → **别开 `/poteto-mode`**，直接改！流程税比任务本身还贵。
- **右盘（错了会进主干炸线上、或者你要离开键盘让它跑几小时）**：有隐蔽复现条件的 bug、跨模块重构、性能爬坡、Stacked PR 落地 → **这些重门禁每一分钱都值回票价**。

---

## 二、听听外面的冷水：别被“2,500 PR/月”忽悠了

![外部回声：推荐与保留，各自看到了什么](./figures/outsiders.svg)

> **读图判断：** 外部最硬的赞美指向机制（显式路由反例实验、非作者验真），最狠的批评指向成本与边界（重流程、绑 Cursor、未审计数字）。

刷社交媒体看到“靠这套 skill 一个月合 2,500 个 PR”，先按 pstack 自己的 [`principle-explain-the-number`](../../skills/principle-explain-the-number/SKILL.md) 给它挤水分：
- **2,500 PR 是自报、无人审计的数字**，作者本人也坦承其中大量是维护性改动，不能当成“装上 pstack 效率立刻翻十倍”的承诺；
- **最扎心的外部批评完全成立**：pstack **不写 spec，也不解决需求歧义**——如果你连“到底要做什么产品”都没想清楚，上 pstack 只会用极高的工程纪律把一个**做错的功能**漂亮地合进主干（需求糊的时候，先用 `grill-me` 或 `sharpen` 把问题想透）。
- **真正被外部独立实证站稳的**，恰恰不是那 60 个目录的数量，而是它押准的几个结构赌注：比如 ThinhDA 的可复现实验直接证明“让模型按 description 自动猜 skill”会 0/10 选错，而显式单前门 10/10 全对（详查 [共鸣与分歧](../../_digested/06_comparisons-and-critiques/corroboration.md)）。

---

## 三、直接拿走的干货：30 秒红绿灯自测 + 避坑清单

### 红绿灯自测（开工前问自己 3 句）

| 你的当下情况 | 亮什么灯 | 最优动作 |
|---|---|---|
| 改 10 行以内、自己肉眼 30 秒能看完的改动 | 🔴 **别上重流程** | 直接让 AI 改，省下 token 和仪式 |
| 需求本身还很糊、产品方向没拍板 | 🟡 **先清目标再开工** | 敲一次 `/sharpen` 或先人肉对齐需求，别急着写代码 |
| 复现麻烦的 bug / 跨文件改动 / 多 PR 栈 / 过夜自治 | 🟢 **直接上 `/poteto-mode`** | 写清 `done check` 和 `proof`，让 playbook 锁死步骤 |

### 新手最容易踩的 3 个坑（直接避开）

1. **一上来把 60 个 skill 挨个通读一遍** → 纯浪费时间。平时只记 `/poteto-mode`（干重活）和 `/poteto-help`（不知道用啥问它）就够了。
2. **拿小预算/弱模型硬跑 `interrogate` 和 `arena`** → 效果会大幅打折。多模型对抗和极高密度指令吃推理上限；预算紧时直接通过 `/setup-pstack` 选 `medium`/`small` 预算档，或只用单模型把“先复现 + 独立验真”两条铁律跑实。
3. **把它当成“装上就自动生效的插件”** → 59/60 个 skill 都是手动触发，不敲入口等于完全没开。

## 继续阅读

- 下一问：[02：凭什么她的 Skill 能逼出超级发挥，我的提示词却总产出 Slop？](../02_why-does-it-beat-my-prompts/answer.md)
- 想看 60 个 skill 是怎么从真实摩擦长出来的：[为什么会有这么多 Skill](../../_digested/05_skill-reference/why-skills.md)
- 想看社区七条批评与同类框架（SpecKit / OpenSpec / Superpowers）对比：[同类做法](../../_digested/06_comparisons-and-critiques/alternatives.md) · [反面的声音](../../_digested/06_comparisons-and-critiques/critiques.md)
- 想看完整 ROI 四象限与正反取舍账本：[核心思想与正反取舍](../../_handbook_for_agent_engineering/01_getting_started/CORE_IDEAS.md)
