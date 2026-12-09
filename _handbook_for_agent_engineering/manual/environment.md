# 6 环境与复利：correct、reflect、encode、团队

> **一句话：** 同一个纠正出现两次，就改环境，不要改记忆。让错误写不出来，比记住一条规则可靠。

![在能生效的最高层修](../../_faq_on_digest/05_when-should-i-stop/figures/correct-ladder.svg)

## 背后的判断

Agent 不会记住你上次说过什么。写在文档里的规则，它可能没打开；打开了的规则，它也可能跳过。只有让它跳不过去的东西，才会稳定生效。

所以环境改动优先于提醒：架构 > 类型 > lint / CI > 测试 > 文档。越靠前，越不依赖记忆。

这个选择买的是：重复错误不再重复；经验变成结构；下一次默认更好。它不买的是：一次性的判断、产品取舍、以及"所有错都能编码"。

## 6.1 correct：从高到低修

`correct` 找的是**重复的错误类**：同一个错出现两次，才算一类。它读最近的 commit、revert、review 评论、agent 指令文件，以及解释 workaround 的注释，把它们分组。

每一类按能生效的最高层修：

1. **架构。** 每份状态一个 owner，每件事一条受支持的路。隐藏内部实现，让错误的 import 失败。把手工同步的列表换成一个事实源。删掉旧路和 agent 会照抄的死代码。
2. **类型，再加 lint / CI。** 让坏状态写不出来。写不出来还不够，就加一条 lint 或 CI 检查，错误信息里直接说该用什么。模式已经很常见时，只在新增时失败。
3. **测试。** 行为坏了就红，内部改动不红。修掉或删掉那些行为坏了还绿、或者只改内部就红的测试。
4. **文档 / agent 规则。** 只写判断类的教训。跳过文档不会有东西失败，所以它排最后。

每条新检查都要在一个真实的历史错误上失败过。没失败过的检查，证明不了什么。

例外要写在出错的那一行上：原因、到期日、人的批准。最后留一张规则表，把每条规则和强制执行它的东西配对；错误不可能再发生时，删掉这条规则。

源码：[`skills/correct/SKILL.md`](../../skills/correct/SKILL.md)。

## 6.2 reflect：把会话变成 skill 的改动

`correct` 修的是这次；`reflect` 问的是这类错为什么反复出现。

它读整段 transcript，找五类东西：

1. 你给过的纠正。
2. agent 不得不自己发现的命令和怪癖。
3. 本可以自己取到的上下文。
4. 被跳过或没在真实产物上跑的检查。
5. 应该触发却没触发的 skill。

只有同时满足三个条件的才留下：六个月后仍然成立、会改变未来 agent 的行为、能落到这次用过的某个 skill 上。

产出分 `Accepted`、`Rejected`、`Backlog`，等你批准才改 skill。一次性的事、会漂移的细节（SHA、版本、计数）不进 skill。能被 lint 或脚本拦住的，进 backlog，不写成散文。

`reflect` 不替你开 PR，也不 push。它改的是本地 skill 副本；要不要合入，是你的决定。

源码：[`skills/reflect/SKILL.md`](../../skills/reflect/SKILL.md)。

## 6.3 automate-me 与 encode

**`automate-me` 把个人做法变成入口。** 它扫你最近的会话，找出反复出现的模式，问你几个问题，帮你写一个属于你的 `-mode` skill。它产出的是入口，不是流程；不复制 `poteto-mode` 的内容，只保留你真正不同于默认的地方。

一条规则只出现一次、又被另一次对话推翻，那是噪声，不该固化。

**`encode-lessons-in-structure` 管的是"第二次写同一条指令"这个信号。** 当你发现自己在写第二遍同样的提醒，把它变成 lint、metadata flag、runtime check 或 script。文本只能提醒；结构能让错误停下来。

一次性的工作用 `figure-it-out` 现场设计流程，用完就算。不要为一次性的工作建 skill，它会在某天误导一次。

源码：[`skills/automate-me/SKILL.md`](../../skills/automate-me/SKILL.md)；[`skills/principle-encode-lessons-in-structure/SKILL.md`](../../skills/principle-encode-lessons-in-structure/SKILL.md)；[`skills/figure-it-out/SKILL.md`](../../skills/figure-it-out/SKILL.md)。

## 6.4 验证 skill 与团队

`create-verification-skill` 和 `maintain-verification-skill` 是环境的一部分：它们让"在真实表面验证"变成一条任何 agent 都能执行的命令，而不是每次重新解释。

团队落地先统一三样：

| 层 | 放什么 | 谁维护 |
|---|---|---|
| skill 来源 | 同一份 plugin 或仓库快照 | 指定一个人 |
| 团队约束 | `worker.md` 与共享 skill 的正文：模型策略、验证门槛、禁改路径 | 指定的人 + 评审 |
| 验收口径 | 什么算完成、要什么证据；非作者 verdict 由谁给 | 团队共同约定 |

模型配置留在每个人本地，不要提交。

试点建议只选前两级：只读 Investigation，然后单 bug fix。不要从多天 program 或多 PR 栈开始；那需要独立 verifier 和专门流程，成本远高于试点。

试点是否成功，看返工次数、review 轮次、非作者 verdict 的覆盖比例，不看用了多少 skill。

推广完成不看装了多少人。看四件事：新任务能自己路由到 playbook；review 时能指出 verdict 来自谁；有人能维护共享 skill 与 `verify-*` skill；出问题能回到源码，不靠口口相传。

源码：[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)；[`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)；[`skills/maintain-verification-skill/SKILL.md`](../../skills/maintain-verification-skill/SKILL.md)。

## 代价与边界

### 它不解决什么

- **不是每个错都值得编码。** 一次性的判断、会漂移的细节、产品取舍，不要写成规则。
- **`reflect` 有成本。** 它读整段 transcript，比一次修正贵；只在会话留下了可复用经验时才值得。
- **改 skill 不会自动生效。** 已经开始的任务仍按旧版本跑，skill 在触发时加载。
- **没有版本锁定。** 装多份来源时，无法声明"我要这个版本的 `how` 配那个版本的 `unslop`"。
- **团队试点会变成仪式。** 每个小改动都走完整 playbook，是过度使用；按风险缩放。
- **共享 skill 需要 owner。** 谁都能改，最后没人敢改；指定 owner，并用 `reflect` 的批准门。

## 源码

- [`skills/correct/SKILL.md`](../../skills/correct/SKILL.md)
- [`skills/reflect/SKILL.md`](../../skills/reflect/SKILL.md)
- [`skills/automate-me/SKILL.md`](../../skills/automate-me/SKILL.md)
- [`skills/principle-encode-lessons-in-structure/SKILL.md`](../../skills/principle-encode-lessons-in-structure/SKILL.md)
- [`skills/create-verification-skill/SKILL.md`](../../skills/create-verification-skill/SKILL.md)
- [`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)
