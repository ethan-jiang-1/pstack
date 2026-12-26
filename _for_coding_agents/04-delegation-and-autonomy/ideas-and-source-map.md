# 04-delegation-and-autonomy 深挖细则、降级损失与启发式追问

> **本页定位**：[`BRIEF.md`](BRIEF.md) 的无重叠补充——只收录容易踩坑的源码级细则、脱离 Cursor 时的降级损失与面对多代理/长程编排难题时的推导追问。不点外链即可独立使用；表中链接指向公开上游 GitHub 源码供按需深挖。

---

## 1. 容易漏掉的源码级细则与边角速查

| 场景 / 容易做偏的地方 | 源码里的硬细节（为什么关键） | 可选深挖（上游 GitHub） |
|---|---|---|
| 多级委派时子代理擅自开 `draft PR` 或漏传纪律 | `worker.md` 规定：每个子代理若再派下级代理，必须延续同一纪律；PR 一律开为 ready for review（绝不开 draft）；无明示 bar 时默认门槛为“不比基线更差且过自身测试” | [`skills/poteto-mode/worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md) |
| `autopilot-full` vs `autopilot-stack` 容易混用 | `autopilot-full` 跑独立基于主干的 PR 并由 owner 在验证与双签后合入；`autopilot-stack` 只在 PR 真依赖前序 PR 时才堆叠，且**只推到已验证即止、绝不自动合入**（落地权归人类） | [`playbooks/autopilot-full.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-full.md) · [`playbooks/autopilot-stack.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) |
| `autopilot-full` 里 owner 强推自己分支的安全边界 | 仅允许强推自己的分支，且 `--force-with-lease` 必须钉死到**自己上次推送或接管时的 SHA**；发现任何不是自己推的新提交立刻停手上报 Root | [`playbooks/autopilot-full.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| `recall` 什么时候可以跳过“扫共享记录” | 只要主题点名了具体功能、文件、子系统或 Bug，扫共享记录就是默认必做项（即使人说“查我自己在 X 上的工作”也不能豁免）；仅当纯查无目标活动（“我这周干了啥”）才跳过；且“近期”必须锁定具体时间窗（默认 7 天），绝不悄悄把“全部”改成“最近 N 条” | [`skills/recall/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md) |
| `show-me-your-work` 轨迹里他人写的错行怎么处理 | 收尾审计只逐行核查本轮自己写出的区间；若本轮真实工作顺带暴露了前任区间的错误结论，依然**绝不篡改前任行**，而是追加新行覆盖更正 | [`skills/show-me-your-work/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) |
| `ketchup` 与 `worktree-cleanup` 的收尾职责 | 人类离开回来或心跳有实质变化时用 `ketchup` 简明同步变化与待办上下文（无变化则静默不打扰）；长程并发结束及时按 `worktree-cleanup` 清理孤立工作树与模拟器防占满磁盘 | [`skills/ketchup/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/ketchup/SKILL.md) · [`playbooks/worktree-cleanup.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) |
| 跨阶段/跨 PR 大任务规划 | 规划阶段先明确各阶段边界与验收检查，再分批委派；切忌一次性展开过细执行步骤导致中途需求变化全盘返工 | [`playbooks/multi-phase-plan.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) |

---

## 2. 跨 Harness 降级损失与补救（脱离 Cursor 时真正丢了什么）

| 缺失的原生条件 | 实际会丢掉什么保障（不只是“换个工具”） | 实战补救做法 |
|---|---|---|
| 无云端独立执行环境（仅本地多 worktree） | 所有并发子代理共享宿主机 CPU、内存、本地端口与全局包缓存，容易出现测试端口互撞或并发基准失真 | 并发写代码可行，但性能测量与真表面驱动必须串行化或显式隔离端口与临时数据目录 |
| 无原生 `/loop` 心跳唤醒 | 无人值守长任务容易在等待 CI 或外部事件时提前退出，或退化成消耗上下文的忙轮询 | 使用宿主定时调度能力或外置轻脚本做事件监听，只在状态真实变更时才唤醒主代理 |
| 缺少跨厂商模型自动切换 | `arena` 盲评与 `decisions.tsv` 终审退化为同家族模型，难以暴露系统性同源盲点 | 高风险长任务终审尽量显式调用另一家模型 CLI/API；若不可行，明文记录“同厂商复查”并由人类抽查关键 evidence 指针 |

---

## 3. 深度思考框架与启发式追问

### 3.1 四条权衡张力轴
1. **Fresh 干净上下文 × 保留热状态（Resume）**：默认 Fresh 能根治脏上下文积累与早期锚定偏置；但面对昂贵本地编译缓存、未提交大改动或运行中进程，强行重建成本过高，此时才值得 resume。
2. **并行吞吐 × 协调与合并税**：每多拆一个并行写手，就多一分边界对齐、冲突与汇聚成本；只有在写入目标物理隔离且工作量足够大时并行才净赚。
3. **长程自主推进 × 人类注意力保护**：把可逆问题自行消化（`never-block-on-the-human`）和无变化静默巡检能极大省人，但不可逆写、放宽门禁、托管平台审批与第 3 次被迫 rebase 必须立刻上浮。
4. **轨迹完备度 × 记录噪音**：只记决策点、验证结果、转向与回滚（`decisions.tsv`），不记每一步流水账——太碎没人看，太粗审不出偷步。

### 3.2 遇到多代理或长程编排难题时的 5 个启发式追问
1. **这两个准备并行的任务，有没有哪怕一个共同写入目标（同一文件、同一分支、同一配置表的不同字段）？** 能不能先拆成各自独立写入、读时再汇聚？
2. **我到底要的是覆盖/竞速（`swarm`）、择优手工嫁接（`arena`），还是保留全部实跑漏洞（`interrogate`）？** 如果只需要单线程把一件事做深，我是不是在制造多余的并行税？
3. **如果这个长任务半夜第 40 分钟突然进程崩溃，接手的冷启动 Agent 只看 git 分支和 `decisions.tsv`，能不能不重做已完成工作直接接着推进？**
4. **我判断某个子代理“卡死该换掉”，有没有先确认它是不是正等着 Root 副签或人类拍板？** 我用来判活的依据是外部副作用（新 push / 新轨迹行），还是它口头回的进度摘要？
5. **在多轮冲刺遇到平台期时，我是在悄悄放松退出谓词凑通过，还是在换思路攻击前提、或诚实上报一个真正的死胡同？**
