# 02-verification-and-trust 深挖细则、降级损失与启发式追问

> **本页定位**：[`BRIEF.md`](BRIEF.md) 的无重叠补充——只收录容易漏掉的源码级细则、脱离 Cursor 时的降级损失与面对未知验证难题时的推导追问。不点外链即可独立使用；表中链接指向公开上游 GitHub 源码供按需深挖。

---

## 1. 容易漏掉的源码级细则与边角速查

| 场景 / 容易做偏的地方 | 源码里的硬细节（为什么关键） | 可选深挖（上游 GitHub） |
|---|---|---|
| 用替身环境（容器/本地栈）验证生成好的 `verify-<app>` | 可以先在替身跑通，但**必须逐项列出替身多做了哪些真实目标环境不会做的准备步骤**，这些步骤在真实目标跑过前一律标为未验证 | [`skills/create-verification-skill/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) |
| 生产活体故障 vs 已有 profile/trace 文件 | 按“能否在活体上注入 instrumentation”区分 `runtime-forensics` 与 `trace-forensics`，不把离线分析套路和活体插桩混为一谈 | [`playbooks/runtime-forensics.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) · [`playbooks/trace-forensics.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/trace-forensics.md) |
| `shipping` 中某个栈上 PR 不依赖下方未验 PR | 该分支如果既不包含也不需要下方未验代码，可独立挪到主干上单独合入，但**必须先拿新鲜 verdict**（因为旧 verdict 跑在带下方代码的底座上） | [`playbooks/shipping.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md) |
| `shipping` 启用 `--auto` 自动合并的唯一条件 | 只允许给**当前 head 已被有效 verdict 覆盖**的 PR 开 `--auto`，因为自动合并会无条件合入当时分支上碰巧就绪的任意 head | [`playbooks/shipping.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md) |
| `babysit` 三种模式边界 | 开场第一行先声明模式：`drive` 循环推到可合并、`threads-only` 只处理评审线程、`check` 只做单次状态巡检；CI 偶发抖动最多给一次新鲜重跑，只为本 diff 自身导致的失败提交改动 | [`playbooks/babysit.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/babysit.md) |
| 形式验证维护时的四态判定与编辑隔离 | 逐项给出 `in sync` / `updated` / `bug` / `blocked`（可同时 `updated` 且 `bug`）；维护运行期间**严禁顺手修改业务产品代码**，验证更新与产品修复拆成独立改动，先按代码改模型再重跑、绝不按“怎样能绿”凑模型 | [`skills/maintain-formal-verification-skill/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-formal-verification-skill/SKILL.md) |
| 两套 UI 实现需要像素一致 | 对比真实渲染截图与像素差分，不凭读样式代码拍脑袋断言一致 | [`playbooks/visual-parity.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/visual-parity.md) |

---

## 2. 跨 Harness 降级损失与补救（脱离 Cursor 时真正丢了什么）

| 缺失的原生条件 | 实际会丢掉什么保障（不只是“换个工具”） | 实战补救做法 |
|---|---|---|
| 无隔离云端验证容器 | 本地 `git worktree` 共享宿主机端口、数据库、浏览器配置与环境变量，并发驱动极易串态或误杀宿主机进程 | 为每次验证强制分配临时数据目录、随机端口与独立浏览器 profile，Cleanup 仅按显式保存的 PID 回收 |
| 无现成 `control-ui` / `control-cli` 插件 | Agent 容易退回只跑单测或只查 HTTP 状态码，跳过真实用户渲染与交互链路 | 首次触达核心表面时顺手建好项目内最小可重跑驱动脚本并写进 `verify-<app>` |
| 只能调用单一厂商模型 | 独立上下文仍可隔断“作者记忆偏置”，但挡不住同家族模型的共享盲点 | 高风险 PR 至少叠加自动化故障注入 / 增量变异或人类关键路径抽检，并在报告里明写“单模型验证” |

---

## 3. 深度思考框架与启发式追问

### 3.1 四条权衡张力轴
1. **验证独立性 × 交付耗时**：隔离上下文、真实表面驱动与跨厂商对抗评审会显著拉长单次任务耗时，换来拦住作者自证的假绿与隐藏回归；高风险改动值得买单，低风险小改果断跳过。
2. **构建等价复用 × 重跑真表面**：rebase 后靠 `git patch-id` 与去噪构建比对能避免无意义重跑，但无构建产物的运行态 lane（如 dev server）无法证明等价，偷懒复用会放行真实回归。
3. **证伪过滤严度 × 早期信号召回**：只收实跑失败彻底清掉了嘴炮噪音，但也可能把一时难复现的架构隐患挡在门外——公开 `Dropped` 清单正是把最终裁量权留给人。
4. **验证基建复利 × 地图腐化债**：3–5 条常维护的核心旅程远胜 30 条过期的假地图；形式验证模型一旦落后代码还报绿，比没有形式验证更危险。

### 3.2 面对陌生验证难题时的 5 个启发式追问
1. **把写代码那段记忆全删掉，单看当前真实运行产物，我凭什么相信它真的工作了？** 我拿的是用户可见结果与真实副作用，还是单测/编译/口头自述？
2. **我的清理脚本跑完后，留证文件还在不在？** 我的 `--dry-run` 有没有偷偷发网络请求、写盘或改 git 状态？
3. **这次性能优化有没有按“别做 → 别重复做 → 少做 → 晚做 → 后台做 → 并发 → 更便宜”先试最便宜的层级？** 我汇报的数字有没有查明真实 limiter、两边同口径生产调优并跑满 5 轮交替？
4. **这次 rebase 或合并之后，旧基线→旧 verdict SHA 与新基线→新 head 的 `git patch-id` 一不一致？** 远端回读的 PR 状态是真合进了主干，还是只进了合并队列或合进了父分支？
5. **我刚更新过的检查或形式验证模型现在绿了——如果我故意把新代码改坏一处，它还能不能立刻报红？**
