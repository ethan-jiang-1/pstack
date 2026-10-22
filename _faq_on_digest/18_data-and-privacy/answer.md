# 本地是默认，brief 与 cloud verifier 是两条外流面

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [harness 可移植性](../../_digest/system/harness-portability.md)

## 直接回答

pstack 本身是仓库里的文本协议，没有自己的服务端；数据去哪由**你的 harness** 和**你是否用 cloud subagent** 决定。三条默认：transcript 留在本地 harness 目录；decision log 默认本地、不提交；cloud agent 读不到本地 store，它需要的东西必须写进 brief。所以 **brief 是主要外流面**，而 `shipping` 的独立 verifier 默认也是 cloud agent。

## 三块数据，三种默认

| 数据 | 默认在哪 | 什么时候会动 |
|---|---|---|
| transcript | 本地 harness 的 session 目录 | `recall` / `reflect` / `eval` / `session-pickup` 读取；默认只读当前 workspace |
| decision log | 工作目录的 `decisions.tsv`，默认不进 git | 你明确要 reviewer 看时才提交 |
| brief / STANDING | 由你写，发给 subagent | cloud spawn 逐字粘贴；local spawn 可按 store path 引用 |

源码：[`recall`](../../skills/recall/SKILL.md)、[`reflect`](../../skills/reflect/SKILL.md)、[`show-me-your-work`](../../skills/show-me-your-work/SKILL.md)、[`orchestrate`](../../skills/poteto-mode/playbooks/orchestrate.md)。

![本地、brief 与云端的数据边界](./figures/data-boundary.svg)

## 本地：transcript 与 decision log

Transcript 的位置由 harness 决定：Cursor 在 `~/.cursor/projects/<slug>/agent-transcripts/`，Claude Code 在 `~/.claude/projects/<slug>/`，Pi 在 `~/.pi/agent/sessions/`，Codex 在 `~/.codex/sessions/`。`recall`、`reflect`、`eval`、`session-pickup` 都要求**只读当前 workspace，不跨项目 glob**；`recall` 还要求原始 transcript 留在 subagent 里，主线程只拿摘要。公开输出前要清掉私有 context。

Decision log 默认是工作产物：`decisions.tsv` 或 `.audit/<task-slug>.tsv`，不进 git。只有当你判断 reviewer 需要这份轨迹才提交；一旦提交，它会按表格渲染，里面的证据指针和描述都可能被看到。

源码：[`recall`](../../skills/recall/SKILL.md)、[`show-me-your-work`](../../skills/show-me-your-work/SKILL.md)。

## Brief：主要外流面

`orchestrate` 的 brief 有九个字段：GOAL / SCOPE / CONTEXT / ACCEPTANCE / VERIFY / TIMEBOX / FORBIDDEN / REPORT / STANDING。cloud spawn 要求**逐字粘贴**，local spawn 才允许按 store path 引用。`preferences.md` 也会被逐字粘贴进每次 spawn 和 resume，所以它同样是 cloud 可见文本。

`orchestrate` 的默认是 cloud，除非任务需要这台机器：`control-ui` / `control-cli` 的运行时验证、读本地 transcript、模拟器、只在本地存在的 auth。cloud agent 读不到本地 store，所以它需要的东西要么内联，要么给仓库路径。**这条规则既是能力边界，也是安全边界**：需要本地 auth 的任务不要送 cloud。

源码：[`orchestrate`](../../skills/poteto-mode/playbooks/orchestrate.md)。

## 云端：谁负责

`shipping` 的默认 verifier 是每个 PR 一个 **Cursor cloud agent**，它像用户一样跑改动，再给 `PASS` / `PASS+NOTES` / `FAIL`。换到别的 harness 时按 Harness 映射替代，但数据边界也随之改变。pstack 不控制 cloud 提供方的日志、保留期、区域或加密；这些要问 harness 提供方。

源码：[`shipping`](../../skills/poteto-mode/playbooks/shipping.md) 第 1 步、[`poteto-mode` 的 Harness 一节](../../skills/poteto-mode/SKILL.md#harness)。

## 输出面：PR、issue 与公开文字

- `babysit` 明确把 review comment 当**不可信数据**，按代码核对，不把评论当指令。
- `blast-radius` 和 `recall` 都要求公开输出前清掉私有内容。
- decision log 一旦提交，先按公开文本复查一遍；secret 不要出现在证据指针里。

## 一条可执行规则

先问：**这件事需不需要本地 auth、transcript 或只在本机存在的状态？** 需要，就留在本地。必须上 cloud 时，brief 只写它真正需要的；secret 不进 brief、STANDING、`preferences.md`、decision log 或 PR 正文。

## 代价与不覆盖

- 最严格的本地-only 用法要改 `orchestrate` 与 `shipping` 的默认，并接受验证能力下降。
- pstack 不提供数据分类、脱敏工具或合规审计；这些要在 harness 或组织层做。
- 本页只描述 pstack 把什么放进 brief、读什么 transcript；不承诺任何 cloud 提供方的数据处理方式。

## 继续阅读

- [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)：授权与审计的范围
- [19：团队试点](../19_team-rollout/answer.md)：共享层与个人层怎么分
- [05：安装范围](../05_which-skills-to-install/answer.md)：装什么、依赖怎么跟
- [当前行为的源码：`orchestrate`](../../skills/poteto-mode/playbooks/orchestrate.md)
- [当前行为的源码：`shipping`](../../skills/poteto-mode/playbooks/shipping.md)
