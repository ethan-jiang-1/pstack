# 05-shape-data-and-evals 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 与三份主题深挖页的无重叠补充：只收正文未展开的源码级边角细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| 做实跑证伪评审或影响面分析，部分风险暂时跑不出复现 | `interrogate` 只收实跑失败，但**必须公开列出所有 `Dropped` 条目与剔除原因**把推翻权交回给人；`blast-radius` 提炼 1–2 条单承重事实时，证不出必须诚实标 `unproven`，绝不靠嘴补洞 | [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) |
| 业务任务跑一半发现某个 skill 表现失常，想顺手改掉继续跑 | **严禁在业务任务中途把 skill 修改混进业务 diff**——失常 skill 单独开 PR 修改并用盲测 Eval 独立验收，否则改动既对审阅隐身又无法评估真实效果 | [`docs/guide/09-make-it-yours.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/09-make-it-yours.md) · [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| `eval` 评估快速估算 vs 方案二选一，或测给人读的散文 | 仅快速摸底（ballpark）允许单次运行并明标“单次”，仍必查报错与是否真执行；**方案二选一绝不许用单次估算**；给人读的散文/判断必附脱敏基线 vs 变体成对样本由人盲审 | [`benchmark-checklist`](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md) · [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| `show-me-your-work` 核真时，不同编码宿主的本地 transcript 目录在哪 | Cursor 在系统提示给出的 `agent-transcripts/`；Claude Code 在 `~/.claude/projects/<slug>/`；Pi 在 `~/.pi/agent/sessions/--<slug>--/`；Codex 在 `~/.codex/sessions/` 中首行 `payload.cwd` 匹配当前工作区的文件——严禁跨项目全局扫描 | [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) |
| 函数都改具名对象参数后热路径掉性能，或计划内大重写被逼保留兼容层 | 具名对象参数在每帧渲染、词法/语法解析器等紧热循环豁免回位置参数；计划内大重写按 `outcome-oriented-execution` 事先声明临时破碎范围、省去一次性兼容胶水并在终态全量静态与运行验证 | [`typescript-best-practices/references/patterns.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/references/patterns.md) · [`outcome-oriented-execution`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-outcome-oriented-execution/SKILL.md) |
| 用 TLA+ / `statechart` 检验状态机时，状态图炸到几百条边看不清 | 用 `--view` 折叠成操作者语言，控制在 ≤20 条箭头、≤500 个 TLC 状态；合并状态时绝不把 `breaks` 降级成 `mayBreak` 或混并破坏不同 `INVARIANT` 的状态，并在交接里列出被隐藏的步 | [`statechart`](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 目标仓是动态类型语言（Python / 无严格 TS 的 JS） | 少了编译期穷尽检查与原语品牌拦截的零成本防线 | 边界用 Pydantic / Zod / JSON Schema 强制一次性解析，核心配 `pyright` / `mypy --strict` + `Literal`/`NewType`/`assert_never` 入 CI 必过门禁 |
| 宿主只能调单一厂商模型 | Eval 盲评、`arena` 选底座与 `decisions.tsv` 终审退化成同家族自评，挡不住同源与长度偏置 | 最大化确定性探针占比；主控亲读全部候选、导出脱敏成对样本由人盲审，并在 `Attention` 明标同厂商局限 |
| 宿主无 `/loop` 唤醒或无落盘 transcript JSONL | 长程闭环易提前停摆，且无法核实候选是否真读了变体或偷看 git 历史 | 盲测用剥离 `.git` 历史与无关分支的独立临时目录物理防泄；长程循环用外置脚本按冻结谓词唤醒，并在日志明写未审 transcript |
| 无 `worker.md` 自动首行注入与只读 delegate skill | 子代理易在多级委派中私加门禁、修改验收围栏或卡住无人值守流程 | 把“kickoff bar 即全部 bar、可逆自决、4 类不可逆暂停”压成 4 行硬条款贴进派活首段；由主控持有只读验证脚本，绝不交由被测者修改 |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **结构合法（Schema）× 语义正确（Eval）**：在智能体开发里，Schema 只消灭“结构非法态”，挡不住模型一本正经地吐出字段齐全却语义错误的结果；右头 Eval 脱离左头 Schema 又会被格式抖动与垃圾状态淹没——两头咬合缺一不可。
- **放手中间 `How` × 确定性入脚本**：给 Agent 自由不是让它每次徒手重复确定性工作——确定性越早沉淀成可重跑脚本与权威 Schema，留给 Agent 发挥判断力的空间才越干净、越值钱。
- **构造式建模 × 最简全函数刹车**：把非法状态消灭在类型里能删掉大片防御分支，但条件反射套品牌与抽象会制造阅读税——只有当宽松类型逼你写 `!`、`as` 或“不可能走到”的 `throw` 时才收紧。
- **盲测裁判 × 人类品味终审**：异厂商盲评能对冲作者自恋，但绝不能替代工程师自己的品味——主控必须亲读每一份候选，与裁判分歧时先审评分表。

### 动刀前的 3 把反问刀
1. **如果把整段中间实现全删掉重写，只留现有的输入 Schema、`named data shape` 与外部行为验收，新实现有没有可能悄悄写坏业务却依然全绿？** 如果会，漏洞在两头，先补两头再写代码。
2. **我正准备让 Agent 反复做、或正准备在 prompt 里分步教它的这件事，有没有一半其实该写成 30 行可重跑脚本（`build-the-lever`）？**
3. **如果一个偷懒的对手想让这套测试/Eval 报绿（或靠喊几条原则名蒙混过关）但线上行为其实是坏的，最便宜的作弊路径是什么？**
