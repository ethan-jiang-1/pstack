# 06-progressive-disclosure-and-discoverability/ — 渐进式披露、Fresh Agent 短路径发现与反重型 Spec

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：解决 Coding Agent 进仓时最常见的两极崩坏——**灌太多**（Turn-0 把几十份 Skill、长 Spec 与厚重 `AGENTS.md` 全倒进上下文，稀释注意力并制造路由遮蔽）与**全靠猜**（代码抽象套娃、旧 API 并存、缺运行面活地图，Fresh Agent 进仓像盲人摸象）。同时给出对 Poteto“反重型 Spec / 代码即最优 Spec”理念的**源码级校准**（她反对纸面规划官僚主义，但绝不放任 Fresh Agent 盲摸），并如实写清 pstack 在**抽象深度与目录结构**上管什么、刻意不管什么。不替代日常设计与重构全流（见 `01-design-and-execution`）、文档盲测消融流程（见 `03-anti-entropy-and-harness`）、多代理编排拓扑（见 `04-delegation-and-autonomy`）或两头 Schema 与 Eval（见 `05-shape-data-and-evals`）。

## 包内读物（按分支渐进披露）

| 文件 | 角色 | 什么时候读这份 |
|---|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主简报（常驻/单贴入口）** | 每次搭 Harness、设计仓库可发现性或决定“写不写 Spec”前先读：四条立场、四维落地总表、六个红灯诊断镜与四道真实失灵边界 |
| **[`progressive-loading-and-harness.md`](progressive-loading-and-harness.md)** | **深挖 1：渐进式披露与 Harness 按需装载（不多不少）** | 设计 Skill / Rules / `AGENTS.md` 分层装载、压缩 Turn-0 清单税、防路由遮蔽与跨工具污染、拆分 `references/` / `scripts/`、或用 Diátaxis 管技术文档时读 |
| **[`code-over-spec-and-fresh-discovery.md`](code-over-spec-and-fresh-discovery.md)** | **深挖 2：反重型 Spec、冷启动短路径与冷读活地图** | 评估要不要上 Spec-Driven 流程、给 Fresh Agent 建冷启动短路径（`/how`·`/why`·`/recall`·`session-pickup`）、或编写防漂移的 `verify-<app>` / `feature map` / 形式验证边界地图时读 |
| **[`abstraction-depth-and-layout.md`](abstraction-depth-and-layout.md)** | **深挖 3：抽象度、层级深度与目录布局边界（30 秒溯源尺）** | 判断代码是不是抽象过深、决定要不要删中间层/折叠 wrapper、设计模块封装防错 import，或规划 Skill / 活地图的扁平索引目录结构时读 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion** | 查源码级边角细则、不认 `disable-model-invocation` 的跨 Harness 降级补救、与 Spec-Driven 工具的衔接张力及 3 把动刀前反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **要核对 Poteto 对“无规划 skill / 代码即最优 Spec / 用代码规划”的原话与适用边界** → [`README.md`](https://github.com/cursor/plugins/blob/main/pstack/README.md) · [`docs/guide/02-poteto-mode.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/02-poteto-mode.md) · [`docs/guide/03-understand.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/03-understand.md) · [`docs/guide/04-design.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md) · [`playbooks/multi-phase-plan.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md)
- **要核对渐进装载四层（手动路由、路径作用域、`references/`、`scripts/`、主线程指针与冷读写作）** → [`poteto-mode/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md) · [`no-prose`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md) · [`typescript-best-practices`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/SKILL.md) · [`guard-the-context-window`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md) · [`playbooks/authoring-a-skill.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) · [`technical-writing`](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md)
- **要核对冷启动短路径、冷读活地图（`feature map` 与形式验证同步 commit）** → [`how`](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md) · [`why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) · [`recall`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md) · [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) · [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md)
- **要核对 30 秒溯源尺、反多余抽象与单文件局部正确公理** → [`minimize-reader-load`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`laziness-protocol`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md) · [`subtract-before-you-add`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md) · [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md)
