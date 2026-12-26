# 02-verification-and-trust 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 的无重叠补充：只收正文未展开的源码级硬细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| 用容器或本地栈当替身验证新写的 `verify-<app>` | 可以先在替身跑通，但**必须逐条列出替身多做了哪些真实目标环境不会做的准备步骤**，这些步骤在真目标跑通前一律标为未验证 | [`skills/create-verification-skill/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) |
| 栈上某个已验 PR 根本不依赖下方未验 PR | 可直接挪到主干单独合入，但**必须重拿新鲜 verdict**（旧 verdict 跑在带下方代码的底座上） | [`playbooks/shipping.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md) |
| 给 PR 开启 `--auto` 自动合并 | 只允许对**当前 head 已被有效 verdict 覆盖**的 PR 开 `--auto`，否则自动合并会放行后来推上去的未验 head | [`playbooks/shipping.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md) |
| `babysit` 模式选择与 CI 抖动上限 | 开场第一行先声明模式（`drive` / `threads-only` / `check`）；疑似 CI 抖动最多给 1 次新鲜重跑，只为本 diff 自身导致的失败提交改动 | [`playbooks/babysit.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/babysit.md) |
| 维护既有形式验证时发现属性报错 | 逐项给 `in sync / updated / bug / blocked`（可同时 `updated` 且 `bug`）；维护运行期间**严禁编辑业务产品代码**，验证更新与产品修复拆成独立改动，先按代码改模型再重跑、绝不按“怎样能绿”凑模型 | [`skills/maintain-formal-verification-skill/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-formal-verification-skill/SKILL.md) |
| 做像素级 UI 对齐（`visual-parity`） | 先固定视口、字体、测试数据等确定性条件，再做真实截图像素差分循环迭代直至零差异，不凭读样式代码或肉眼大概看像就结案 | [`playbooks/visual-parity.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/visual-parity.md) |
| 排查线上卡顿/内存泄漏（活体 vs 已有 trace） | 活体可插桩走 `runtime-forensics`（先注入可控探针捕获真实触发态）；手里只有 `cpuprofile / spindump / heap snapshot` 走 `trace-forensics`（从归档证据反推热点，不臆测活体状态） | [`playbooks/runtime-forensics.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) · [`playbooks/trace-forensics.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/trace-forensics.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 无隔离云端验证容器 | 本地 `git worktree` 共享宿主机端口、DB、浏览器 profile 与环境变量，并发驱动易串态或误杀宿主机进程 | 强制独立临时数据目录、随机端口与独立浏览器 profile，Cleanup 仅按保存的 PID 回收 |
| 无现成 `control-ui` / `control-cli` | 极易退回只跑单测或只查 HTTP 状态码，漏掉真实渲染与交互链 | 首次触达核心表面即建仓内最小可重跑驱动脚本（Playwright/CDP 或 tmux/PTY） |
| 只能调用单一厂商模型 | 独立上下文隔断了作者记忆，但挡不住同家族模型的共享盲点 | 高危变更叠加故障注入/增量变异或人类关键路径抽检，并明标“单模型验证” |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **去噪构建等价复用 × 重跑真表面**：rebase 后靠双基线 `git patch-id` 与去噪构建比对能省大量验证时间，但一旦落到无构建产物的运行态 lane（如 dev server），偷懒复用就是盲信。
- **证伪过滤严度 × 早期风险召回**：只收实跑失败彻底清掉嘴炮噪音，却可能把一时难构造复现的并发/架构隐患拦在门外——公开 `Dropped` 清单是把推翻权交回给人。

### 验证前的 3 把反问刀
1. **如果把写代码那段上下文全清掉，单看我留下的运行产物，哪个外部观察者会因此信服？** 还是说我递出去的其实只是编译日志和自述？
2. **假如一个偷懒的对手想让这套测试/Eval 报绿但线上功能其实是坏的，最便宜的作弊路径是什么？**
3. **我刚准备删掉或合并的这一条“优化”或“绿灯”，如果我故意破坏被测逻辑的一处关键分支，它能立刻红在预期位置吗？**
