# _for_coding_agents/AGENTS.md（定位、宪章标尺与持续生长门禁）

> **裁决顺序**：上游 [`skills/`](../skills/) 与 [`agents/`](../agents/) 源码 > [`_digested/MAINTAINING.md`](../_digested/MAINTAINING.md) > 本页 > [`README.md`](README.md)。
> **定位**：面向**外部业务仓 Coding Agent** 的**自包含、可直接拷走**的宪章级参考层——剥离 Cursor 外壳，把 pstack 最锋利的工程思想写透供自主取用。**必须鲜明、简洁、有启发；严禁四平八稳端水腔、一二三死板 SOP、YAML frontmatter、SVG 与裸外部 URL。**

## 一、六稳态包 + 单刀增量池（落位边界）

| 子目录 | 吸纳范围 | 严禁混入 |
|---|---|---|
| `01-design-and-execution/` | 问题拉深、读码溯因、定形状、原型反转、安全重构、排障打前提、去坏注释与去 AI 腔 | 长周期过夜编排、多 PR 栈落地 |
| `02-verification-and-trust/` | 非作者 verdict、真表面验证基建、实跑证伪评审、性能口诀与七问、PR 防注入、栈合入与形式验证 | 普通日常编码规范、文档消融流程 |
| `03-anti-entropy-and-harness/` | 短视 Agent 公理、`correct` 四阶升维、散文盲测消融、防泄题 eval、会话过滤与显式路由 | 单次 PR 合并细节、过夜容错 |
| `04-delegation-and-autonomy/` | 护上下文、先拆共享写、Fresh 子代理、worker 反官僚、三拓扑、过夜容错、双记录召回与 decision trail | 业务需求分析、代码风格去噪 |
| `05-shape-data-and-evals/` | 传统软件边界/构造式建模 × 智能体四类 Schema 边界 + 确定性脚本杠杆 + 双编辑/盲测 Eval/冻结谓词，放手中间 `How` | 栈式 PR 合入、文档消融、日常重构全流 |
| `06-progressive-disclosure-and-discoverability/` | 四层渐进装载与 Turn-0 防污染、反重型 Spec 校准、Fresh Agent 冷启动四短路径与冷读活地图、30 秒溯源尺与抽象/目录扁平边界 | 过夜多 PR 编排、文档 3×3 盲测消融细节、栈合入状态机 |
| `focused-briefs/` | **持续新增内容主入口**：扁平单任务高频专项单页（可单文件拷走直投，免整包灌噪声） | 不抄整份 `SKILL.md`，不写步骤说明书 |

## 二、自包含可拷贝契约与文件分工

| 文件 | 便携红线（脚本强检） | 必须承载什么（零包装套话，严禁跨节复述） |
|---|---|---|
| `*/README.md` | 仅链本包内文件，**禁 `../` 越界链** | 状态（只标在索引 README）、适用边界、包内导航、**带触发情境的上游深挖指针** |
| `*/BRIEF.md` | 仅链本包内文件，无 frontmatter/SVG | 开篇一句直接亮剑（不写包装说明书）；固定承载：立场与公理 / 状态→动作与具体命令 / **红灯诊断镜** / 真实失灵边界 / 渐进深挖指针 |
| `*/ideas-and-source-map.md` | 仅链本包内文件，无 frontmatter/SVG | 不复述 `BRIEF.md`、不强迫对称：边角细则与触发深挖链 · 跨 Harness 降级损失 · 真正刺痛盲区的非对称追问刀 |
| `*/<topic>.md`（可选包内深挖页） | 仅链本包内文件，必挂本包 `README.md`，锚定上游源码 | `BRIEF.md` 按分支渐进披露的同目录硬参考（正反代码/契约表/盲测清单），零跨节复述与包装套话 |
| `focused-briefs/<slug>.md` | **零本地相对链**，必挂 `focused-briefs/README.md` | 开篇一句立判断（零拷文件套话）+ 红灯信号 + 高杠杆打法 + 真实失灵边界 + 2–3 把反问刀 + **带触发情境的渐进深挖指针** |

## 三、内容质量标尺：宪章水准与渐进披露

1. **先亮立场，严禁四平八稳**：开篇一句钉死核心判断，敢点破精力错配与反常识取舍；禁“一方面…另一方面…因地制宜平衡”端水腔，禁给标题自贴“宪章级”标签。
2. **删光模型默认废话与包装套话**：不写“小改动不上重流程”“做好测试”等 0 增益常识；“可拷走、不依赖 Cursor”只在 `README.md` 说明，绝不占用 Agent 正文首段注意力。
3. **渐进披露深挖指针（禁裸链接堆）**：所有上游 GitHub 源码链接（`https://github.com/cursor/plugins/blob/main/pstack/<path>`）必须写成**“撞到什么分支 → 读哪份源码（里面多了哪块正文未展开的硬货）”**，给 Agent 真实深挖动力，且不点链接正文已 100% 成立。

## 四、持续新增、防腐化与提交前门禁

1. **新内容默认扁平落 `focused-briefs/`**：建 `<slug>.md` 并在 `focused-briefs/README.md` 挂唯一索引；≥3 篇正交同主题单页反复同投时才升格建新包。
2. **源码保真、同步与淘汰**：遵守 [`STYLE.md`](../_handbook_for_agent_engineering/02_hardcore/meta/STYLE.md) 禁词表；上游变更同时波及稳态包与单页时同步更新；被模型内化或上游删除的条目及时合并/删除。
3. **提交前必跑唯一门禁**：`python3 _digested/07_doc-checker/check_docs.py` 必须 `0 finding(s)`（本卡守 ≤50 行 / ≤3,500 字符）。
