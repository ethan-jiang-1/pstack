# pstack 手册

这是一份讲 pstack 自身概念与取舍的手册：`poteto-mode` 怎样把请求匹配到 playbook，kickoff 怎样写，verdict 怎样产生，`shipping` 在哪里停下，`correct` 与 `reflect` 怎样改环境。它不发明 pstack 之外的方法名，也不把外部方法映射成 pstack 的机制。

> 教程与手册只使用 pstack 的 skill、playbook、字段、角色与状态。没有 pstack 依据的章节不建，没有 pstack 对应物的名字不发明。结构见 [PLAN.md](./PLAN.md)，术语见 [CONTEXT.md](./CONTEXT.md)，写作约束见 [STYLE.md](./STYLE.md)。

## 这份手册不管什么

手册只讲 pstack 自己的概念、用法与取舍。它**不逐项比较外部方法，也不替你做采用决定**——这些在另外两层：

| 你在问 | 去哪里 |
|---|---|
| 这套设计有没有外部依据？ | digest 的 [共鸣与分歧](../_digest/landscape/corroboration.md) |
| 它是不是太重了？ | [pstack 思路：成本与边界](../_faq_on_digest/05_when-should-i-stop/answer.md)、digest 的 [反面的声音](../_digest/landscape/critiques.md) |
| 同类框架这么多，为什么用它？ | [pstack 思路：路线与边界](../_faq_on_digest/05_when-should-i-stop/answer.md)、digest 的 [同类做法](../_digest/landscape/alternatives.md) |

这是有意的分工：手册里每一句都能落回源码，所以它能被 `grep` 验证；外部评价、对照与采用决定不能被这样验证，所以它们不放进来。

## 两种读法

| 你现在的状态 | 从这里开始 | 你会得到什么 |
|---|---|---|
| 第一次用 pstack，想知道一次任务怎样从 prompt 走到落地 | [教程](./tutorial/README.md) | 一条连续路径：prompt 五项 → mode/playbook → todo → architect/tdd → kickoff → verdict → shipping → correct/reflect |
| 已经用过，想查某个机制，或想知道为什么这样取舍 | [手册](./manual/README.md) | 按机制与取舍组织的源码解释、操作边界与代价 |

## 与 `docs/guide/` 的分工

pstack 自带的 [`docs/guide/`](../docs/guide/README.md) 是英文操作教程，面向"今天要跑一遍"的读者；本手册是中文的概念、用法与取舍教程，讲每个机制怎么用、字段与边界是什么。手册把 guide 当来源引用，但不复制它的流程步骤。两者说法不一致时，以 `skills/**/SKILL.md` 和 guide 为准，改手册。

guide 与 digest 的分工见 [digest README](../_digest/README.md) 里「与 `docs/guide/` 的分工」一节。

## 教程

教程从 [00 用 prompt 说清一件事](./tutorial/00-start-here.md) 走到 `11`，每页只处理一个 pstack 机制，并给出来源：

- `00–04`：prompt 五项、mode 与单 skill、playbook 步骤进 todo、named data shape、`architect` 的 public surface。
- `05–08`：`feature` step 3 / `multi-phase-plan`、`tdd`、kickoff 与 subagent、`prove-it-works` 与 verdict。
- `09–11`：`interrogate`、`shipping`、`correct` / `reflect`。

## 手册

手册按 pstack 的机制与取舍组织，不按"第二课程"组织：

1. Prompt、mode 与 todo
2. `architect`、`feature` 与 `multi-phase-plan`
3. Subagent 与 kickoff
4. 验证与 verdict
5. 评审与落地
6. 环境：`correct`、`reflect`、`encode-lessons-in-structure`
7. 定位：pstack 为什么长成这样

## 范围

**涵盖**：pstack 的 mode、playbook、skill、principle、subagent、kickoff、verdict、patch-id、contiguous verified run、feature map、decision trail、session pickup、pause safely、shipping、correct、reflect，以及这些机制背后的取舍与边界。

**不涵盖**：pstack 没有的 spec 生命周期、发布 / 灰度 / 回滚 / 发布后监控、独立的多人协作协议。pstack 停在 verified landing；部署只是 **Always pause** 里的一个不可逆动作。

## 约定

- pstack 的 skill、playbook、字段、角色、状态名保留原写法，不翻译成新名字。
- 中文只作解释；不出现"我们把 X 叫作 Y"的构造。
- 每个具体断言给源码位置：`skills/<name>/SKILL.md`、`skills/poteto-mode/playbooks/<name>.md`、`agents/<name>.md`、`docs/guide/<n>.md`。
- 写不出 pstack 出处的段落，删除或改成一句"pstack 不覆盖这个"。

术语表：[`CONTEXT.md`](./CONTEXT.md) · 写作约束：[`STYLE.md`](./STYLE.md) · 结构计划：[`PLAN.md`](./PLAN.md) · 源码映射：[`PROVENANCE.md`](./PROVENANCE.md)。

## 读完了还缺什么

手册只讲概念与用法。要查机制、要做一个决定时，换到另外两棵树：

| 你想知道 | 去哪里 |
|---|---|
| 系统为什么这样组织、每个机制在源码的哪个位置 | [系统总览](../_digest/system/README.md)、[机制索引](../_digest/patterns/README.md) |
| pstack 为什么这样取舍 | [第 7 章：定位](./manual/positioning.md) |
| 什么时候不该用它 | [pstack 思路：什么时候别用](../_faq_on_digest/05_when-should-i-stop/answer.md#什么时候别用) |
| 某个 skill / playbook / principle 的逐页解读 | [技能索引](../_digest/skills/README.md)、[playbook 索引](../_digest/playbooks/README.md)、[principles 索引](../_digest/principles/README.md) |
| 此刻该用 mode 还是单 skill、能否只装几个、自主到什么程度 | [pstack 思路](../_faq_on_digest/README.md) |
| 外部怎么看它、有没有独立证据、和同类框架比怎样 | [外部图景](../_digest/landscape/README.md) |
| 上游更新后这些解读怎么跟上 | [维护约定](../_digest/MAINTAINING.md)、[Change Log](../_digest/_change_log/README.md) |
