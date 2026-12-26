# _for_coding_agents/AGENTS.md（定位、自包含可拷贝与持续生长门禁）

> **裁决顺序**：上游 [`skills/`](../skills/) 与 [`agents/`](../agents/) 源码 > [`_digested/MAINTAINING.md`](../_digested/MAINTAINING.md) > 本页 > [`README.md`](README.md)。
> **定位**：面向**外部业务仓 Coding Agent** 的**自包含、可直接拷走**的宪章级思考参考层——剥离 Cursor 外壳，把 pstack 最锋利、可迁移的工程思想写深写透供自主取用。**必须鲜明、简洁、有启发；严禁四平八稳端水腔、严禁一二三死板 SOP、严禁加 YAML frontmatter、SVG 图与裸外部 URL。**

## 一、四稳态包 + 单刀增量池（落位边界）

| 子目录 | 吸纳范围 | 严禁混入 |
|---|---|---|
| `01-design-and-execution/` | 问题澄清、读码溯因、定形状、原型取舍、安全重构、最小实现与去噪 | 长周期过夜编排、多 PR 栈落地 |
| `02-verification-and-trust/` | 非作者 verdict、真表面验证基建、实跑证伪评审、性能口诀与七问、PR 守护、栈合入与形式验证 | 普通日常编码规范、文档消融流程 |
| `03-anti-entropy-and-harness/` | 短视 Agent 公理、`correct` 四阶升维、散文盲测消融、防泄题 eval、会话过滤与显式路由 | 单次 PR 合并细节、过夜容错 |
| `04-delegation-and-autonomy/` | 护上下文、先分离共享写再并发、Fresh 子代理、worker 反加码、三拓扑、过夜容错、双记录召回与 decision trail | 业务需求分析、代码风格去噪 |
| `focused-briefs/` | **持续新增内容主入口**：扁平单任务高频专项单页（可单文件拷走直投，免整包灌噪声） | 不抄整份 `SKILL.md`，不造空壳跳转页 |

## 二、自包含可拷贝契约与文件分工

| 文件 | 便携红线（脚本强检） | 必须承载什么（严格分流，不重不漏） |
|---|---|---|
| `*/README.md` | 仅可链本包内文件，**禁 `../` 越界本地链** | 状态（`live-with-pending` / `live`，只标在索引 README）、适用边界、包内 `BRIEF.md` 与 `ideas-and-source-map.md` 导航、可选上游 GitHub URL 清单 |
| `*/BRIEF.md` | 仅可链本包内文件，无 frontmatter/SVG | 固定 4 块自包含结构：① 核心思考框架 ② 状态→思路与暗坑（规则写透不靠外链补全）③ 跨 Harness 原语 ④ 主动留白与反面躲避 |
| `*/ideas-and-source-map.md` | 仅可链本包内文件，无 frontmatter/SVG | `§1` 深度细则与边角查漏（不复述 `BRIEF.md`，配公开上游 GitHub URL 深挖）· `§2` 跨 Harness 降级损失 · `§3` 权衡张力轴与启发式追问 |
| `focused-briefs/<slug>.md` | **零本地相对链**（单文件可随时拷走），必挂 `focused-briefs/README.md` | 触发时机 + 底线 + 写透的开放式思路 + 主动留白 + 可选上游 GitHub URL 深挖（不写成死板表单模板） |

## 三、内容质量标尺：宪章水准（鲜明、简洁、有启发，严禁四平八稳）

1. **先亮立场，不端水**：开篇一句立住核心判断，敢直接点破常见工程精力错配与反常识取舍；严禁“一方面…另一方面…要平衡好…”这类谁都不得罪的教科书废话。
2. **只留能改变下一步动作的高密度信号**：删掉模型默认就会的正确废话（如“写清晰可维护代码”“做好充分测试”）；每条规则落在具体诊断红灯、可证伪标尺或清晰分界上。
3. **重启发而非灌步骤**：给反问刀、权衡张力轴与显式失灵边界（何时不该用），让外部 Coding Agent 面对陌生仓库能自己推导，不写机械表单或死板步骤。

## 四、持续新增、防腐化与提交前门禁

1. **新内容默认先落 `focused-briefs/`**：扁平建 `focused-briefs/<slug>.md` 并在 `focused-briefs/README.md` 挂唯一索引（根 `README.md` 不抄全表防漂移）；只有 ≥3 篇正交同主题单页反复被同时投喂时，才升格建新包。
2. **深挖外链只指公开上游源码**：所有可拷贝内容如需深挖参考，使用 `https://github.com/cursor/plugins/blob/main/pstack/<path>` 命名链接（脚本自动反查本地源码存在性），且**不点外链正文也必须 100% 成立**。
3. **源码保真、联动与淘汰**：不把本仓消化视角冒充上游原文，遵守 [`STYLE.md`](../_handbook_for_agent_engineering/02_hardcore/meta/STYLE.md) 禁词表；上游变更同时影响稳态包与单页时同步刷新；被模型内化或上游删除的条目及时合并/删除。
4. **提交前必跑唯一门禁**：`python3 _digested/07_doc-checker/check_docs.py` 必须 `0 finding(s)`（本卡须守 ≤50 行 / ≤3,500 字符）。
