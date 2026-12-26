# 04-delegation-and-autonomy 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 的无重叠补充：只收正文未展开的源码级硬细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| 多级委派时子代理自己又派下级代理，或 kickoff 没写验收 bar | 下级委派必须逐级延续同一 `worker.md` 纪律；PR 一律开为 ready for review（绝不开 draft）；无明示 bar 时默认门槛仅为“不比基线更差且过自身测试” | [`skills/poteto-mode/worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md) |
| `autopilot-full` 里 owner 强推自己分支的安全边界 | 仅允许强推自己的分支，且 `--force-with-lease` 必须钉死到**自己上次推送或接管时的 SHA**；发现任何非自己推的新提交立刻停手上报 Root | [`playbooks/autopilot-full.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| `recall` 什么时候才允许跳过“扫共享记录” | 只要主题点名了具体功能、文件、子系统或 Bug，扫共享记录就是默认必做（即便用户说“查我自己在 X 上的工作”也不豁免）；仅无目标纯活动回顾（“我这周干了啥”）才跳过；“近期”必须锁定真实时间窗（默认 7 天），绝不悄悄把“全部”改成“最近 N 条” | [`skills/recall/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md) |
| `show-me-your-work` 审计时发现前任会话写错一行 | 收尾审计只逐行核真本轮自己写出的区间；若本轮真实工作顺带揭穿了前任区间的错误结论，依然**绝不篡改前任行**，而是追加新行覆盖更正 | [`skills/show-me-your-work/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) |
| 长任务收尾回收磁盘与向人类汇报变化 | 心跳或长跑结束后，用 `ketchup` 百词内同步实质变更与所有等待人类拍板的事项（每项必须单靠回复本身就能做决定）；用 `worktree-cleanup` 按合并态与未提交改动分级清理工作树，有未提交改动必暂停问人 | [`skills/ketchup/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/ketchup/SKILL.md) · [`playbooks/worktree-cleanup.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 无云端独立 VM（仅本地多 worktree） | 并发子代理共享 CPU、内存、本地端口与全局包缓存，极易测试互撞或基准失真 | 写码并行，但真表面验证与性能基准必须串行或强制独立端口/临时数据目录 |
| 无原生 `/loop` 心跳唤醒 | 长任务易在等待 CI/外部事件时提前退出，或退化成烧上下文的忙轮询 | 用宿主定时调度器或外置轻量脚本监听事件，仅在状态真实变更时唤醒主代理 |
| 无法自动切异厂商模型 | `arena` 盲评与 `decisions.tsv` 终审退化为同家族自评 | 高风险终审显式调另一家模型 CLI/API；不可行时明标“同厂商复查”并由人类抽查 evidence 指针 |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **Fresh 反沉没锚定 × Resume 保留热状态**：Fresh 消除脏上下文与“替自己烂代码辩护”的偏置；只有本地编译缓存、未提交大改动或运行中进程重建代价极高时，才值得付 Resume 的认知税。
- **自主消化可逆杂活 × 不可逆上浮**：可逆排障自行消化并静默巡检能保护人类注意力，但放宽门禁、托管平台审批、第 3 次被迫 rebase 与不可逆写必须硬刹上浮。

### 委派前的 3 把反问刀
1. **如果半夜第 40 分钟进程被 `kill -9`，冷启动接盘的新 Agent 只看 git 分支和 `decisions.tsv`，会不会被迫把已完成的工作重做一遍，还是能无缝接着推？**
2. **我现在拆出的多个并行写手，有没有哪怕一个共同写入目标（哪怕只是同一个 JSON 里的不同键）？** 我是在为了真吞吐并行，还是在制造协调与合并税？
3. **面对这组并行产出，我到底需要“全覆盖（`swarm`）”“择一底座手工嫁接（`arena`）”还是“保留全部实跑漏洞（`interrogate`）”？** 选错汇聚规则会扔掉哪类最值钱的信号？
