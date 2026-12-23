# 模型角色

pstack 不把模型写死在每个 skill 的正文里。每个 skill 声明自己需要的角色，[`setup-pstack`](../../skills/setup-pstack/SKILL.md) 把角色到模型的映射写进全局设置文件（`# defaults: 3`，共 9 个角色）；角色行缺失时退回 skill 内默认值。

![role line 与模型设置：0.15.51 角色、面板与预算](./figures/model-panel.svg)

> **读图判断：** 右边那三根推子是灵魂——预算只降档位不换家族，这样面板里的多厂商独立性就不会因为省钱而静默塌缩。

## 为什么必须换家族

换模型的目的不是“多试几次”，是**让错误不相关**。

同一个模型家族共享训练分布、先验和盲区；把同一份 diff 交给同一家族看两遍，第二遍大概率附和第一遍，成本翻倍而独立信息量接近零。因此源码在需要真正第二个独立信号的位置**硬性要求跨厂商**（`arena` 的 cross-judge、`eval` 的盲评 judge、`show-me-your-work` 交回前的轨迹复查；其中 Fable 归属 Claude 厂商，父会话是 Claude 时自动切 Gemini）。

反过来说，**同家族多跑也有价值，但买的是吞吐与覆盖率**，不是独立意见（如 `swarm` 分片验证、生成密集型 `arena`）。

## 角色行与面板开关

**列表型角色的长度本身就是 fan-out 开关**：`arena runners` 与 `interrogate reviewers` 填几个条目就派几个 subagent（包括 `auto` / `inherit-parent` 别名项）；`arena cross-judge pool` 虽也是列表，但只按顺序取第一个**不属于父会话厂商**的条目跑 1 个 judge。9 个角色的精确默认值只在 [role line 与模型设置](../01_system-architecture/model-panel.md#默认-role-line) 维护，本页不重复。

## 三个多模型 / 并发 skill 怎样读角色行（0.15.51）

- **`arena`：** `arena runners` 每项派一个候选到独立 worktree/目录；`arena cross-judge pool` 强制选异厂商只读 judge 按 Phase A rubric 匿名打分；父 agent 通读全量后与 judge 对照选 base 并手工 graft。源码：[`skills/arena/SKILL.md`](../../skills/arena/SKILL.md)。
- **`interrogate`：** 借用 `arena` 的隔离扇出，读 `interrogate reviewers` 派多厂商对手进独立 worktree；每条发现必须靠**真实运行失败**证明，主流程逐条重跑验真求并集，未运行意见全进 `Dropped`。源码：[`skills/interrogate/SKILL.md`](../../skills/interrogate/SKILL.md)。
- **`swarm`：** 常规分片默认用 `swarm workers`（默认 `claude-opus-5-5-high-fast`）；做模型竞速（model race）时，每条 arm 的模型在 Phase A 提前点名。源码：[`skills/swarm/SKILL.md`](../../skills/swarm/SKILL.md)。

（注：0.15.51 已移除旧版 `reflect` 与 `architect` 的退役角色行；`reflect` 改为单遍读取当前会话，`architect` 升级时直接复用 `arena`。）

## 为什么把模型放进设置文件

- **角色比 slug 稳定。** 模型名会换代、下架（例如从旧版 Grok 迁移到 0.15.51 的 Opus-first + Fable/Opus/Gemini 三席面板），而角色语义不变。
- **预算是单一全局旋钮。** `large` / `medium` / `small`（已取消旧版 `unlimited`/`max`）机械移动各角色默认档位，只动 effort token，不动家族。
- **面板退化一眼可见。** 如果把面板全配成同一个 slug，fan-out 仍会发生，但独立信号已经消失。

## 每次 spawn 前的二次调整（0.15.51）

`poteto-mode` 的 Subagents 规则从角色行或默认值出发：

- 最难或最微妙的工作升一档（封顶 `xhigh`，无角色高于 `xhigh`）；判断类降一档；例行工作降两档或更多；面板席位保持其所列档位。
- **Opus 5.5 始终使用 `-fast` slug**；Fable 5.2 与 Gemini 4 Neon 没有 fast slug，绝不加 `-fast`。
- **Fable 5.2 面板外例外规则：** 仅在用户明确点名，或同一 brief 连续两次 Opus 5.5 xhigh 均未过检查时启用（单纯“难”不够格）。
- **验证固定走 `swarm workers` 模型**；降级必须**同家族**且自报，拒接 slug 永不重复传递。

源码：[`skills/poteto-mode/SKILL.md#subagents`](../../skills/poteto-mode/SKILL.md#subagents)、[`skills/setup-pstack/SKILL.md`](../../skills/setup-pstack/SKILL.md)。

## 代价

- **成本随面板长度叠加。** 三席面板跑一次 `arena` 或 `interrogate` 是 3 份生成加额外验证/评判。
- **`shipping` 未强制跨厂商。** 落地 verifier 只要求没写这份代码，单模型主力配置下独立性仍是流程级而非厂商级（见 [共鸣与分歧](../06_comparisons-and-critiques/corroboration.md#赌注-4作者不能给自己发通行证)）。
- **默认 slug 是快照，且角色名无 schema 校验。** 拼错角色行静默回退默认，面板全配成同模型也不会报错。
- **综合与最终责任仍在单点。** 模型数量不能替代父 agent 亲自通读 diff 与证据。

## 关键洞察

1. **要的是不相关的错误，不是更多 token。** `arena` 买设计多样性，`interrogate` 买跨家族实跑证伪，`swarm` 买覆盖率。
2. **0.15.51 的 Opus-first 转向体现了收敛：** 主力日常统一在一个强模型家族降复杂度，把跨厂商成本集中花在真正需要独立信号的面板和盲评上。
3. **跨家族降级比降档更危险：** 降档只是变弱，跨家族会把多样性面板悄悄退化成单模型复读机。
