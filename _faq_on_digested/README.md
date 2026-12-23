# 高频硬问：刷到土豆姐的 pstack，你最想问的 4 个真问题

> **不写凑数的学院派理论，只回答真实读者和一线 Agent 开发者最扎心的 4 个问题。** 每问配高对比视觉图，结尾直接给今天就能抄走的干货；其中第 04 问为**完全自包含协议**，可直接丢给任意其他仓库的 Agent 执行。

大多数人第一次点开土豆姐（Poteto）开源的 60 个 skill，脑子里蹦出来的绝对不是什么“五层方法论闭环”，而是最实在的三个拷问：**这玩意儿是不是过度设计？凭什么她能逼出超级发挥？我不用 Cursor 今天怎么偷走最值钱的 20%？**

---

## 四个高频硬问

| 序号 | 真实读者 / 一线开发者脱口而出的问题 | 一句话直给结论 | 配图数 |
|---|---|---|---|
| **01** | [**60 个 Skill、22 份流程——这是真本事还是过度设计？我值不值得上？**](./01_is-it-over-engineered/answer.md) | 改一行文案纯属杀鸡用牛刀，修难缠 bug / 过夜多 PR 才真香；而且第一天你只需要 1 个入口，不用背 60 个 | 2 张图 |
| **02** | [**用的一样是大模型，凭什么她的 Skill 能逼出超级发挥，我的提示词却总产出 Slop？**](./02_why-does-it-beat-my-prompts/answer.md) | 她的 `SKILL.md` 中位数才 41 行；真正拉开差距的不是提示词更长，而是 4 个反常识硬开关（抢回路由、裁判物理隔离、破老好人态、规则下沉代码） | 3 张图 |
| **03** | [**我不用 Cursor（也不想照搬全家桶），今天花 10 分钟怎么抄走最值钱的 20%？**](./03_how-to-steal-in-10-minutes/answer.md) | 按三档偷师：5 分钟 0 安装偷 3 条铁律 → 15 分钟单装 5 个零依赖神 skill → 1 周渐进放权并长出你自己的 `-mode` | 3 张图 |
| **04** | [**开发 Agentic 智能体，边角 Bug 没完没了、AI 反省总太软怎么办？（自包含协议）**](./04_stop-recurring-agentic-bugs/answer.md) | 别再笼统问“反省一下”：拆开确定性周边（L1–L3 锁死）与 LLM 概率判断（L4 盲测 `pass^k`），强制 AI 自证为何更高层行不通、同前提连错 2 次直接打前提；**单页自包含，带顶部索引与完整执行协议，可直接丢给其他 repo 的 Agent** | 3 张图 |

> 每问子目录下包含：`question.md`（把问题边界说透）、`answer.md`（直给结论 + 图解 + 可抄干货）、`figures/`（本问专属 SVG 图解）。

---

## 5 分钟快速选读

- **正在犹豫装不装、怕被割韭菜或嫌太重** → 直接进 [01：真本事还是过度设计？](./01_is-it-over-engineered/answer.md)
- **已经用 AI 写代码，但烦透了 AI 偷懒、写垃圾注释、嘴炮评审** → 直接进 [02：凭什么她的 Skill 能打败 Slop？](./02_why-does-it-beat-my-prompts/answer.md)
- **手头就在干活，想拿 3 条现成模板或 5 个单点神器立刻上手** → 直接进 [03：10 分钟偷走最值钱的 20%](./03_how-to-steal-in-10-minutes/answer.md)
- **正在开发 Agentic 智能体，苦于 bug hunt 停不下来、AI 反省总太软，想直接丢份协议给别的 repo Agent** → 直接进 [04：终结边角 Bug 复发与反顾忌沉淀协议（自包含）](./04_stop-recurring-agentic-bugs/answer.md)

---

## 看完三问还想深挖？去另外两层

- **想按步骤系统跑通一次真实任务，或抄走分布式容错 / Patch-ID / 盲测消融** → 进 [`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md)（严格双轨：`01_getting_started/` 领人入门 + `02_hardcore/` 硬核深潜）
- **想看 60 个 skill 怎么长出来的、查 36 个单 skill 源码拆解与外部实验强度** → 进 [`_digested/`](../_digested/README.md)（特别是 [为什么会有这么多 Skill](../_digested/05_skill-reference/why-skills.md)）
- **想知道这套文档怎么用 11 道门禁防漂移** → 跑 `python3 _digested/07_doc-checker/check_docs.py`（规则见 [维护约定](../_digested/MAINTAINING.md)）
