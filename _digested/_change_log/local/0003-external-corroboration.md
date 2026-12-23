# 本地修订 0003: 外部材料的引入

**日期**: 2026-10-20

**上游版本**: `0.15.25`（`plugin.json`），未变化

**上游位置**: `6f131f1`（`origin/main` 的 tip），没有新的上游提交

**本地合入**: 无。本次只改三个下划线目录，首次把 pstack 之外的来源引入消化层

## 核心主题

前两份记录都在解决"解读与源码对不对得上"。这次解决另一个问题：**这些解读凭什么值得信。**

外面已经有人在讨论 pstack，而且讨论分得很开——有换个人就能重跑的对照实验，有只读源码就得出同样结论的独立重建，有生产团队从相反方向收敛到同一拓扑，也有"这是过度设计"的主流评价和"我要我的 agent 懂我，不是懂她"的立场批评。这些材料之前一条都没进过三个目录。

## 这次新立的边界

外部材料**不能混进 `system/` 与 `patterns/`**。那两个目录的每句断言都要能落回 `skills/**/SKILL.md`，读者可以自己 `grep` 验证；外部材料的可信度是另一个维度，混进去会让两种断言看起来一样。

所以单开一层：

| 位置 | 回答什么 | 可信度来源 | 被允许引用外部来源 |
|---|---|---|---|
| `_digest/system/`、`_digest/patterns/` | 系统怎样组织、为什么这样拆 | 源码 | **否**，只在需要时说一句并链到 `landscape/` |
| [`_digest/landscape/`](../../06_comparisons-and-critiques/README.md) | 有没有独立证据、同类怎样、批评成立在哪 | 来源分级 | 是，本目录唯一一处 |
| `_faq_on_digest/` | 我此刻该怎么做 | 结论对齐源码 | 间接，只链到 `landscape/` |
| `_handbook_for_agent_engineering/` | pstack 的概念与用法 | pstack 源码，逐页映射 | 间接，每章一节「外部对照」给出判断与链接 |

## 按文件域拆解

### `_digest/`

| 文件 | 变更 | 说明 |
|---|---|---|
| `landscape/README.md` | 🔴 新增 | 来源分级（源码 / 可复现实验 / 生产实践 / 一手自述 / 二手转述）、三条读法、"读到 N 个 skill 先当它过时"的实用规则 |
| `landscape/corroboration.md` | 🔴 新增 | 六个设计赌注逐条：源码位置、外部印证强度、**它在哪里不成立**。附"有共鸣不等于对"的立场声明 |
| `landscape/alternatives.md` | 🔴 新增 | 四个轴（谁决定触发 / 有没有判断层 / 谁收口验证 / 绑几个 harness）、四条路线、pstack 被外认的四项独有与一项劣势 |
| `landscape/critiques.md` | 🔴 新增 | 七条批评逐条判成立与否，另列三条"其实不成立"和三道自检题 |
| `figures/landscape-bets.svg` | 🔴 新增 | 六个赌注 × 外部印证 × 裂缝的三列图 |
| `figures/router-philosophies.svg` | 🔴 新增 | 三种选路哲学的并列对照，含实验结论与各自代价 |
| `system/invocation-model.md` | 🟡 已改 | 新增「这个选择的真正代价」：router 是开工前的固定上下文成本；失效是静默的（忘输入入口不报错）。关键洞察补第 5 条："单一入口把'选错'换成了'忘了'" |
| `patterns/subagent-topology.md` | 🟡 已改 | 新增「三个 fan-out skill 只在合并规则上不同」：`swarm` / `arena` / `interrogate` 的派什么、回来什么、合并规则、谁拍板四列对照 |
| `README.md` | 🟡 已改 | 目录树加 `landscape/`；"想知道它站不站得住"作为第四种阅读深度；入口表加三行 |
| `MAINTAINING.md` | 🟡 已改 | 五层边界表加一行；页面契约新增 `landscape/` 页契约；写作约定补外部来源引用方式；不变量补两条 |

### `_faq_on_digest/`

| 文件 | 变更 | 说明 |
|---|---|---|
| `15_is-it-over-engineered/` | 🔴 新增 | 重是真的，但按风险缩放；三份成本；什么时候不值；三道自检；只想轻用时的减配顺序 |
| `16_is-there-evidence/` | 🔴 新增 | 依据分三层（结构事实 / 设计判断 / 外部证据），每层各自的检验方式与失效条件 |
| `17_why-not-another-framework/` | 🔴 新增 | 先找瓶颈在哪一层再选框架；四个瓶颈对应四类需求；自己做一次对照的三个数字 |
| `README.md` | 🟡 已改 | 表格加 15–17；"问题的边界"加三条；阅读路径加一条；开头指向 `landscape/` |

### `_handbook_for_agent_engineering/`

| 文件 | 变更 | 说明 |
|---|---|---|
| `manual/*.md` 六章 | 🔴 已改 | 每章的「背后的判断」之后新增 `### 它不解决什么`（代价与能力边界）与 `### 这一节的外部对照`（一条判断 + 一条链接） |
| `README.md` | 🟡 已改 | 新增「这份手册不管什么」：用表格把"值不值得用"分流到 `landscape/` 与 FAQ；"读完了还缺什么"加一行 |
| `manual/README.md` | 🟡 已改 | 说明每章开头「背后的判断 + 两个小节」这组三层结构的读法，并指向 `landscape/` |
| `PLAN.md` | 🟡 已改 | 结构约束第 3 条改成"每章固定三层"；第 2 条补充"纯文本不配图"是体裁选择，图在 digest |

## 外部来源清单与强度

这张表是三个目录里**唯一**的外部链接登记处。其他页面提到外部结论时只写判断并链回 `landscape/`，不重复这里。

| 来源 | 类型 | 提供了什么 | 局限 |
|---|---|---|---|
| [第三方框架对照项目（SDLC Agent-Skill Wiki）](https://pmackay.github.io/sdlc-wiki/framework/pstack) | 独立重建（只读源码的二手整理） | 独立重建了 router 唯一性、`skip` 留痕、引用义务、证据要落到真实表面；指出 pstack 在这批框架里唯一没有跨 harness 标记；命名了几项 pstack 首创 | 读的是一个较早的版本（记 47 skills、23 principles）；不是实验 |
| [ThinhDA 的 router 对照实验](https://thinhdanggroup.github.io/pstack-skill-router/) | **可复现实验** | 两个 description 高度重叠的 skill，跨三个模型各跑十次：无 router 几乎全错，加 router 全对；互换 description 仍错。给出 router 的固定成本与静默失效 | 在 Claude Code 上做的移植，不是 Cursor 原生；单一 skill 对，N=10 |
| [Desty 对 90 个 commit 的阅读](https://desty.github.io/en/blog/81-pstack-merge-without-review/) | 二手 + 复现 | 实跑复现了 patch-id 规则（rebase 只动别的文件则 patch-id 不变，同一文件被改则变）；指出"砍掉 19 条新模型不需要的指令"而结构约束一字未动 | 作者的复现只覆盖 patch-id 一条规则 |
| [Cognition: Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) | 生产实践 | 写入单线程、其他 agent 在周围提供智能；干净上下文审查者平均每 PR 抓两个问题（58% 严重）；审查者**最好不共享**上下文 | 描述的是他们自己的产品，不是 pstack；指标来自他们自己的环境 |
| [EMNLP 2025: Beyond the Surface, Measuring Self-Preference in LLM Judgments](https://aclanthology.org/2025.emnlp-main.86/) | 论文 | LLM 评判者偏好自己输出的偏差可以被测量与打分 | 论文本身不谈 pstack；结论迁移需要一步推理 |
| [Tenten：验证与合并机制](https://developer.tenten.co/pstack-verification-agent-merge) | 二手转述 | 三项替代人工评审的机制；两千多个 PR 是自报、未审计；作者自陈大部分是维护性改动 | 版本较早（记 26 skills / 24 principles）；是总结不是一手材料 |
| [Hashnode 讨论](https://hashnode.com/posts/pstack-verification-agent-merge/6ac317e53012cf1f82d10cb9) | 社区提问 | 最锋利的一条外部追问：验证者与作者同基座模型时，独立性有多少 | 是提问，不是结论；页面正文抓取不全 |
| [pstack 作者访谈（Matt Pocock，转录）](https://youtube-transcript.ai/docs/live-poteto-creator-of-pstack-on-shipping-1-000-s-of-pr-s-a) | 一手自述 | 三层验证替代人工评审；"我在 token 不用算钱的实验室工作，所以不能说这套适合所有人照搬"；一次性不可验证的领域没有答案 | 转录的摘要，原话需要回听；有立场 |
| [Cursor 论坛：非技术用户](https://forum.cursor.com/t/any-non-technical-devs-founders-figure-out-how-to-use-pstack/169487) | 社区反馈 | 非技术背景用户被挡在门外 | 单一个例，不能推广 |
| [HN 上关于"这些栈来自作者日常习惯"的评论](https://news.ycombinator.com/item?id=50001225) | 社区评论 | "我要我的 agent 懂我，不是懂 poteto" | 匿名评论，是立场不是证据 |
| [Rob Shocks: Pstack Is Agent Overkill. Use It Anyway!（YouTube）](https://www.youtube.com/watch?v=lUhXa8GiXns) | 一手自述（评测者实测） | 主流评价的标题级概括：重，但有效；同任务 30 分钟 vs 1 小时、多抓三条假声明 | 视频本身未能直接抓取，该数字转引自 desty 页；未独立核实 |
| [Flavio Copes 的 pstack 深读](http://daily.dev/posts/a-deep-dive-into-pstack-evqbnto9j) | 二手 | 拿更轻的 `fstack` 作对比 | 未逐条核对 |
| [shiwenbin1617/pstack](https://github.com/shiwenbin1617/pstack)、[antigravity-potatoes](https://github.com/theBenForce/antigravity-potatoes)、[pstack-claude](https://github.com/michael-denyer/pstack-claude) | 第三方移植 | 移植需求真实存在，移植成本也真实 | 未读代码，只看描述 |
| [Agent Skills 规范](https://agentskills.io) | 一手规范 | skill 目录与 frontmatter 的通用格式；`patterns/harness-mapping.md` 与 `reflect`、`automate-me` 两份 skill 解读页把它当作没有 skill-authoring 工具时的手写依据 | 是格式规范，不是对 pstack 的评价；页面里只出现名字，URL 只登记在本表 |
| [pstack 中文学习站：大家怎么说](https://pstack.ganhai.cloud/en/voices) | 二手聚合（社区评价） | 收集 Theo、Flavio、Matt Pocock、Rob Shocks、Damon Chen、kayvane、Zenn、HN 等评价，正反都收 | 非官方站点；引文经过节选，版本多为较早 |
| [pstack 中文学习站：i shipped 1000 PRs last month](https://pstack.ganhai.cloud/en/from-poteto/shipped-1000-prs-zh/) | 一手自述（非官方翻译） | 作者说上个月 1,000 个 PR、这个月有望翻倍；提到 `/goal`、`/loop`、`/swarm` 与 cloud agents | 非官方翻译；数字自报；文章时间 2026-08-19 |
| [pstack 中文学习站：Loops You Can Trust](https://pstack.ganhai.cloud/en/from-poteto/loops-you-can-trust-zh/) | 一手自述（非官方翻译） | 验证是 limiting step；早餐工厂/管理杠杆；每个重复失败变成 skill；每个阶段能停线 | 非官方翻译；长文，引用需回原文；作者有立场 |
| [pstack 中文学习站：The Complete Guide to pstack Pt. 1](https://pstack.ganhai.cloud/en/from-poteto/complete-guide-pt-1-zh/) | 一手自述（非官方翻译） | 每月 2,000 个 PR；verification skill 是 critical infra；feature map 是 materialized memory；非工程师也能验证 | 非官方翻译；数字自报；写于 2026-09-01 |
| [V2EX：编程已死，编程万岁](https://global.v2ex.co/t/1247995) | 社区讨论 | 中文社区对作者文章的讨论；支持、质疑营销、质疑前后说法矛盾都有 | 匿名论坛；单帖；立场先行 |
| [香港经济日报：驾驭 AI 黄金战队](https://paper.hket.com/article/4222348) | 二手转述（媒体） | 称 Lauren Tan 为「土豆姐」；2,500 PR/月；信任曲线；从人肉传声筒到抽身 | 媒体稿；数字未审计；抓取返回 403，只能据搜索摘要 |
| [Aperture wiki: pstack](https://aperture-daq.pages.dev/wiki/ai-tools/pstack) | 二手转述（wiki） | 把 pstack 解释为可组合 skill + 少量确定性 CLI；trust ladder、厨房隐喻、verification CLI、非工程师放大 | AI 起草的候选页；SpaceX AI 等人物说法与仓库不一致；数字自报 |
| [Theo 的 pstack 评测（YouTube）](https://www.youtube.com/watch?v=0oXOOlqVu5M) | 一手自述（评测者实测） | 称 pstack 是 underrated gem，自己更接近它；反对照单全收 | 一周体验；版本较早；未独立复跑 |
| [Damon Chen 的 /poteto-mode 实测](https://x.com/damonchen/status/2092428977495503104) | 一手自述（单例） | CWV 截图进 Cursor，开 `/poteto-mode`，指标全绿 | 单例；版本较早 |
| [kayvane: Building a multi-skill system](https://kayvane.com/posts/building-a-multi-skill-system) | 一手自述（单例） | 两天约 12 个 PR，diff 3–200 行，容易 review；看重 `poteto-agent` 与 principle 层 | 单例；当时 15 playbooks / 19 principles |
| [Zenn: pstack の skill 解説](https://zenn.dev/jnst/articles/pstack-cursor-plugin) | 二手教程 | 解释当时的 2 个 subagent 和 45 个 skill | 教程不是使用报告；版本较早 |

无法获取的来源（403 或不可达）：知乎专栏、`cio.com` 相关文章、`youtube.com` 直连。不引用这些，避免凭标题写论证。

## 一致性风险与处置

| 风险 | 处置 |
|---|---|
| 外部材料版本过时，与当前源码冲突 | `landscape/` 每处来源都标注了它读的是哪个版本；全部结论用"当时"或"某一版本"限定，只有与当前源码一致的才写成现在时 |
| `landscape/` 被当成第二事实来源 | `MAINTAINING.md` 五层边界表明确写：pstack 的定义永远在 `skills/` 与 `docs/guide/`；`landscape/` 只回答"凭什么信" |
| 外部链接失效 | 链接只登记在本文件；页面里只写判断 + 链回 `landscape/`，改登记处不牵动正文 |
| `system/` 与 `patterns/` 再次混入外部论证 | 允许它们各写一句结论并链到 `landscape/`（如 `invocation-model.md`），但不复制来源清单 |

## 优先级建议

1. **第一优先**：外部材料只加在 `landscape/` 与本文。下次再找到新材料，先进这里，再决定要不要在 FAQ 或手册里加一句判断。
2. **第二优先**：手册每章的「外部对照」只许有一句判断加一个链接。它变长就说明材料放错了地方。
3. **可选**：`landscape/alternatives.md` 的同类框架描述全部来自第三方，本仓库没有读过它们。如果要在这一页加断言，先去读对应仓库。

## 核对记录

- [x] 相对链接全部可解析（脚本 `links`）
- [x] 锚点全部存在（脚本 `anchors`）
- [x] 计数与源码一致（脚本 `counts`）
- [x] `landscape/` 每页有「一句话 / 一句话之后的展开 / 关键洞察或判断 / 来源」
- [x] 两张新图已渲染并检查文字不溢出（`rsvg-convert` + 括号约束检查）
- [x] 手册六章都有「背后的判断」「它不解决什么」「这一节的外部对照」（脚本 `contract`）
- [x] 三个下划线目录以外无改动（脚本 `guard`）
