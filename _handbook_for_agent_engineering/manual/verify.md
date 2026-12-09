# 4 验证与落地：tdd、真实产物、verdict、patch-id

> **一句话：** 完成不是"绿"，是三层证据：红绿、真实产物、非作者 verdict。落地只走从底部开始、连续通过验证的那一段。

![三层证据：红绿、真实产物、非作者 verdict](../figures/07-evidence.svg)

## 背后的判断

测试和 CI 证明的是**既有断言仍然成立**，不是**这件事在真实使用里成立**。两者之间有真实的距离：没人写过的路径、被 mock 掉的外部调用、只在测试环境成立的时序，都不会因为绿而消失。

pstack 把"完成"拆成几层，每层堵一个不同的洞。越往下越贵，按风险选层，不是一律拉满。

## 4.1 tdd：先看见红

有一条便宜、清楚的测试路径时，先写最小的回归测试，在修复前跑一遍，确认它因为预期原因失败；再做最小的生产修复，重跑。

**什么时候跳过新测试：** harness 起不来、mock 太脆、E2E 太慢、状态只在生产有、复现太模糊、fixture 抖动。跳过新测试时，用最接近的可执行检查，不要用"我看过了"。

源码：[`skills/tdd/SKILL.md`](../../skills/tdd/SKILL.md)；[`skills/poteto-mode/playbooks/bug-fix.md`](../../skills/poteto-mode/playbooks/bug-fix.md)。

## 4.2 真实产物与验证 skill

"真实产物"是你自己能打开看的东西：

- CLI：真实命令在样例项目上的输出。
- UI：改动过的流程在运行的应用里的录屏或截图。
- 解析器 / 迁移：回放保存的输入，前后对比。
- 性能：同一 fixture 的 before/after profile。
- 存储：写进去再读回来的值。

如果项目没有能驱动应用的脚本，先建一个。`create-verification-skill` 访谈的是仓库，不是你：

- 它写出项目内的 `verify-<app>/SKILL.md`，含 `Launch`、`Doctor`、`Drive`、`Evidence`、`Cleanup`、`Helpers`。
- 它写 `features/README.md` 和每个 feature 一个文件，四个 H2 是 `Sub-features`、`How to get to it (user POV)`、`Driving it with <harness>`、`Gotchas`。
- 交付前它自己跑一遍：启动、检查、驱动一个功能、留下证据、清理，再确认证据在清理后还在。失败就不要用它的输出。

这份 skill 是基础设施。提交它，团队里每个人和每个 agent 都用同一种方式驱动应用。应用变了，用 `maintain-verification-skill` 对一遍 feature map，产出 `clean`、`changed` 或 `blocked`；它只改验证 skill，不改产品代码。

形式验证和 `statechart` 处理测试到不了的路径，见第 5 章。

源码：[`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)；[`skills/maintain-verification-skill/SKILL.md`](../../skills/maintain-verification-skill/SKILL.md)。

## 4.3 benchmark-checklist

一个 before/after 数字是最容易骗人的证据。`benchmark-checklist` 问七个问题：

1. 什么限制了这个数字，为什么不是两倍？
2. 两边都按生产的方式调过吗？
3. 结果有没有突破物理限制？
4. 有没有报错或输出错误？
5. 交替重复跑了吗？至少 5 次，中位数和区间是多少？
6. 端到端有意义吗，在用户等待的那条路径上吗？
7. 工作真的发生在计时区间里吗？

结论是四种之一：`faster`、`slower`、`no measurable difference`、`inconclusive`。

**必须 `inconclusive` 的情况：** 说不出限制因素；有一边没调好；第 4 或第 7 问没检查。这不是保守，是拒绝把噪声当成果。

源码：[`skills/benchmark-checklist/SKILL.md`](../../skills/benchmark-checklist/SKILL.md)；[`skills/principle-explain-the-number/SKILL.md`](../../skills/principle-explain-the-number/SKILL.md)。

## 4.4 verdict、patch-id 与连续段

### verdict

`shipping` 要求每个 PR 一个没写这份代码的 verifier。默认是一个 Cursor cloud agent，用匹配的 control skill 驱动真实表面，parent 对 head 跑，然后在这条 PR 上贴 `PASS`、`PASS+NOTES` 或 `FAIL`。

作者自证不是 verdict，因为作者检查的是"我想建的东西"。绿 CI 和 bot approval 也不是，因为它们没有像用户那样把功能跑一遍。

`PASS+NOTES` 是"通过，但有注意事项"。注意事项往往就是下一次事故的伏笔，要读。

### 连续段

从最低未合并的 PR 往上走，遇到第一个没有 `PASS` 或 `PASS+NOTES` 的就停。它下面的 PR 是这一段，上面的是天花板。

一个没验证的 PR 上面的 PR 再绿也要等，因为它不能绕过下面那段代码单独落地。

一个例外：如果上面的 PR 既不依赖也不包含下面那段代码，它可以单独落到 trunk。但它需要一个新 verdict，因为旧的 verdict 是在那段代码还在下面时跑的。

### patch-id

verdict 记的是 patch，不是 commit。rebase 之后 SHA 变了，但 patch-id 可能不变。

用 `git patch-id` 对比 verdict 时的 patch 和当前 head：补丁变了才重新验证，补丁没变则旧 verdict 仍然覆盖。

一个窄例外：差异只在测试、文档或 lint 配置，而且验证通道在两边构建等价。即便如此，改动本身仍要重新检查和评审，因为旧 verdict 没见过它。

验证通道没有构建输出时（例如 dev server），无法这样比较，直接重跑。

### 落地

落地默认用 `gh`；如果 `command -v origin` 成功且 Origin 能解析仓库，用 `origin pr`。不要要求 Graphite。

从最低未合并的 PR 开始，一次合一个。合完读回状态，因为命令可能只排队、没有真合。合完把下一个 PR 的 base 改到 trunk，把 patch 移到 merge 结果上，用 `--force-with-lease` 推；verdict 覆盖的是 patch，patch-id 决定它是否还成立。

延长这段 run 需要新 verdict，等于重新走一遍第 1 步。

源码：[`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)。

## 4.5 长任务的审计

`show-me-your-work` 要求一行一个决定，文件默认是 `decisions.tsv`；多个任务同时跑时用 `.audit/<task-slug>.tsv`。列是：

```text
ts  phase  decision  why  evidence  result
```

只追加，错误用新行覆盖，不编辑或删除历史。证据是指针，不是段落。

交付前三件事：

1. 用原始 transcript 对一遍：每行是否对应真实的决定或动作，证据是否能解析。
2. 派一个不同厂商的模型的 subagent 读轨迹和 transcript，列出你该注意什么。
3. 回复末尾给 `Attention` 段，第一行写 `reviewed by <model>`，再列具体行和风险。"No flags" 是合法值，模型名不是。

你早上回来读的是"它跳过了什么"，不是"它做了什么"。

源码：[`skills/show-me-your-work/SKILL.md`](../../skills/show-me-your-work/SKILL.md)。

## 代价与边界

### 它不解决什么

- **verdict 不证明部署后没问题。** 它证明这次 patch 在真实表面上跑过。
- **验证需要能跑起来的环境。** 环境起不来时，verifier 给不出 `PASS` 或 `PASS+NOTES`；那不叫通过。
- **独立 verifier 慢且贵。** 每个 PR 一个 verifier，栈越长成本越高。
- **`PASS+NOTES` 需要读。** 只看 `PASS` 会漏掉注意事项。
- **decision trail 是自述。** 所以还要 transcript 审计和跨模型复查。
- **pstack 停在 verified landing。** 部署、灰度、回滚、发布后监控不在范围内。

## 源码

- [`skills/tdd/SKILL.md`](../../skills/tdd/SKILL.md)
- [`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)、[`skills/maintain-verification-skill/SKILL.md`](../../skills/maintain-verification-skill/SKILL.md)
- [`skills/benchmark-checklist/SKILL.md`](../../skills/benchmark-checklist/SKILL.md)
- [`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)
- [`skills/show-me-your-work/SKILL.md`](../../skills/show-me-your-work/SKILL.md)
