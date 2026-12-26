# 01-design-and-execution 深挖细则、降级损失与启发式追问

> **本页定位**：[`BRIEF.md`](BRIEF.md) 的无重叠补充——只收录容易踩坑的源码级细则、脱离 Cursor 时的降级损失与面对陌生代码库时的推导追问。不点外链即可独立使用；文末及表中链接指向公开上游 GitHub 源码供按需深挖。

---

## 1. 容易漏掉的源码级细则与边角速查

| 场景 / 容易做偏的地方 | 源码里的硬细节（为什么关键） | 可选深挖（上游 GitHub） |
|---|---|---|
| 写完功能后不知如何拆分并行与自审 | `feature` 的吞吐检查点固定四项（阻塞前置步 / 独立工作流 / 共享可变状态 / 最小安全拆法），**仅这四项**在确实不适用时保留并写 `n/a: <reason>`，而不是静默删行；且 `laziness-protocol` 不覆盖“实现与审查分离” | [`playbooks/feature.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md) |
| 把 `why` 当成“读完代码猜动机” | 动机必须从 `git log`、提交信息、PR 与关联记录回答，引用作者原话；找不到记录直接说没有，推断部分显式标明，不编造“设计意图” | [`skills/why/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) |
| 修 Bug 时该不该强行先写单测（TDD） | 本地测试路径便宜且清晰时先红后绿、失败测试排在修复提交前；若复现依赖重型集成环境或路径尚不明，跳过 `tdd` 改先抓真表面复现，不硬写脆单测 | [`skills/tdd/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) · [`playbooks/bug-fix.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md) |
| 审 `no-comments` 时误删合法注释或放过伪装抑制 | 对 `no-comments` 审查报告要做反查：驳回越界改业务码、误删合法例外、漏查 lint/TS 安全抑制（`@ts-ignore` 等）；如果连续两次产出被驳回，不再盲目重跑，标记失败并公开遗留项 | [`skills/no-comments/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) · [`agents/comment-sicko.md`](https://github.com/cursor/plugins/blob/main/pstack/agents/comment-sicko.md) |
| 重构提交如何排布才方便审阅与回滚 | 按顺序叠成独立保绿提交：先提交纯减法（删死代码/折平单调用层），再提交结构重塑，最后提交清理；每步都保持行为锚全绿 | [`playbooks/refactoring.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md) |
| 怎么把写出来的英文/中文技术文档真正去 AI 腔 | `unslop` 不仅禁 AI 词汇（delve/crucial/pivotal），还明确禁空泛隐喻名词（substrate/paradigm/ratchet/flywheel/north star）、禁“not just X, but Y”与中置冒号连接、要求一句话一个观点且能指明具体机制或数字 | [`skills/unslop/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) · [`skills/technical-writing/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/technical-writing/SKILL.md) |
| 写 TypeScript 时的边界与类型纪律 | 外部数据只在入口处校验转强类型，内部用可辨识联合与品牌原始类型让非法状态无法表示，拒绝到处散落可选链兜底 | [`skills/typescript-best-practices/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/SKILL.md) |
| 给共享包或公共 API 起步 | 先写面向调用方的 README 或简短教程再倒推实现代码，把文档当作自检目标；对未定型的抽象设计稿不跑重型对抗评审，用原型定方向 | [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md) |

---

## 2. 跨 Harness 降级损失与补救（脱离 Cursor 时真正丢了什么）

| 缺失的原生条件 | 实际会丢掉什么保障（不只是“换个工具”） | 实战补救做法 |
|---|---|---|
| 无独立的 `comment-sicko` 专用子代理 | 同一会话里自己审自己刚写的代码注释，顺从与确认偏置极强，很容易把替坏设计辩护的注释当成“有用解释”放过 | 务必另开一个**零实现历史**的干净子代理（或新会话）只喂 `git diff` 审注释 |
| 无 `cursor-team-kit` 的 `/deslop` 快捷入口 | 容易漏掉顺手加的兼容分支、防御性死代码和未使用的临时封装 | 在提交前固定多加一拍“按 hunk 反向审 diff：每一行不加会怎样？” |
| 无强制前门把多步清单写入 todo | 强模型在长任务后半段极易把“行为锚 / 复现 / 去噪”几步概括掉而静默跳过 | 跨文件任务动工前把关键验收项写进当前工具的任务清单或本地草稿，缺项明写 `n/a: <reason>` |

---

## 3. 深度思考框架与启发式追问

### 3.1 四条权衡张力轴
1. **极简 diff（`laziness-protocol`）× 根因重切（`redesign-from-first-principles`）**：首次修 Bug 偏向最小改动；同一处连续出现绕路补丁或第 2 次撞同一面墙时，继续小补只会把地基越糊越歪，此时果断切换为一次到位重切边界。
2. **原型探索（`prototype`）× 工程收口（`feature`）**：探索期要的是低成本看清方向（零单测、多变体同屏切换），收口期要的是最小可维护实现——两套标准绝不能混在同一份代码里，分水岭是“待定决策是否已拍板”。
3. **写注释解释 × 改代码形状**：每写一行解释“为什么这里这么绕”的注释，本质都在用散文补贴坏结构；只为“我们无法改变的外部事实”留注释，自家代码的反直觉行为应改到无需注释。
4. **先写代码验证 × 先对齐需求**：原型能极快证伪技术与交互假设，但替代不了业务口径与合规拍板；方向未定时的“先做一个看看”必须明示为一次性丢弃原型。

### 3.2 面对陌生任务时的 5 个启发式追问
1. **我是在顺着一个浅问题或用户的猜测假设埋头写代码，还是该先停一下拉深问题？** 扔掉二手转述后，最原始的一手源码、提交记录或日志在哪？
2. **如果必须画出第二套截然不同的代码形状，它长什么样？** 与第一反应比，哪一套让状态归属更唯一、调用方认知更少？
3. **我正准备加的这个 `if` 或 `try/catch`，是在处理合法边界，还是在藏一个本不该产生的非法状态？** 系统第一次走歪的那一行在哪？
4. **这次改动安全所依赖的那一条承重事实是什么？** 我的把握停在“嘴上说 / `file:line`”，还是已经写小脚本调真实代码跑出结果？
5. **如果这是一次重构，我的行为锚够不够硬（不只靠类型检查和 Lint），重命名有没有漏掉字符串和文档，改完后阅读负担有没有真实下降？**
