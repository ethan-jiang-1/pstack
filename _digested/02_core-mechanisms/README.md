# 机制索引

这一组页面按 pstack 的机制组织，不按 skill 逐条罗列。每页对准一个可以指认的位置：一节 SKILL.md、一份 playbook、一个字段，或设置文件里的一行 role。

playbook 与 principle 这两个机制各自有足够的内容，单独放在 [`../playbooks/`](../03_workflow-playbooks/README.md) 与 [`../principles/`](../04_engineering-principles/README.md)；下表只留入口。

| 机制 | 页面 | 源码 |
|---|---|---|
| Playbooks 一节把请求匹配到 22 份步骤协议 | [为什么会有 playbook 这个类别](../03_workflow-playbooks/why-playbooks.md) | [`SKILL.md#playbooks`](../../skills/poteto-mode/SKILL.md#playbooks) |
| 24 个 `principle-*` 在回复里被点名 | [为什么会有 principle 这个类别](../04_engineering-principles/why-principles.md) | [`SKILL.md#principles`](../../skills/poteto-mode/SKILL.md#principles) |
| role line 与列表长度决定模型和 fan-out | [模型角色](./model-diversity.md) | [`setup-pstack`](../../skills/setup-pstack/SKILL.md) |
| `poteto-agent` 与 `worker.md` 的 kickoff 契约 | [Subagent 与 kickoff](./subagent-topology.md) | [`worker.md`](../../skills/poteto-mode/worker.md) |
| verdict、patch-id 与 decision trail | [验证与 verdict](./evidence-first.md) | [`shipping.md`](../../skills/poteto-mode/playbooks/shipping.md) |
| `unslop`、`technical-writing` 与回复的写法 | [unslop 与 technical-writing](./prose-discipline.md) | [`unslop`](../../skills/unslop/SKILL.md) |
| `correct`、`reflect`、反散文消融与验证基建 | [correct、no-prose、reflect 与验证基建](./correct-reflect-verification.md) | [`correct`](../../skills/correct/SKILL.md) · [`no-prose`](../../skills/no-prose/SKILL.md) |
| Harness 一节的跨 harness 映射（对照表只在此维护） | [poteto-mode 的 Harness](./harness-mapping.md) | [`SKILL.md#harness`](../../skills/poteto-mode/SKILL.md#harness) |

## 按问题找

| 你想知道 | 先读 | 接着读 |
|---|---|---|
| 一句请求怎样变成一条可执行、带门的流程？ | [为什么会有 playbook 这个类别](../03_workflow-playbooks/why-playbooks.md) | [playbook 索引](../03_workflow-playbooks/README.md) |
| 怎样用一个名字改变 agent 的判断？ | [为什么会有 principle 这个类别](../04_engineering-principles/why-principles.md) | [principles 索引](../04_engineering-principles/README.md) |
| 这里的多个模型具体指什么？ | [模型角色](./model-diversity.md) | [role line](../01_system-architecture/model-panel.md) |
| 什么时候派 subagent，怎样写 brief？ | [Subagent 与 brief](./subagent-topology.md) | [调用模型](../01_system-architecture/invocation-model.md) |
| 怎样防止"测试绿了"被当成完成？ | [验证与 verdict](./evidence-first.md) | [自主与门](../01_system-architecture/autonomy-and-gates.md) |
| 回复和 PR 正文为什么也算交付？ | [unslop 与 technical-writing](./prose-discipline.md) | [`unslop` 单页](../05_skill-reference/04_build-and-deslop/unslop.md) |
| 怎样让下一次运行起步更好、同时删掉膨胀规则？ | [correct、no-prose、reflect 与验证基建](./correct-reflect-verification.md) | [`no-prose` 单页](../05_skill-reference/04_build-and-deslop/no-prose.md) |
| 换 harness 时哪些东西会坏？ | [poteto-mode 的 Harness](./harness-mapping.md) | [分发与安装](../01_system-architecture/distribution.md) |

## 读这些页时的约定

- **`system/` 与 `patterns/` 的分工**：`system/` 回答"系统由哪些部分组成、每部分的范围和代价是什么"，`patterns/` 回答"这个机制为什么这样设计、具体怎么运作"。同一张表、同一份清单只在一个地方维护，另一处只留索引和判断。
- 每个机制段落末尾给源码位置。事实以源码为准，页面只解释为什么这样拆。
- 页面里的名字只有 skill、playbook、字段、role 和状态，没有为方便叙述另起的名字。
- 计数会变，所以**权威值不写在页面里，由脚本现算**：任何页面写出的 skill / principle / playbook / 骨架计数，都由 [`07_doc-checker/check_docs.py`](../07_doc-checker/check_docs.py) 对源码重新数一遍，不一致即失败。索引页写带基线的数字（当前 `0.15.51`）；机制页只有在数字本身是论点时才写（例如"能力多、流程少"的 60 比 22），否则写"多个"或指向索引页。

## 本目录图解 ↔ 对应阅读页

| 图解 | 讲什么 | 对应正文 |
|---|---|---|
| [`figures/model-panel.svg`](./figures/model-panel.svg) | 9 行角色调音台、异厂商盲区面板与三档预算 | [模型角色](./model-diversity.md) |
| [`figures/evidence-funnel.svg`](./figures/evidence-funnel.svg) | 四种证据各堵一个洞，底部审计防作弊 | [验证与 verdict](./evidence-first.md) |
| [`figures/delegate-decision.svg`](./figures/delegate-decision.svg) | 什么时候值得派 subagent + 跑偏先查 brief | [Subagent 与 kickoff](./subagent-topology.md) |
| [`figures/environment-ladder.svg`](./figures/environment-ladder.svg) | 环境反熵增四件套：从单次修复到结构门禁 | [correct、no-prose、reflect 与验证基建](./correct-reflect-verification.md) |

## 相关入口

[系统总览](../01_system-architecture/README.md)、[技能索引](../05_skill-reference/README.md)、[playbook 索引](../03_workflow-playbooks/README.md)。要把一个机制放回完整流程，先读 [mode 与 playbook](../01_system-architecture/mode-and-playbooks.md)。
