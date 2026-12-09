# 质量：完成是一条证据链，不是一个时刻

> [FAQ 首页](../README.md) · [问题原文](./question.md) · 维度：质量

## 直接回答

完成的标志不是 agent 说完成了，是一个没写这份代码的人，在真实产物上，跑出了你要求的那条证据。测试绿只证明既有断言仍成立。

## 为什么"绿"不够

这一问讲 pstack 最硬的部分：凭什么说"做完了"。

## 绿不等于完成

测试和 CI 证明的是**既有断言仍然成立**，不是**这件事在真实使用里成立**。

两者之间有真实的距离：

- 没人写过的路径，测试不会覆盖。
- 被 mock 掉的外部调用，测试里永远成功。
- 只在测试环境成立的时序，生产里不成立。
- 测试断言的是内部实现，行为坏了它还是绿。

所以 pstack 把"完成"拆成几层证据。每层证明不同的事，不能互相替代。

## 几层证据

| 层 | 证明什么 | 不证明什么 |
|---|---|---|
| 编译 / 类型检查 | 语法与类型成立 | 行为 |
| 测试绿 | 已有断言仍成立 | 断言写的是用户行为 |
| 真实产物跑通 | 这条路径能用 | 相邻路径没坏 |
| 独立 verdict | 没写代码的人跑过 | 部署后不出问题 |
| 上线后观察 | 真实用户与指标 | 不在 pstack 范围内 |

越往下越贵。按风险选层，不是一律拉满。

四种常见证据各堵一个洞：

- `tdd` 的红绿证明"这条行为有检查，且检查真的会失败"。
- `prove-it-works` 要求"在真实产物上跑通"。
- 独立 verdict 证明"一个没写这份代码的人跑过"。
- `benchmark-checklist` 证明"这个数字可信，且说明它测的是什么"。

只有红绿，会写出测内部实现的假测试。只有真实产物，会漏掉相邻路径。只有性能数字，会优化一个根本不重要的指标。

## 真实产物

"真实产物"是你自己能打开看的东西：

- CLI：真实命令在样例项目上的输出。
- UI：改动过的流程在运行的应用里的录屏或截图。
- 解析器 / 迁移：回放保存的输入，前后对比。
- 性能：同一 fixture 的 before/after profile。
- 存储：写进去再读回来的值。

如果项目没有能驱动应用的脚本，先建一个。`create-verification-skill` 访谈的是仓库，不是你。它找出用户会碰什么、应用怎么起、用什么驱动、什么证据算数，然后写一个项目内的 `verify-<app>` skill，包含 Launch、Doctor、Drive、Evidence、Cleanup 和 feature map。

交付前它自己跑一遍：启动、检查、驱动一个功能、留下证据、清理，再确认证据在清理后还在。这一步失败，就不要用它的输出。

这份 skill 是基础设施，不是一次性脚本。提交它，团队里每个人和每个 agent 都用同一种方式驱动应用。应用变了，用 `maintain-verification-skill` 至少每天对一遍 feature map，产出 `clean`、`changed` 或 `blocked`。它只改验证 skill，不改产品代码；如果真实运行抓到了产品回归，它报告回归，不用改文档盖过去。

形式验证和 `statechart` 处理测试到不了的路径，细节在[方法与执行](../03_how-should-i-run-it/answer.md)那一问。这里只记一句：一个你从没见过失败的检查，证明不了什么。

## 独立性

作者检查的是"我想建的东西"，不是"实际建出来的东西"。

这不是道德问题，是结构问题。作者知道自己的意图，看代码时会自动补全。他看到的是"我打算让它这样"，不是"它实际这样"。

所以：

- `shipping` 要求每个 PR 一个没写这份代码的 verifier，给出 `PASS`、`PASS+NOTES` 或 `FAIL`。
- 作者自证、绿 CI、bot approval 都不算 verdict，因为它们没有像用户那样把功能跑一遍。
- 对抗评审用不同厂商的模型。同一家族的模型会犯相似的错。
- 长任务的 decision trail 由另一个模型家族的 subagent 读一遍，输出 Attention 段。

![作者自证与非作者 verdict 的区别](./figures/non-author-verdict.svg)

独立性不是不信任人，是换一双没有同样盲点的眼睛。

## 落地：连续段与 patch-id

每个 PR 都有 verdict，还不够。落地还有两条规则。

**连续段。** 从最低未合并的 PR 往上走，遇到第一个没有 `PASS` 或 `PASS+NOTES` 的就停。它下面的 PR 是这一段，上面的是天花板。一个没验证的 PR 上面的 PR 再绿也要等，因为它不能绕过下面那段代码单独落地。

一个例外：如果上面的 PR 既不依赖也不包含下面那段代码，它可以单独落到 trunk。但它需要一个新 verdict，因为旧的 verdict 是在那段代码还在下面时跑的，trunk 上没有那段代码。

**patch-id。** verdict 记的是 patch，不是 commit。rebase 之后 SHA 变了，但 patch-id 可能不变。用 `git patch-id` 对比 verdict 时的 patch 和当前 head；补丁变了才重新验证，补丁没变则旧 verdict 仍然覆盖。

有一个窄例外：差异只在测试、文档或 lint 配置，而且 lane 在两边构建等价。即便如此，改动本身仍要重新检查和评审，因为旧 verdict 没见过它。

这两条堵的是"栈中间有一个没验证"和"验证过的东西在验证之后又变了"。

![只落地从底部开始连续通过验证的那一段](./figures/contiguous-run.svg)

## 长任务的审计

`show-me-your-work` 要求一行一个决定：时间、阶段、决定、原因、证据指针、结果。只追加，错误用新行覆盖。

交付前做三件事：

1. 用原始 transcript 对一遍，确认每行对应真实的决定或动作，证据能解析。
2. 派一个不同模型家族的 subagent 读轨迹和 transcript，列出你该注意什么。
3. 回复末尾给 Attention 段，指出具体行和风险。"No flags" 是合法值，但必须给出模型名。

你早上回来读的是"它跳过了什么"，不是"它做了什么"。这就是 decision trail 的价值。它不是一份更长的报告，它是一份可以被抽查的账。

![一行一个决定，证据是指针](./figures/decision-trail.svg)

## 文字也是交付面

回复、PR 正文、decision log 都是下一个人行动的依据。它们和代码一样会被审计。

pstack 的写法很克制：短句、具体名词、每个断言给出证据或标成推断、不把 agent 该跑的检查交给人。`unslop` 去掉 AI 腔，`technical-writing` 管文档、PR 和 commit message 的分层。

这不是文风偏好。含混的回复会盖住跳过的步骤。一个说"已全面验证"但没有命令输出的报告，比一个说"UI 路径通过，CLI 路径未跑"的报告危险得多。

## 数字

一个 before/after 数字是最容易骗人的证据。

`benchmark-checklist` 问七个问题：

1. 什么限制了这个数字，为什么不是两倍？
2. 两边都按生产的方式调过吗？
3. 结果有没有突破物理限制？
4. 有没有报错或输出错误？
5. 交替重复跑了吗，中位数和区间是多少？
6. 端到端有意义吗？
7. 工作真的发生在计时区间里吗？

答不出限制因素，或者有一边没调好，结论就是 `inconclusive`。

这不是保守，是拒绝把噪声当成果。一个 warm cache、一个 debug build、一段在计时区间外的工作，都能造出一个看起来很漂亮的加速比。

## 按风险缩放

不用每件事都走完整条链。判断标准只有一条：**这次出错以后，你能不能自己发现、能不能撤回来。**

- **能发现、能撤回。** 单点验证，贴收据。不需要独立 verifier，但收据要能被你打开看。
- **不能发现，或不能撤回。** 完整证据链，独立 verdict。
- **数字要发给别人。** 先过 `benchmark-checklist`。
- **不可逆、跨用户路径。** 证据拉满。
- **纯文档。** 真实产物是渲染出来的页面，不需要 verifier 跑一遍产品。

`worker.md` 的默认规则是：没有额外 bar 时，改动不劣于基线并通过自己的测试。你不需要在每个 worker 上面再加一轮签收。

## 四个常见错误

**用 agent 的自述当证据。** "我测过了"不是证据。证据是你能打开看的东西。

**用绿 CI 当 verdict。** CI 没有像用户那样跑一遍功能。它证明构建和既有测试，没证明这次改动。

**rebase 之后不查 patch-id。** SHA 变了不等于 verdict 失效，也不等于仍然有效。用 `git patch-id` 对比：补丁变了才重新验证，没变就继续用旧 verdict。

**只看 PASS，不看 NOTES。** `PASS+NOTES` 里的注意事项，往往就是下一次事故的伏笔。

## 一句话

完成的标志不是 agent 说完成了，是一个没写这份代码的人，在真实产物上，跑出了你要求的那条证据。

## 继续阅读

- [怎么把模糊想法变成一句可检验的完成条件](../02_what-counts-as-done/answer.md)：证据从完成条件长出来
- [哪些事该交给 agent，哪些该我拍板](../03_how-should-i-run-it/answer.md)：谁跑验证、谁放行
- [这套东西怎么越用越省力，什么时候该停](../05_when-should-i-stop/answer.md)：验证的成本与边界
- 源码：[`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`skills/principle-prove-it-works/SKILL.md`](../../skills/principle-prove-it-works/SKILL.md)
- 源码：[`skills/show-me-your-work/SKILL.md`](../../skills/show-me-your-work/SKILL.md)、[`skills/benchmark-checklist/SKILL.md`](../../skills/benchmark-checklist/SKILL.md)
