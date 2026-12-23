# role line 与模型设置

## 一句话

`setup-pstack` 把"哪个 role 用哪个模型"写进一份设置文件，一行一个 role。0.15.51 的默认是一条 Opus 5.5 线打底：代码、判断、文字都落在 `claude-opus-5-5-xhigh-fast`；家族多样性只在面板里出现。为什么换家族才有独立信号，见 [模型角色](../02_core-mechanisms/model-diversity.md)。

## 设置文件

Cursor 写 `~/.cursor/rules/pstack-models.mdc`（带 `alwaysApply: true`）；Claude Code 写 `~/.claude/rules/pstack-models.md`；其他 harness 写 `~/.agents/pstack-models.md`。格式是两行元数据，然后一行一个 role：

```text
# defaults: 3
# budget: large (xhigh)
feature, refactoring: claude-opus-5-5-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh-fast
arena runners: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
```

- 值可以是单个 slug、逗号分隔的列表，或 `inherit-parent` / `auto`。
- `arena runners`、`interrogate reviewers` 的值是列表：每一项各跑一个 subagent，列表长度决定 fan-out 数量。
- `arena cross-judge pool` 也是列表，但 Arena 只跑一个 judge：按列表顺序挑第一个不属于父会话供应商的条目。Fable 与其他 Claude 模型算同一家。
- `swarm workers` 是每个 worker 的默认模型，除非 race 或 comparison 按 arm 另配。
- 删掉一行，该 role 退回 skill 内写的默认值。

`# defaults: 3` 是版本标记。没有这一行的旧设置由 `setup-pstack` 在读取时迁移，规则见 [setup-pstack 单页](../05_skill-reference/01_entry-and-communication/setup-pstack.md)。

## 默认 role line

以下是 plugin `0.15.51`（2026-12-09）的默认值；slug 会随模型发布过时。

| role | 默认 | 用途 |
|---|---|---|
| `feature, refactoring` | `claude-opus-5-5-xhigh-fast` | 功能与重构的代码委派 |
| `bug-fix` | `claude-opus-5-5-xhigh-fast` | 修复实现 |
| `perf-issue` | `claude-opus-5-5-xhigh-fast` | 性能修复 |
| `hillclimb` | `claude-opus-5-5-xhigh-fast` | 指标爬坡循环 |
| `judgment and prose` | `claude-opus-5-5-xhigh-fast` | 判断与文字 |
| `arena runners` | `claude-fable-5-2-high`, `claude-opus-5-5-high-fast`, `gemini-4-neon-xhigh` | 候选生成 |
| `arena cross-judge pool` | `claude-opus-5-5-high-fast`, `gemini-4-neon-xhigh` | 跨模型裁判池 |
| `swarm workers` | `claude-opus-5-5-high-fast` | 并行 worker |
| `interrogate reviewers` | `claude-fable-5-2-high`, `claude-opus-5-5-high-fast`, `gemini-4-neon-xhigh` | 对抗评审 |

旧的 `hardest tasks`、`how explorer`、`how explainer`、`why investigators`、`why synthesizer`、`reflect tooling`、`reflect judgment, divergent, synthesizer`、`architect runners` 都已从默认表消失；读到这些行说明设置来自旧版本，应当迁移或删除。

## 预算

`setup-pstack` 问三选一，每档给 role 一个目标档位：

| 预算 | 目标 effort |
|---|---|
| large | xhigh |
| medium | high |
| small | medium |

- 目标 = 该 role 默认值的档位按预算移动：`large` 不动，`medium` 降一档，`small` 降两档。阶梯是 `xhigh` > `high` > `medium` > `low`，**没有 `max`**。
- effort token 是 slug 的最后一个 token，或在 `-fast` 之前的那个。
- 目标档位不存在时，取同家族里不高于目标的最高档；该家族没有可用 slug 时，把该 role 标成"需要选择"。
- `inherit-parent` 和 `auto` 不参与改写，表示这个 role 跑在父会话模型上。
- 面板角色（`arena runners`、`interrogate reviewers`）按各自列的档位走；预算只移动它们的起点，不改变列表结构。

## 每个 spawn 前再调整

设置文件给的是起点，不是终点。`poteto-mode` 的 **Subagents** 规则要求每次 spawn 前按任务再调，但仍受角色与家族约束：

- 最难或最微妙的工作：升一档，最高到 `xhigh`。
- 判断类工作：降一档；例行工作：降两档或更多。
- 面板席位保持它列出的档位，不随预算或难度再动。
- Opus 5.5 永远用 `-fast` 的 slug；Fable 5.2 与 Gemini 4 Neon 没有 fast slug，不要写。
- 验证是例外：固定在 `swarm workers` 的模型上，保证验证者与实现者的分工稳定。
- `auto` / `inherit-parent` 的 role 留在父会话模型上，不参与升降。
- 可以换档位，但要保持 role 指定的家族，否则列表型 role line 会退化成同一个模型跑多遍。

## 降级

所有 skill 共享同一套写法：

1. 设置文件或该行缺失：用 skill 内的默认值。
2. 值是 `auto` / `inherit-parent`：省略 `model` 并改派 `generalPurpose`（因为 `poteto-agent` 固定写了 Opus 5.5），跟随父会话。
3. 调整后的 slug 被 harness 拒绝：**不要再传同一个 slug**。依次退到 role line 或默认值，再退到调用方 skill 的 fallback，再取同家族最近的可用 slug。
4. 都不行：省略 `model`，并说明。降级必须可解释，不悄悄换家族。

## 边界

- **默认 slug 是快照。** `claude-opus-5-5-xhigh-fast`、`claude-fable-5-2-high`、`gemini-4-neon-xhigh` 会随模型发布过时；源码没有版本映射表。
- **默认高度集中。** 代码、判断、文字默认都是同一个 Opus 5.5 slug，独立信号只从面板来；Fable 5.2 在面板外只有两种启用理由（用户点名，或两次 Opus 5.5 xhigh 跑同一条 brief 都没过检查）。
- **role 名是自由文本。** 设置文件没有 schema 校验，拼错 role 名不会报错，只会悄悄退回默认值。
- **effort 只有部分 harness 支持。** Claude Code 的 `Agent` 有 effort 选项；别处可能只能靠 slug 本身编码档位。
- **列表型 role line 的成本会叠加。** `arena runners`、`interrogate reviewers` 各三项时，一次运行可能派出多个 agent，再加 judge。
- **旧配置需要迁移。** 没有 `# defaults: 3` 的设置会按版本规则改写（如 `unlimited` → `large`），任何规则里的旧 Gemini 条目都会重置为 `gemini-4-neon-xhigh`。

## 关键洞察

1. 0.15.51 把默认从"代码用 Grok、判断用 Opus"翻成 Opus-first：单一家族打底降低了路由与降级的复杂度，家族多样性只留给真正需要独立信号的面板。
2. role 比模型名稳定。"判断与文字"这个 role 不会因为模型换代而改变。
3. 预算是一根全局旋钮，不是每个 role 的独立设置，而且只动档位、不动家族。
4. 降级必须同家族。换家族会破坏列表型 role line 的差异，比降档更危险。

## 源码

- [`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)（Steps 2–6）
- [`skills/poteto-mode/SKILL.md`](../../skills/poteto-mode/SKILL.md)（Subagents 一节）
