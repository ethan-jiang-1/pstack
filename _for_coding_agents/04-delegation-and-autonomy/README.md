# 04-delegation-and-autonomy/ — 子代理委派、并发拓扑与长程容错

> **可拷贝性**：本目录可直接整体拷入任意外部业务仓使用，零外部本地路径依赖，不依赖 Cursor 或安装 pstack。
> **状态**：`live-with-pending`（待至少 1 次外部业务仓实战走查后转 `live`）。
> **适用边界**：多子代理协作、并行分片/竞优/证伪三拓扑、长程指标冲刺与过夜容错、双记录上下文召回、安全暂停与跨会话接手，以及只追加 `decisions.tsv` 审计轨。不覆盖单线程设计排障（见 `01-design-and-execution`）、单 PR 真表面验证与栈合入（见 `02-verification-and-trust`）、仓库规则升维与消融（见 `03-anti-entropy-and-harness`）。

## 包内读物

| 文件 | 角色 |
|---|---|
| **[`BRIEF.md`](BRIEF.md)** | **主宪章简报（可单贴）**：分布式节点立场 + 委派/三拓扑/过夜容错硬动作 + 红灯诊断镜 + 真实失灵边界 + 渐进深挖指针 |
| **[`ideas-and-source-map.md`](ideas-and-source-map.md)** | **无重叠深挖 companion**：边角细则与触发深挖链 · 跨 Harness 降级损失 · 刺痛盲区的反问刀 |

## 按情境深挖上游源码（GitHub）

> 不点外链本包已 100% 自包含；仅在撞到以下具体分支时按需深挖原始英文条款：

- **要看 `worker.md` 反官僚全部 9 条硬纪律（效忠操作者、零私加 bar、PR 40 行格式与 ready-for-review）** → [`skills/poteto-mode/worker.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/worker.md) · [`skills/poteto-mode/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md)
- **要跑 `swarm` / `arena` / `interrogate` 三种不同并发拓扑，核对裁决与手工嫁接规则** → [`swarm`](https://github.com/cursor/plugins/blob/main/pstack/skills/swarm/SKILL.md) · [`arena`](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md) · [`interrogate`](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) · [`separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md)
- **要跑过夜并发 PR 自动/半自动落地，核对副作用探活、等待态豁免、lockfile 判定与 3 次 rebase 活锁熔断** → [`autopilot-full.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-full.md) · [`autopilot-stack.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) · [`autonomous-run.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/autonomous-run.md) · [`hillclimb.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/hillclimb.md)
- **要建只追加 `decisions.tsv` 审计轨、做双记录 `recall`，或规范暂停与冷启动接手** → [`show-me-your-work`](https://github.com/cursor/plugins/blob/main/pstack/skills/show-me-your-work/SKILL.md) · [`recall`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md) · [`pause-safely.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/pause-safely.md) · [`session-pickup.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/session-pickup.md)
