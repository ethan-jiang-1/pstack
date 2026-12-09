# A 源码级机制：能核对的规则

> **一句话：** 这一页只放能核对的规则，不解释用法。用法在教程和手册，源码位置在每一节末尾。

![机制到源码的映射](../figures/source-map.svg)

## A.1 计数

当前仓库（pstack 0.15.51）的计数由 [`check_docs.py`](../../_digest/tools/check_docs.py) 现算：

| 项 | 数 | 怎么算 |
|---|---|---|
| skill 总数 | 60 | `skills/*` 下的目录 |
| `principle-*` | 24 | 目录名以 `principle-` 开头 |
| 非 principle | 36 | 60 − 24 |
| 用户触发 | 59 | frontmatter 有 `disable-model-invocation: true` |
| 模型可触发 | 1 | 没有这个 flag 的只有 `setup-pstack` |
| playbook | 22 | `skills/poteto-mode/playbooks/*.md` |

不要手写这些数字的"权威值"。脚本会现算；文档里的数字对不上就会被 `counts` 检查拦下。

源码：`_digest/tools/check_docs.py:176-185`。

## A.2 调用模型

- 60 个 skill 里，59 个设置了 `disable-model-invocation: true`。当前源码没有给这个 flag 下规范定义；唯一可操作的定义是检查器的反向判断：没有这个字符串就算"模型可触发"。
- 唯一没有这个 flag 的是 `setup-pstack`。`docs/guide/05-build-and-clean.md:55` 的说法是"It doesn't load on its own"。
- 其余 skill 要么由人输入命令触发，要么由 `poteto-mode` 在 playbook 步骤里点名。

这解释了为什么"忘了输入入口"是静默失败：没有报错，只是门、顺序、验证全都不生效。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)、[`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)、`docs/guide/05-build-and-clean.md:55`。

## A.3 playbook 的骨架

22 个 playbook 里：

| 形状 | 数量 |
|---|---|
| 有 `You own` | 19 |
| 有 `**Reply:**` | 20 |
| 两者都有 | 18 |
| 引用 `Opening a PR` | 8 |

典型骨架：

```text
### Title
**You own ...**
1. ...
2. ...
**Reply:** ...
```

步骤里用反引号点名 skill、脚本或命令。gate 不是统一 schema，而是按任务写：

- `feature` 第 3 步：四个 checkpoint；不适用的维度保留并写 `n/a: <reason>`。
- `hillclimb`：冻结 harness，回归门。
- `visual-parity`：zero image diff。
- `autopilot-full`：operator 点名的 gate。
- `worktree-cleanup`：安全门。

当前源码没有"不做的步骤写 `skip: <reason>`"这条规则。`feature` 第 4 步反而明确写 "no skip-with-reason escape"，说的是委派不能跳过。

源码：[`skills/poteto-mode/playbooks/`](../../skills/poteto-mode/playbooks/)；`_digest/tools/check_docs.py:443-461`。

## A.4 subagent 与 brief

- playbook 步骤里直接派的 subagent 默认 `poteto-agent`；它先完整读 `poteto-mode` 的 `SKILL.md`，并硬编码 `model: claude-opus-5-5-xhigh-fast`。
- 角色行是 `inherit-parent` 或 `auto` 时，用 `generalPurpose` 并省略 `model`；`interrogate` 也明确用 `generalPurpose`。
- 没有注册 `poteto-agent` 的 harness，派普通 subagent，prompt 第一行写：`Read <path> in full, including its Principles section, before any work.`
- kickoff 第一行：`Read <path>/worker.md before anything else.`
- bar 规则：kickoff 里的 bar 就是全部 bar；不要在它上面加 check、gate、sign-off 或 review round。
- fresh 是默认；只有 checkout、未提交改动、还在跑的进程值得 resume。
- PR 正文最多 40 行，`##` 顺序是 `Why`、`What changed`、`Scope`、`Tradeoffs`、`Blast Radius`、`Verification`，空的丢掉。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Subagents；[`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)；[`agents/poteto-agent.md`](../../agents/poteto-agent.md)。

## A.5 角色与模型

`setup-pstack` 写九行角色：

| 角色 | 默认 |
|---|---|
| `feature, refactoring` | `claude-opus-5-5-xhigh-fast` |
| `bug-fix` | `claude-opus-5-5-xhigh-fast` |
| `perf-issue` | `claude-opus-5-5-xhigh-fast` |
| `hillclimb` | `claude-opus-5-5-xhigh-fast` |
| `judgment and prose` | `claude-opus-5-5-xhigh-fast` |
| `arena runners` | `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh` |
| `arena cross-judge pool` | `claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh` |
| `interrogate reviewers` | `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh` |
| `swarm workers` | `claude-opus-5-5-high-fast` |

预算：`large` = xhigh，`medium` = high，`small` = medium。等级 low < medium < high < xhigh；没有角色能高于 xhigh。`-fast` 只用于 Opus 5.5；Fable 5.2 和 Gemini 没有 fast slug。

跨厂商：arena 的 judge 不能来自父模型厂商；Fable 算 Claude，取第一个其他厂商条目。验证固定在 `swarm workers` 模型上。

源码：[`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)；[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)。

## A.6 harness 映射

| | Cursor | Claude Code | Codex | Pi |
|---|---|---|---|---|
| subagent 工具 | `Task` | `Agent` | `spawn_agent` | 无扩展时串行 |
| 模型设置 | `~/.cursor/rules/pstack-models.mdc` | `~/.claude/rules/pstack-models.md` | `~/.agents/pstack-models.md` | `~/.agents/pstack-models.md` |
| transcript | `agent-transcripts/` | `~/.claude/projects/<slug>/` | `~/.codex/sessions/`（按 `payload.cwd` 过滤） | `~/.pi/agent/sessions/--<slug>--/` |
| 项目 skill | `.cursor/skills/` | `.claude/skills/` | `.agents/skills/` | `.pi/skills/` |

其他差异：`AskQuestion` 在 Claude Code 是 `AskUserQuestion`，OpenCode 是 `question`，没有结构化提问工具时在聊天里给编号选项；`create-skill`、`deslop`、`control-cli`、`control-ui` 不在 pstack 里，按 `poteto-mode` 的 Harness 一节替换。

源码：[`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md) 的 Harness；`docs/harness/claude-code.md`。

## A.7 常见失真

- **计数漂移。** 手写 54 / 23 这类旧数字。让脚本现算。
- **旧规则复活。** `skip: <reason>`、九字段 kickoff、`architect` 的 Phase B/C/D/E、`interrogate` 的"四桶"都不在当前源码里。
- **锚点腐烂。** 改了标题没改链接；`check_docs.py` 会拦。
- **源码内部歧义。** 例如 `show-me-your-work` 写 `decisions.tsv`，`hillclimb` 写 `decision.tsv`；遇到这种，按被引用页面的主说法写，并在硬核页标注歧义。
- **把判断写成规则。** 例如"done check 和 proof 必须填"：源码说最多五个位置，`do it` 也是完整 prompt。写成建议，不要写成硬规则。

## 源码

- [`_digest/tools/check_docs.py`](../../_digest/tools/check_docs.py)
- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)
- [`skills/poteto-mode/worker.md`](../../skills/poteto-mode/worker.md)
- [`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)
- [`agents/poteto-agent.md`](../../agents/poteto-agent.md)
