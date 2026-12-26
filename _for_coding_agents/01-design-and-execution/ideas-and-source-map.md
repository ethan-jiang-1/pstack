# 01-design-and-execution 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 的无重叠补充：只收正文未展开的源码级硬细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| 做 `feature` 切分，拿不准哪些步骤能标 `n/a` | 仅 `feature` 的吞吐四问（阻塞前置步 / 独立工作流 / 共享可变状态 / 最小安全拆法）允许写 `n/a: <reason>`，其余门禁无 `skip` 逃生口；且 `laziness-protocol` 不覆盖“实现与审查分离” | [`playbooks/feature.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md)（含完整 4 项检查点与强耦合单 owner 规则） |
| 修 Bug 时犹豫该不该写先红后绿单测 | 本地测试路径便宜且清晰才走 `tdd` 并让失败测试排在修复提交前；依赖重型集成环境或路径尚不明时直接跳到真表面复现，不硬写脆单测 | [`skills/tdd/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) · [`playbooks/bug-fix.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md) |
| 审核他人或子代理的 `no-comments` 删注释报告 | 驳回越界改业务码、误删合法外部例外与漏查安全型 `@ts-ignore` 抑制；二连驳回不再盲目重跑，直接判失败并公开遗留项 | [`skills/no-comments/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md) · [`agents/comment-sicko.md`](https://github.com/cursor/plugins/blob/main/pstack/agents/comment-sicko.md) |
| 重构提交如何排布才方便审阅与按步回滚 | 严格按三段保绿叠交：先纯减法提交（删死码/折平包装）→ 再结构重塑提交 → 最后清理提交，每步保持行为锚全绿 | [`playbooks/refactoring.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md) |
| 写 TypeScript 需核对强类型边界语法落点 | 品牌原始类型、可辨识联合穷尽检查与最外层解析的具体 TS 模式，拒绝内部到处可选链兜底 | [`skills/typescript-best-practices/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/SKILL.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 无独立 `comment-sicko` 注册子代理 | 同会话自审刚写的注释确认偏置极强，几乎总会放过“替绕路辩解的注释” | 另开**零实现历史**的干净子代理或新会话，只喂 `git diff` 审注释 |
| 无 `cursor-team-kit` 的 `/deslop` | 易漏掉顺手塞进来的防御性死分支与单调用转发封装 | 提交前逐 hunk 反向自问：“删掉这一行到底会坏什么？” |
| 无强制前门把多步清单外化进 todo | 长任务后半段极易把“行为锚 / 真表面复现 / 去噪”概括蒸发 | 跨文件改动前把核心验收项外化到任务清单或草稿文件，不适用显式写 `n/a: <reason>` |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **最小改动（`laziness-protocol`）× 根因重切（`redesign-from-first-principles`）**：第一次修 Bug 守最小改动；同一处连打两块绕路补丁后，最小改动就变成技术债放大器，必须切换为一次到位重切边界。
- **体验优先（`experience-first`）× 实现省事**：把复杂度藏在内部让调用方与用户爽，而不是把内部数据结构泄到界面或公开 API 省自己十行代码。

### 动刀前的 3 把反问刀
1. **如果逼我画出与第一反应完全正交的第二套数据形状，它长什么样？** 两套里哪一套能删掉更多 `if/else` 和同步状态？
2. **我正准备写的这行守卫、注释或兼容层，是在保护真实业务边界，还是在掩盖上游早就做错的那一行？**
3. **这次改动安全所依赖的那唯一一条承重事实是什么？** 写 15 行脚本直接 import 真实模块跑证，为什么现在不跑？
