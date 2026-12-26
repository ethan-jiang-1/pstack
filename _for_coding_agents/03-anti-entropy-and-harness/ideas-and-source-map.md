# 03-anti-entropy-and-harness 深挖细则、降级损失与启发式追问

> **本页定位**：[`BRIEF.md`](BRIEF.md) 的无重叠补充——只收录容易踩坑的源码级细则、脱离 Cursor 时的降级损失与面对规则退化难题时的推导追问。不点外链即可独立使用；表中链接指向公开上游 GitHub 源码供按需深挖。

---

## 1. 容易漏掉的源码级细则与边角速查

| 场景 / 容易做偏的地方 | 源码里的硬细节（为什么关键） | 可选深挖（上游 GitHub） |
|---|---|---|
| `eval` 盲测时怎么避免“盲测了半天其实全满分或全零分” | 正式放量前先做 1 次基线试跑（pilot baseline），先排除天花板效应（全过）与地板效应（全挂）再扩展重复次数 | [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| `eval` 评测散文/判断质量时只信模型裁判 | 当产出物是给人读的散文或判断时，除异厂商裁判分外，**必须附脱敏的基线 vs 变体成对样本给人类直接品判** | [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| `reflect` 改到哪里才不污染上游缓存 | 严禁直接修改插件缓存目录（如 `plugins/cache/`）；审批前明示目标本地路径，获批后只复制到本地工作区/用户 skill 目录编辑，**绝不顺手开 PR 或 push** | [`skills/reflect/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) |
| 什么时候不该用 `automate-me` | 想建一个特定任务型 skill 或单一窄流程（如“怎么写 commit message”）时不用 `automate-me`；它只用来把跨 2 段以上历史切片稳定出现的个人通用风格收拢成 `-mode`，且坚持“引用路径、绝不内联抄写其他 skill” | [`skills/automate-me/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md) |
| 新写一份 Skill 怎么防止发胖和空话 | 聚焦触发面与非默认规则，删掉任何模型默认就懂的废话（“保持清晰沟通”不配成节），不做强迫对称章节 | [`playbooks/authoring-a-skill.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) |
| 一次性大工程走 `figure-it-out` 时怎么把握严谨度 | 严谨度表现为**门禁与可核查产物**，而不是喊“更努力一点”；单向门与大影响面提档，可逆低风险降档，脚手架与验证基线永远排在业务特性前面，且先抓变更前基线让后续检查读成“旧值 vs 新值” | [`skills/figure-it-out/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md) |

---

## 2. 跨 Harness 降级损失与补救（脱离 Cursor 时真正丢了什么）

| 缺失的原生条件 | 实际会丢掉什么保障（不只是“换个工具”） | 实战补救做法 |
|---|---|---|
| 宿主不提供可程序化读取的会话 transcript JSONL | 无法做 `no-prose` / `eval` 里最硬的“文件究竟是被 Agent 打开读过，还是只躺在系统提示里”以及“有没有偷看 git 历史/兄弟分支”的泄漏审计 | 在盲测沙箱中通过独立只读临时目录（剥离无关分支与 git 历史）物理切断泄漏通道，并在报告里明写未审原始 transcript |
| 宿主不支持 `disable-model-invocation: true` | 难以从机制上彻底关掉自动发现，高相似规则仍可能在无关任务里被误拉进上下文稀释注意力 | 严控常驻根文档长度，把重流程放进需显式路径读取的子文档，触发条件写成窄、互斥的显式口令 |
| 无内置多厂商盲测编排 | 容易退化为同一厂商模型自评（受同源偏好与长度偏置污染） | 至少用另一家模型 API/CLI 做离线双序成对盲评，若只能单厂商则优先扩大确定性自动化探针覆盖面并明写局限 |

---

## 3. 深度思考框架与启发式追问

### 3.1 四条权衡张力轴
1. **常驻文字提醒 × 零常驻成本硬门禁**：往根文档补两句话只需 10 秒，却永久稀释每轮注意力且跳过不报错；做成类型/报错直指替代路径的 Lint 前期花 15 分钟，之后平时 0 token、犯错毫秒必红。
2. **激进减法（`no-prose`）× 安全红线兜底**：删重述代码废话立竿见影，但安全、并发、权限与生产运维等低频高损规则在真代码强制落地前必须保留文字防线。
3. **显式路由确定性 × 静默漏触发代价**：手动显式入口消灭了语义误选，代价是忘敲入口就裸奔；核心底线必须由 CI/Hook/编译兜底，而不只靠显式口令。
4. **当下一次修完 × 仓库结构复利**：第一次撞坑先干净修完；满 2 次再升维仓库结构；一次性大工程不急着抽成永久框架。

### 3.2 面对治理或规则退化难题时的 5 个启发式追问
1. **如果明天进来一个只打开了当前 2 个文件的失忆 Agent，它照抄最近例子写出的代码会不会踩中我刚修过的坑？** 我有没有在同一波删掉会误导它的旧 API 与死代码？
2. **我想往 `AGENTS.md` 加的这句话，为什么不能变成编译报错、类型签名、报错直指替代路径的 Lint 或回归测试？** 我能不能先证明更高阶层确实拦不住？
3. **我刚加的新检查，有没有拿真实历史故障 commit（或最小破坏改动）亲眼跑出过红灯？** 检查落地之后，我有没有把原来重复提醒的散文删干净？
4. **这次用来验证新规则或新 Prompt 的测试，有没有泄露考场词、追问自报，有没有配未改对照组与无关负向控制任务？**
5. **从这次长会话提炼的经验，6 个月后还成立吗、会实质改变未来动作吗？** 凡脚本能拦的，我是不是放进了检查 backlog 而不是继续塞进散文？
