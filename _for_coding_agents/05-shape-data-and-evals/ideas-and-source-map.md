# 05-shape-data-and-evals 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 与三份主题深挖页的无重叠补充：只收正文未展开的源码级边角细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| 函数参数都改成了具名对象参数，结果热路径掉性能 | 具名对象参数适用于普通业务/公开接口；在每帧渲染、词法/语法解析器等紧密热循环里，对象分配开销显著，应显式豁免回位置参数 | [`typescript-best-practices/references/patterns.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/references/patterns.md) |
| 新写的行为测试通过了，但不确定是不是把“只测不发生”写空了 | 每一条“某坏行为绝不发生”的断言，必须配对一条触发条件成立、能观察到它“确实发生”的阳性用例，否则断言可能因为触发路径根本没连通而永远报绿 | [`principle-test-behavior-not-implementation`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) |
| `eval` 测的是写给人读的散文、评审意见或架构判断，而非纯代码 | 除确定性探针与异厂商裁判分外，**必须给操作者输出脱敏的基线 vs 变体成对样本做人工盲审**，避免裁判的语言习惯与长度偏置替代人类品味 | [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| 跑 `show-me-your-work` 终审时，不同编码宿主把 transcript 存在哪 | Cursor 在系统提示给出的 `agent-transcripts/`；Claude Code 在 `~/.claude/projects/<slug>/`；Pi 在 `~/.pi/agent/sessions/--<slug>--/`；Codex 在 `~/.codex/sessions/` 中首行 `payload.cwd` 匹配当前工作区的文件——严禁跨项目全局扫描 | [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) |
| 计划内大重写被要求“每步保持中间态完全兼容”，胶水越糊越厚 | `outcome-oriented-execution` 专门授权在有明确阶段规划的重写中放弃一次性过渡兼容代码，但必须事先声明临时破碎范围、对活跃改动区保持高信号检查、并在终态执行全量静态与运行验证 | [`principle-outcome-oriented-execution`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-outcome-oriented-execution/SKILL.md) |
| 用 TLA+ / `statechart` 检验复杂状态机时，状态图炸到几百条边看不清 | 用 `--view` 把内部变量折叠成操作者语言，控制在 ≤20 条箭头、≤500 个 TLC 状态；合并状态时绝不把 `breaks` 降级成 `mayBreak` 或把破坏不同 `INVARIANT` 的状态混在一起，并把隐藏的步列在交接里 | [`statechart`](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 目标仓是动态类型语言（Python / 无严格 TS 的 JS），缺编译期穷尽与品牌原语 | 少了编译器在写代码瞬间拦截非法状态与原语混传的零成本防线 | 在系统边界用 Pydantic / Zod / JSON Schema 强制一次性解析，核心模块配 `pyright` / `mypy --strict` + `Literal`/`NewType`/`assert_never` 纳入 CI 必过门禁 |
| 宿主只能调单一厂商模型 | Eval 盲评、`arena` 选底座与 `decisions.tsv` 终审退化成同家族自评，挡不住同源偏置与长度偏好 | 最大化确定性探针占比（把主观评分面压到最小）；关键改动导出脱敏基线 vs 变体成对样本由人盲审，并在 `Attention` 明标同厂商局限 |
| 宿主无 `/loop` 原生唤醒或无落盘 transcript JSONL | 长程闭环易提前停摆，且无法从原始日志核验候选是否真读过变体或偷看 git 历史 | 盲测用剥离 `.git` 历史与无关分支的独立临时目录物理隔离防泄；长程循环改由外部脚本按冻结谓词触发唤醒，并在日志里明确记录未审 transcript |
| 无 `worker.md` 自动首行注入机制 | 子代理在多级委派中极易偷偷加流程、开 draft PR 或用提问卡住无人值守流程 | 把“kickoff bar 即全部 bar、可逆自决、仅 4 类不可逆暂停”压成 4 行硬条款直接贴进每次子代理派活首段 |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **构造式建模 × 最简全函数刹车**：把非法状态消灭在类型里能删掉大片防御分支，但条件反射给一切套品牌和嵌套类型又会制造阅读税——只有当宽松类型逼你写 `!`、`as` 或“不可能走到”的 `throw` 时才收紧。
- **放手中间 `How` × 锁死验收防作弊**：中间越少手把手教步骤，Agent 越能找到更短路径；但前提是右头的验收不可被弱断言、代理信号或考场泄题蒙混过关——任何放松验收的“放手”都是在加速产垃圾。
- **两头焊死 × 探索期丢弃原型**：访问模式与体验都没看清时就建重型 Schema 与全套 Eval，是在用水泥浇筑一个错问题；先拿零测试原型把形状看清并扔掉，再把真正的两头焊死。

### 动刀前的 3 把反问刀
1. **如果把整段中间实现全删掉重写，只留现有的输入 Schema、领域类型与外部行为验收，新实现有没有可能悄悄写坏业务却依然全绿？** 如果会，漏洞在两头，先补两头再写代码。
2. **如果一个偷懒的对手想让这套测试/Eval 报绿但线上功能或落盘数据其实是坏的，最便宜的作弊路径是什么？**
3. **我此刻花在写“步骤指令 / 内部判空 / 私有 Mock”的时间，能不能换成删掉一半逻辑的一个权威边界解析器、一个可辨识联合状态机或一条真表面断言？**
