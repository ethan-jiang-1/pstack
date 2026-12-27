# 高频硬问：刷到土豆姐的 pstack，你最想问的 8 个真问题

> **不写凑数的学院派理论，只回答真实读者和一线 Agent 开发者最扎心的 8 个问题。** 每问配高对比视觉图，结尾直接给今天就能抄走的干货；其中第 04 问为**完全自包含协议**，可直接丢给任意其他仓库的 Agent 执行。

大多数人第一次点开土豆姐（Poteto）开源的 60 个 skill，脑子里蹦出来的绝对不是什么“五层方法论闭环”，而是最实在的三个拷问：**这玩意儿是不是过度设计？凭什么她能逼出超级发挥？我不用 Cursor 今天怎么偷走最值钱的 20%？**

---

## 八个高频硬问

| 序号 | 真实读者 / 一线开发者脱口而出的问题 | 一句话直给结论 | 配图数 |
|---|---|---|---|
| **01** | [**60 个 Skill、22 份流程——这是真本事还是过度设计？我值不值得上？**](./01_is-it-over-engineered/answer.md) | 改一行文案纯属杀鸡用牛刀，修难缠 bug / 过夜多 PR 才真香；而且第一天你只需要 1 个入口，不用背 60 个 | 2 张图 |
| **02** | [**用的一样是大模型，凭什么她的 Skill 能逼出超级发挥，我的提示词却总产出 Slop？**](./02_why-does-it-beat-my-prompts/answer.md) | 她的 `SKILL.md` 中位数才 41 行；真正拉开差距的不是提示词更长，而是 4 个反常识硬开关（抢回路由、裁判物理隔离、破老好人态、规则下沉代码） | 3 张图 |
| **03** | [**我不用 Cursor（也不想照搬全家桶），今天花 10 分钟怎么抄走最值钱的 20%？**](./03_how-to-steal-in-10-minutes/answer.md) | 按三档偷师：5 分钟 0 安装偷 3 条铁律 → 15 分钟单装 5 个零依赖神 skill → 1 周渐进放权并长出你自己的 `-mode` | 3 张图 |
| **04** | [**开发 Agentic 智能体，边角 Bug 没完没了、AI 反省总太软怎么办？（自包含协议）**](./04_stop-recurring-agentic-bugs/answer.md) | 别再笼统问“反省一下”：拆开确定性周边（L1–L3 锁死）与 LLM 概率判断（L4 盲测 `pass^k`），强制 AI 自证为何更高层行不通、同前提连错 2 次直接打前提；**单页自包含，带顶部索引与完整执行协议，可直接丢给其他 repo 的 Agent** | 3 张图 |
| **05** | [**围绕“熵”，pstack 到底做了啥？从信息论与热力学看“反熵增”和“信噪比”的本质差异**](./05_entropy-vs-snr/answer.md) | 上游原文没写 “entropy”，而是砌了 `correct` / `no-prose` / `reflect` / 验证基建四台机器；信噪比（香农信息论）管单次上限，反熵增（热力学）管跨会话下限，两者在**“平时 0 token、犯错毫秒弹出的硬门禁”**处大一统 | 2 张图 |
| **06** | [**为什么普通提示词总失灵？驾驭 AI 的高阶提示词能力与四时机作战图**](./06_advanced-ai-steering/answer.md) | 05 问实战下篇：拆透模型的三种底层阻力（顺从贪心 / 语义重力井 / 注意力衰减），给出开工前、执行中、合入前、复盘后的四时机物理干预微积分、三条反面边界、4 组可证伪翻译卡与 **L0–L3 四层提示词跃迁** | 2 张图 |
| **07** | [**Skill 装多了上下文污染严重，怎么装（尤其是装 pstack）才能把副作用降到最低？**](./07_skill-install-without-pollution/answer.md) | 拆透五大污染面与 `pstack` 源码实测（`59/60` 手动锁在各 Harness 效力天差地别 + 全局 `rules/pstack-models.*` 第二污染面），给出 **L0 冷书库（0 污染且不断链）→ L4 原生插件总开关** 五档安装阶梯与排熵/干净卸载检查单 | 2 张图 |
| **08** | [**土豆姐不仅反 Spec，还主张“代码里不要留注释”——她到底怎么想的？这观点有道理吗？**](./08_why-no-comments/answer.md) | 把 `against spec` / `no-prose` / `no-comments` 串成三层“反影子散文”体系，用 `statechart` 18,154 行仅剩 2 处注释做源码验真，并作为工程观点冷静拆评：**AI 时代 80% 击中要害（防废话通胀与隐形 prompt 注入），20% 藏着强类型/干净历史前提与负空间盲区** | 2 张图 |

> 每问子目录下包含：`question.md`（把问题边界说透）、`answer.md`（直给结论 + 图解 + 可抄干货）、`figures/`（本问专属 SVG 图解）。

---

## 5 分钟快速选读

- **正在犹豫装不装、怕被割韭菜或嫌太重** → 直接进 [01：真本事还是过度设计？](./01_is-it-over-engineered/answer.md)
- **已经用 AI 写代码，但烦透了 AI 偷懒、写垃圾注释、嘴炮评审** → 直接进 [02：凭什么她的 Skill 能打败 Slop？](./02_why-does-it-beat-my-prompts/answer.md)
- **手头就在干活，想拿 3 条现成模板或 5 个单点神器立刻上手** → 直接进 [03：10 分钟偷走最值钱的 20%](./03_how-to-steal-in-10-minutes/answer.md)
- **正在开发 Agentic 智能体，苦于 bug hunt 停不下来、AI 反省总太软，想直接丢份协议给别的 repo Agent** → 直接进 [04：终结边角 Bug 复发与反顾忌沉淀协议（自包含）](./04_stop-recurring-agentic-bugs/answer.md)
- **想搞清 pstack 围绕“熵”做了哪四台机器、以及“信噪比 vs 反熵增”的物理本质与大一统** → 直接进 [05：“熵”与“信噪比”的物理本质与四台真实机器](./05_entropy-vs-snr/answer.md)
- **想进阶驾驭 AI 的高阶提示词能力（何时、哪种场合、怎么说、L0–L3 四层段位）** → 直接进 [06：驾驭 AI 的高阶提示词能力与四时机作战图](./06_advanced-ai-steering/answer.md)
- **想装 Skill 又怕装多了污染上下文、踩跨工具渗漏或卸载残留坑** → 直接进 [07：Skill 最小副作用安装指南（五大污染面 + L0–L4 隔离阶梯）](./07_skill-install-without-pollution/answer.md)
- **看到土豆姐不仅反 Spec 还不让留注释、想知道她到底怎么想以及这观点有没有道理** → 直接进 [08：代码里不要留注释——思想骨架、源码实测与正反拆评](./08_why-no-comments/answer.md)

---

## 看完还想深挖？去另外三层

- **想把 pstack 的好思想直接喂给外部业务仓的 Coding Agent（无图、跨 harness、按状态或单任务取用）** → 进 [`_for_coding_agents/`](../_for_coding_agents/README.md)
- **想按步骤系统跑通一次真实任务，或抄走分布式容错 / Patch-ID / 盲测消融** → 进 [`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md)
- **想看 skill 怎么长出来的、查单 skill 源码拆解与外部实验强度** → 进 [`_digested/`](../_digested/README.md)（特别是 [为什么会有这么多 Skill](../_digested/05_skill-reference/why-skills.md)）
- **想知道这套文档怎么用自动门禁防漂移** → 跑 `python3 _digested/07_doc-checker/check_docs.py`（规则见 [维护约定](../_digested/MAINTAINING.md)）
