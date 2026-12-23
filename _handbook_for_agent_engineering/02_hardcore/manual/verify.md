# 4 验证、证据与落地：瑞士奶酪防线、Patch-ID 状态机与数据纪律

> 硬核手册 · 第 4 章 ｜ 上一章：[第 3 章：委派与容错自主](./delegate.md) ｜ 下一章：[第 5 章：对抗与形式验证](./review.md) ｜ 入门对应：[教程 07–08（证据与落地）](../../01_getting_started/tutorial/07-evidence.md)

> **一句话：** 绿 CI 只证明既有断言没坏，绝不证明用户路径成立。pstack 把“完成”拆成四道不能互替的防线，用 `git patch-id` 与底部连续验证段锁死合并闸门，并用七问性能核查和 transcript 反向审计拦住一切假声明。

![四道证据防线瑞士奶酪模型](../../01_getting_started/tutorial/figures/07-evidence.svg)

> **读图判断：** 单独哪层都有孔，叠起来才拦死。注意第 4 层最容易被高估——`shipping` 不强制换厂商，单模型仍共享同族盲点。

## 背后的判断

软件工程里最昂贵的幻觉是“CI 绿了 = 可以放心合”。测试和 CI 只验证**曾经有人写下过的断言**，对三类高发故障天然存在空洞：

1. 断言写的是 mock 或内部实现，真实 UI / CLI / 存储路径早已断链；
2. 作者自己写测试、自己验收，测的永远是“我想建的东西”而非真实用户的坑；
3. Stacked PR 链里中间夹带了一个没经过独立验证的底座，或 rebase 后代码悄悄变了却沿用旧绿灯。

pstack 把验证视为软件开发的**限制步骤（limiting step）**——先补齐这四道防线的基础设施，吞吐才不是 slop。

## 4.1 第 1 层：TDD 先红后绿（先证明检查会失败）

只要存在便宜、清晰的本地测试路径，先写最小回归测试，**修复前先跑红并确认因预期原因失败**，再做最小生产修复并复跑变绿。

- **诚实的退出条件：** harness 起不来、mock 太脆、E2E 太慢、状态只在生产存在、复现模糊或 fixture 抖动时，明确跳过新测试并改用最接近的可执行检查——**绝不用“我看过代码了”冒充验证**。
- **配套原则 `principle-test-behavior-not-implementation`：** 断言用户可观察的行为，确保行为坏了必红、仅重构内部不红。

源码：[`skills/tdd/SKILL.md`](../../../skills/tdd/SKILL.md)；[`skills/principle-test-behavior-not-implementation/SKILL.md`](../../../skills/principle-test-behavior-not-implementation/SKILL.md)。

## 4.2 第 2 层：真实产物与验证 skill 基础设施

真实产物是你（甚至不懂代码的产品经理）能直接打开复查的东西：真实 CLI 样例输出、真实应用操作录屏与状态回读、回放输入前后对比、同一 fixture 的 before/after profile。

如果仓库还没有脚本化的真实表面驱动能力，用 [`create-verification-skill`](../../../skills/create-verification-skill/SKILL.md) 建一套项目本地基础设施：

- **访谈仓库，不访谈人：** 从代码库自主查清 Surface、Run、Drive、Observe、Isolate（能否双实例隔离，不能就直接拒双驱以防污染用户会话）。
- **六节固定结构：** `Launch`（从空数据目录完整迁移+seed 到真正可用，而非进程刚起就报绿）、`Doctor`（只读健康预检）、`Drive`（用 ARIA/data 属性等稳定句柄，不用坐标）、`Evidence`（驱动真实用户路径并检查副作用；哪怕 dry-run 也要实测它真没碰网络或文件）、`Cleanup`（只杀自己起的进程，**且清理绝不能吞掉证据产物**）、`Helpers`。
- **Feature Map（物化记忆）：** 生成 `features/README.md` + 每个核心用户功能一页（`Sub-features`、`How to get to it (user POV)`、`Driving it with <harness>`、`Gotchas`）。种子数据缺前置条件时报告失败并记入 `Gotchas`，**绝不削弱用户路径去凑绿灯**。
- **交付前自证：** 必须端到端真跑一遍（启→检→驱一个功能→留证→清→确认证据仍在），没跑过的生成 skill 只是草稿，不是交付物。应用演化后用 [`maintain-verification-skill`](../../../skills/maintain-verification-skill/SKILL.md) 维护（只改验证 skill，不改产品代码）。

源码：[`skills/create-verification-skill/SKILL.md`](../../../skills/create-verification-skill/SKILL.md)；[`skills/maintain-verification-skill/SKILL.md`](../../../skills/maintain-verification-skill/SKILL.md)。

## 4.3 `benchmark-checklist` 与 `explain-the-number`：拦截伪数据

性能 before/after 是最容易骗人的“证据”。[`benchmark-checklist`](../../../skills/benchmark-checklist/SKILL.md) 要求跑前先写下拟发布的精确宣称、读懂测速脚本、检查机器负载，然后用实跑回答七个问题：

1. **Why not double?（限制因素）：** 另开非报告轮做 profile（因为 profiler 本身拖慢执行），把热点落回源码；小心测到压测机自身饱和。
2. **Was it tuned?（生产级调优）：** 双方都用 release 构建、生产配置与一致冷热缓存；拿调优版打默认版只是在比配置。
3. **Did it break limits?（物理与 Amdahl 上限）：** 算清带宽与占比——去掉只占总耗时 10% 的模块，整体最多快约 11%；超过上限一定量到了缓存、空操作或 bug。
4. **Did it error?（错误计数）：** 报错拒绝往往极快，不计错误率会把失败当加速。
5. **Does it reproduce?（交替重复）：** 每边至少 5 次 A/B/A/B 交替跑，报中位数与区间；差异小于波动即 `no measurable difference`。
6. **Does it matter?（端到端占比）：** 微基准旁必须给出用户真实等待链路的占比。
7. **Did it even happen?（防死代码/未执行）：** 确认工作真的发生在计时区间内（提防没人遍历的生成器、没 await 的 promise、被 JIT 消掉的死结果）。

**必须判 `inconclusive` 的红线：** 宣称有差异却说不出限制因素、任一边未调优、或未核查第 4/7 问。值得一提的是，这套规则反过来审 pstack 自己广为流传的“月合 2,500 PR”叙事同样成立（见 [第 7 章](./positioning.md)）。

源码：[`skills/benchmark-checklist/SKILL.md`](../../../skills/benchmark-checklist/SKILL.md)；[`skills/principle-explain-the-number/SKILL.md`](../../../skills/principle-explain-the-number/SKILL.md)。

## 4.4 第 3 层与落地闸门：非作者 Verdict、连续段与 Patch-ID 状态机

![Shipping 落地状态机](./figures/shipping-state-machine.svg)

> **读图判断：** 左边红激光（`CEILING`）堵死“夹带未验底座”，右边 `git patch-id` 盯着补丁内容不盯 SHA——这两招能直接抄进任何 CI。

[`shipping.md`](../../../skills/poteto-mode/playbooks/shipping.md) 把 stacked PR 的安全落地做成了一个严密状态机：

1. **独立非作者 Verdict：** 每个 PR 派一个没写代码的 verifier（默认 Cursor cloud agent）驱动真实表面，parent 对 head 跑，贴 `PASS`、`PASS+NOTES` 或 `FAIL`。作者自证、绿 CI、bot approval 全部不算。**`PASS+NOTES` 里的 notes 必读**——往往藏着下一次事故的伏笔。
2. **底部连续验证段（Contiguous Verified Run）：** 从最低未合并 PR 往上扫，遇到第一个无 `PASS`/`PASS+NOTES` 的 PR 即硬截断为天花板（ceiling）。上方再绿也不能越级合并；唯一例外是上方 PR 既不包含也不依赖下方代码时，可独立改挂 trunk 落地，但**必须重跑新 verdict**（因为旧 verdict 是在下方代码存在时跑的）。
3. **Rebase 后的 `git patch-id` 存活判定：** verdict 绑定补丁内容而非 SHA。下方 PR 合并后，下一个 PR retarget 到 trunk、rebase 并 `--force-with-lease` 推送，对比 `git patch-id`：
   - **patch-id 一致：** 补丁语义未变，旧 verdict 存活，免去重复全量验证税；
   - **patch-id 变化但满足窄豁免：** 差异仅在 tests/docs/lint 配置 + 通道有构建输出 + 两端构建产物除可复现噪音（如内嵌 SHA）外完全等价 → 旧 lane 可留，但需报告噪音文件且新改动本身必重审；
   - **其他变化（含无构建输出的 dev server）：** 旧 verdict 立即作废，重新验证。
4. **自底向上逐个合 + Read-back 确认 + Hands off the stack：** 默认 `gh`（存在可用 `origin` 时切 `origin pr`，绝不强求 Graphite）。每次只合最低未合并 PR，合完必须 **read-back 读回 PR 状态**（防 merge queue 只入队未真合，或错误合进父分支而非 trunk）；`--auto` 只允许挂在 verdict 覆盖当前 head 的 PR 上；落地期间严禁乱动栈结构。

源码：[`skills/poteto-mode/playbooks/shipping.md`](../../../skills/poteto-mode/playbooks/shipping.md)。

## 4.5 长任务的反向审计：`show-me-your-work`

长跑任务不能只看最终总结，[`show-me-your-work`](../../../skills/show-me-your-work/SKILL.md) 规定了一套防篡改决策日志协议：

- **只追加 TSV：** 默认 `decisions.tsv`（多任务并发放 `.audit/<task-slug>.tsv`），六列 `ts / phase / decision / why / evidence / result`，证据必须是可解析指针（SHA、PR 号、`file:line`、产物路径），不写段落。
- **交接与纠错铁律：** 新会话或替换节点追加时首行必须写 `phase=start` 标明前序不属于本轮的时间区间；**发现错误或伪造行绝不删改历史，只追加新行覆盖**。
- **交付前双审计：** ① 对照本工作区原始 transcript 逐行核对决定是否真实发生、证据能否解析、有没有漏记关键转折；② 派**不同厂商模型**的 subagent 通读日志与 transcript，在回复末尾输出 `Attention` 段（首行必须是 `reviewed by <model>`，`"No flags"` 合法但仅写模型名不合法）。

源码：[`skills/show-me-your-work/SKILL.md`](../../../skills/show-me-your-work/SKILL.md)。

## 4.6 正面继承与反面躲避

- **正面继承 ✓：** 用瑞士奶酪防线按风险分级验证；把 `verify-<app>` 建成仓库共享基建；把“底部连续验证段 + `git patch-id` 存活校验”直接写成团队合并门禁；对性能数字强制七问；对长任务强制只追加 TSV + transcript 核查。
- **反面躲避 ⚠：**
  1. **Feature Map 腐化债（Matt Pocock 的警告）：** 验证 skill 和 feature map 一旦跟应用脱节，就会把后续 Agent 系统性带偏——建它之前先确认谁负责持续跑 `maintain-verification-skill`。
  2. **单模型伪独立性（Hashnode 的追问）：** `shipping` 只要求非作者，不强制异厂商；高危变更需叠加跨厂商 `interrogate` 或人工复核。
  3. **环境起不来的隐性前置成本：** 很多团队不是不认同这套验证哲学，而是本地/云端无法从空数据目录一键拉起真实应用——前期基建时间必须提前算账。

## 代价与边界

### 它不解决什么

- **穿透全部四层的两类故障：** 需求本身错了，以及只在生产流量/数据/灰度下暴露的线上漂移。
- **独立 verifier 的时间与金钱成本。** 每个 PR 一名 verifier，栈越长、环境越重，开销越高。
- **pstack 止步于 verified landing。** 发布、灰度、回滚和发布后监控均不在覆盖范围内。

## 源码

- [`skills/tdd/SKILL.md`](../../../skills/tdd/SKILL.md)、[`skills/principle-prove-it-works/SKILL.md`](../../../skills/principle-prove-it-works/SKILL.md)
- [`skills/create-verification-skill/SKILL.md`](../../../skills/create-verification-skill/SKILL.md)、[`skills/maintain-verification-skill/SKILL.md`](../../../skills/maintain-verification-skill/SKILL.md)
- [`skills/benchmark-checklist/SKILL.md`](../../../skills/benchmark-checklist/SKILL.md)、[`skills/principle-explain-the-number/SKILL.md`](../../../skills/principle-explain-the-number/SKILL.md)
- [`skills/poteto-mode/playbooks/shipping.md`](../../../skills/poteto-mode/playbooks/shipping.md)
- [`skills/show-me-your-work/SKILL.md`](../../../skills/show-me-your-work/SKILL.md)
- 延伸对照：[反面的声音](../../../_digested/06_comparisons-and-critiques/critiques.md)、[共鸣与分歧](../../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-4作者不能给自己发通行证)
