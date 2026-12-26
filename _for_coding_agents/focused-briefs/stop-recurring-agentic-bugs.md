# 根治业务仓与 Agentic 系统边角 Bug 反复复发

> **核心判断**：边角 Bug 修完又冒，不是因为 Agent 记性差，而是你拿“改 Prompt 和往文档补两句注意事项”去治本该由编译器、状态机和 Lint 物理封死的确定性漏洞——并且连错两次后还不敢停手打前提。

---

## 一、五条“拿软手段治硬 Bug”的红灯信号

1. **先问一刀：“把 LLM 换成一个人按同样接口填参数，这错还会把系统搞崩吗？”答案是“会”，但你还在调 System Prompt** → 用概率手段糊确定性洞，必复发。
2. **反省结论是“在 `AGENTS.md` 补三条注意规范”** → 跳过文档不会有任何东西失败，这是阻力最小、杠杆最弱的敷衍交差。
3. **同一个底层假设下连续两个补丁都挂在同一道门前，你正准备写第 3 个微调补丁** → 地基错了还在糊泥巴，立刻停手打前提。
4. **在报错下游加 `if (!x) return` 或 `try/catch` 吞掉本不该出现的非法状态，同时仓库里还留着旧版辅助函数没删** → 一边藏 Bug，一边留旧例子教下个失忆 Agent 继续写错。
5. **改完 LLM 行为跑通 1 次就上线，从没看多轮 `pass^k` 和无关任务的负向回归** → 把单次抽中好签当成了稳定修复。

---

## 二、高杠杆根治打法（双轨切开 × 强制自证降级）

先扫近期 commit、revert、review 评论与替绕路辩解的注释，按**共同根因**归并（同类错满 **2 次**即成错类），追到系统**第一次走歪**处，再按一刀双轨切开：

### 轨道 A｜确定性周边（状态 / Tool 契约 / 并发 / 传统业务代码）→ 物理封死，禁改 Prompt 敷衍
想往下一阶降级，**必须先书面说明更高一阶为何确实拦不住**：
- **架构重切**：互斥联合类型/状态机消灭多布尔散落组合；外部输入（LLM JSON、Tool 返回、webhook）只在最外层边界解析校验一次，内部全信强类型；引入新内部 API 后**一波迁清全部调用方并立即删旧入口与死代码**。同前提连败 2 次，写出一句白话前提，实跑“前提为假时观测截然不同”的证伪实验并看**失败分布**，证伪即按第一天重切边界。
- **类型与 AI 友好 Lint / CI**：坏代码编不过；编得过的坏写法加自定义检查，**报错信息直接点名应改用的文件、类型或函数**。存量违规多时先只对 `git diff` 新增行报红（只降不升）当天落地；豁免只准写在违规行并带齐**原因 + 到期日 + 人类审批人**。
- **行为测试与真红→真绿硬证**：每条新门禁必须先在真实历史故障或最小破坏改动上跑出预期红灯，再修复跑绿；涉及端到端链路驱动真实 CLI/API/UI 核验落盘或 DB 副作用。检查一落地立刻删光文档里重复提醒同一件事的文字。

### 轨道 B｜纯 LLM 概率问题（规划、工具选择、长程遗忘）→ 防作弊盲测 Eval
- **零考场泄题**：候选可见目录、文件名与 prompt 严禁出现 `eval` / `test` / `judge` / `rubric` / `score` / `benchmark` / `candidate` / `arena`，严禁追问“你用了哪些规则”。
- **稳定性与防改坏旧场**：自动化探针优先判硬指标；主观维度交**异厂商模型**双序盲评（互换 A/B 顺序消位置偏置）；多轮独立重复报 `pass^k` 与波动区间，并配**负向控制任务**防把无关场景改坏。只审本工作区原始记录，先报全量结果（intention-to-treat），再报按协议切片。

### 收口：唯一规则对照表
在仓库指令文件维护《规则 ↔ 强制手段》表：无强制手段的规则再复发，同一改动内直接升维；错误已物理不可能发生，立刻删掉原文字规则。

---

## 三、真实失灵边界

- **高误报 Lint 诱发集体豁免**：写得过宽的静态检查会逼出满仓 `eslint-disable` / `# noqa` 习惯性绕过——宁可先用精准低噪规则锁死高危模式，也不上天天误报的假严门禁。
- **拿波动的概率 Eval 掩盖底层确定性裂缝**：如果一条 Eval 反复在 60%–80% 间抖动，先拆查是不是底层 Tool 返回格式、超时重试或状态清理本身存在确定性 Bug，别一味归咎于模型随机性。

---

## 四、动刀前反问自己的 3 把刀

1. **我准备写进文档或 Prompt 的这条复盘结论，为什么不能变成编译报错或一条报错直指正确 API 的 Lint？** 更高一阶真的行不通，还是我怕改动大在偷懒？
2. **如果明天进来一个只打开了当前 2 个文件的失忆 Agent，仓库里哪段旧代码或旧 helper 最可能误导它再犯一次同样的错？**
3. **我新加的这条防复发检查，有没有拿真实历史故障 commit 亲眼跑出过红灯？**

---

## 五、渐进深挖指针（撞到具体分支时再读上游源码）

- **要看短视 Agent 仓库公理、四阶升维原话与《规则↔强制手段》表完整约定** → [`skills/correct/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`skills/principle-encode-lessons-in-structure/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md)
- **要执行“同前提二连败强制停手打前提”与“一波迁清删旧 API”的完整边界** → [`skills/principle-attack-the-premise/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-attack-the-premise/SKILL.md) · [`skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)
- **要搭轨道 B 的防泄题盲测 Eval（10 个禁词、pilot baseline、transcript 污染排查与 intention-to-treat 统计）** → [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md)
