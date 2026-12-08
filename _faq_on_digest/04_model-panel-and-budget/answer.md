# 先跑 `/setup-pstack`，预算选 large，面板保留多个家族

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [role line](../../_digest/system/model-panel.md)

## 直接回答

跑一次 `/setup-pstack`，让它探测当前 harness 真正可用的 slug，预算选 `large`（xhigh）。0.15.51 的默认分工是 **Opus 5.5 一条线打底**：代码、判断、文字都落在 `claude-opus-5-5-xhigh-fast`；家族多样性交给面板（`arena runners`、`interrogate reviewers`、`arena cross-judge pool` 的默认列表已经混入 Fable 5.2 与 Gemini 4 Neon）。不要为了"多模型"把代码角色手动拆到不同家族，那是旧版本的默认。

> **哪条是规则，哪条是建议。** 源码明确要求换家族的场合：`eval` 第 5 步的盲评 judge 要来自与实现者不同的 vendor；`arena` 的 cross-judge 永远不选父会话的 vendor（Fable 算 Claude；不知道父模型时用第一个真实 slug 并说明 vendor 检查没跑）；`show-me-your-work` 交回前要一个不同家族的 subagent 复查 decision trail。`interrogate` 的 reviewers 只是默认列表里混家族，没有强制要求。源码：`skills/poteto-mode/playbooks/eval.md` 第 5 步、`skills/arena/SKILL.md` Phase C、`skills/show-me-your-work/SKILL.md`。

## 第一步：让它探测，不要手写

`setup-pstack` 的第一步是枚举当前会话能传给 subagent 的模型 slug（Cursor `Task`、Claude Code `Agent`、OpenCode `task`、Codex `spawn_agent`）。它能检测到时以检测结果为准；检测不到时才让你粘贴。不要写一个没有确认可用的 slug，否则每次 spawn 都会走降级。

## budget 怎么选

三个档位的 effort 映射见 [role line 的预算一节](../../_digest/system/model-panel.md#预算)。选法：不确定就用 `large`（xhigh，与 skill 内默认值一致）；需要更多余量时没有 `unlimited` 可升，最高就是 `xhigh`；日常判断用 `medium`；例行、机械、成本敏感的活才降到 `small`。

两个细节：

- 预算是**全局起点**，不是每个角色的最终值。`poteto-mode` 仍会按任务升降一档，上限 `xhigh`。
- 目标档位在某个家族不存在时，取同家族不高于目标的最高档。Gemini 4 Neon 最高只到 `xhigh`；Fable 5.2 与 Gemini 都没有 `-fast` slug。

## 角色不是按 skill 分

角色按**工作性质**分，多个 skill 共享一个角色：

- **代码**：feature、refactoring、bug-fix、perf-issue、hillclimb、swarm workers。
- **判断与文字**：judgment and prose。
- **面板**：arena runners、interrogate reviewers、arena cross-judge pool。

0.15.25 的 `how explorer`、`how explainer`、`why investigators`、`why synthesizer`、`reflect tooling`、`reflect judgment, divergent, synthesizer`、`architect runners`、`hardest tasks` 都已从默认表退役；旧文件里读到这些行，按退役角色丢掉。

## 面板角色为什么是列表

列表的每一项对应一个 subagent：

- `arena runners` 三项 → 三个候选（默认 `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh`）。
- `interrogate reviewers` 三项 → 三个 reviewer。
- `arena cross-judge pool` 是池子，Arena 只跑一个 judge：按顺序挑第一个不属于父会话 vendor 的条目；父 vendor 未知时用第一个真实 slug 并说明。

如果把面板角色全填成同一个模型，流程仍然会跑，但"独立候选"和"对抗评审"变成了同一模型的多次采样。

## `auto` 与 `inherit-parent`

两者在运行时等价：都表示这个角色跟随父会话模型，spawn 时省略 `model`。它们不需要出现在探测到的 slug 列表里。cross-judge 池里出现 `auto` / `inherit-parent` 时永远不选它。

## 常见错误

1. **写未确认的 slug。** 每次运行都降级，且日志里到处都是 fallback。
2. **照搬旧默认。** 旧版的代码角色是 Grok、判断角色是 Opus；0.15.51 已改成 Opus 一条线，照抄旧 slug 会得到一堆过期项。
3. **把预算当成硬上限。** 它只是起点；mode 仍会按任务调整，最高 `xhigh`。
4. **手改错文件。** Cursor 是 `~/.cursor/rules/pstack-models.mdc`，Claude Code 是 `~/.claude/rules/pstack-models.md`，其他 harness 是 `~/.agents/pstack-models.md`。
5. **忽略面板 fan-out 的成本。** 每个列表项都是一个完整 subagent，一次运行可能是十几个。

## 继续阅读

- [当前行为的源码](../../skills/setup-pstack/SKILL.md)
- [role line：角色、预算与降级](../../_digest/system/model-panel.md)
- [模型角色](../../_digest/patterns/model-diversity.md)
