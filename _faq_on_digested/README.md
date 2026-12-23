# 用 pstack 的思路做事

> 从模糊意图，到一次你真正敢信的完成。

这个目录按问题组织。一个子目录一个问题：`question.md` 写这个问题的边界，`answer.md` 给结论和展开。五个问题是主线，覆盖从判断、承诺、方法与执行到收口和复利；另加两个回声：pstack 的思考精髓是什么，外面的人怎么看它。

pstack 表面上是一堆 skill、playbook 和 principle。把这些名字拿掉，它其实在回答三个问题：

1. **你要的"对"是什么？** 能不能写成一句可以判真假的话？
2. **为了让它变成真的，该用哪种办法？** 理解、原型、设计、对抗、覆盖，各买的是哪一种确定性？
3. **它说"做完了"的时候，你凭什么信？** 证据落在哪，谁给的，能不能重跑？

## 一张图

```text
你（operator）                         agent
问题 · 取舍 · 验收 · 放行   ──────▶   理解 · 设计 · 实现 · 自检
        │                                  │
        └────── 承诺：目标 + 完成条件 + 证据 + 约束 ──────┘
                           │
                           ▼
              方法：理解 / 原型 / 设计 / 对抗 / 覆盖
                           │
                           ▼
              证据：真实产物 / 独立 verdict / 决策轨迹
                           │
                你，或者另一个独立的人来判断
                           │
                           ▼
                   放行 ──▶ 写回环境
                              （下一次默认更好）
```

这份文档只在这张图上加细节，不加分支。

## 五个问题

| 维度 | 问题 | 一句话结论 |
|---|---|---|
| 视角 | [我不写代码，怎么判断 agent 做得对不对？](./01_can-i-judge-without-code/answer.md) | 看真实使用里的行为，看证据能不能被别人重跑 |
| 承诺 | [怎么把模糊想法变成一句可检验的完成条件？](./02_what-counts-as-done/answer.md) | 五个位置，done check 要可观察、可失败、在真实产物上 |
| 方法与执行 | [面对一个任务，该用哪种方法、哪些事该交出去？](./03_how-should-i-run-it/answer.md) | 先诊断缺哪种确定性，再把顺序、权力和上下文摆清楚 |
| 质量 | [它说做完了，我凭什么信？](./04_how-do-i-know-it-works/answer.md) | 没写这份代码的人，在真实产物上跑出证据 |
| 复利与边界 | [这套东西怎么越用越省力，什么时候该停？](./05_when-should-i-stop/answer.md) | 纠正变结构；按"错了能不能兜住"缩放 |

五问是一条链，不是菜单：先判断，再定义，再跑，再验收，最后才谈复利和边界。每一问都配了图，先看关系，再读文字。

### 两个回声

| 回声 | 问题 | 一句话结论 |
|---|---|---|
| 精髓 | [pstack 的思考精髓是什么？](./06_what-is-the-essence/answer.md) | 先深再快；先证明再并行；写更少但更好 |
| 外部 | [外面的人怎么看 pstack？](./07_what-do-outsiders-see/answer.md) | 验证是瓶颈；它像管理方法；文档会过时 |

两个回声是延伸，不增加主线的层数。

## 为什么这套东西对不写代码的人特别有用

工程师的默认监督方式是读 diff。你不读 diff，或者读得慢。这看起来是劣势。

但它逼出另一种监督方式，而且这种方式更接近 agent 时代的真实瓶颈：**不看它写了什么，看它在真实使用里做了什么；不听它说做完了，看证据能不能被别人重跑。**

代码是 agent 的母语。你的母语是"什么算对"。这两件事刚好可以分工。

pstack 的重心不在工程技巧。它更像一个产品经理会设计出来的系统：先定义验收，再组织生产；先问"怎么证明"，再问"怎么实现"。

产品经理的几个习惯，在这套东西里都有对应：

| 习惯 | pstack 里的对应 |
|---|---|
| 先定义用户看到什么 | done check 与 proof |
| 用原型代替争论 | `prototype`，能跑就不问 |
| 验收不由做的人签字 | 非作者 verdict |
| 把重复的反馈变成规范 | `correct` 与 `reflect` |

## 怎么读

**只有五分钟。** 读完这张图和五个问题表，再挑一个最像你此刻处境的问题。

**第一次用。** 先读 [承诺](./02_what-counts-as-done/answer.md)，把下一次任务的完成条件写出来；再读 [方法与执行](./03_how-should-i-run-it/answer.md)，决定怎么跑、哪些事交出去；做完之后读 [质量](./04_how-do-i-know-it-works/answer.md)，看证据够不够。

**想判断值不值得用。** 读 [复利与边界](./05_when-should-i-stop/answer.md) 的"成本"和"什么时候别用"。

**想带团队。** 读 [方法与执行](./03_how-should-i-run-it/answer.md) 的授权与数据边界，再读 [复利与边界](./05_when-should-i-stop/answer.md) 的团队一节。

**想知道它为什么这样设计、外面怎么看。** 先读 [06 精髓](./06_what-is-the-essence/answer.md) 和 [07 外部回声](./07_what-do-outsiders-see/answer.md)，再看 [`_digested/06_comparisons-and-critiques/pstack-reception.md`](../_digested/06_comparisons-and-critiques/pstack-reception.md) 的来源与强度。这份文档讲"怎么想、怎么做"，机制与源码位置在 [`_digested/`](../_digested/README.md)，概念与用法在 [`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md)。

## pstack 是什么

一句话：一套给 coding agent 的工作流 skill 集。`poteto-mode` 读请求，匹配一个 playbook，把步骤逐字复制进 todo；步骤里再调用 skill 或派 subagent；证据与独立验证负责收口。

本仓库的基线是 pstack 0.15.51：60 个 skill、22 个 playbook、24 条 principle。数字会随上游变化，页内涉及版本的地方以仓库当前状态为准。

安装、模型与预算不在本文展开。安装见 [`docs/guide/01-setup.md`](../docs/guide/01-setup.md)，分发与部分安装的代价见 [`_digested/01_system-architecture/distribution.md`](../_digested/01_system-architecture/distribution.md)，模型角色见 [`_digested/01_system-architecture/model-panel.md`](../_digested/01_system-architecture/model-panel.md)。

## 这份文档不做什么

它不逐条解释每个 skill。那在 [`_digested/05_skill-reference/`](../_digested/05_skill-reference/README.md)。

它不教你 pstack 的字段和状态机。那在 [`_handbook_for_agent_engineering/`](../_handbook_for_agent_engineering/README.md)。

它不收集外部来源；外部回声的判断在 [07](./07_what-do-outsiders-see/answer.md)，来源与强度在 [`_digested/06_comparisons-and-critiques/pstack-reception.md`](../_digested/06_comparisons-and-critiques/pstack-reception.md)。

它也不解决"该不该做这个功能"。那是你的工作，pstack 从你说得清"什么算对"开始。

## 怎么维护这五个问题和两个回声

五个问题是主线的五层，两个回声是延伸；都不再往下切。新问题先看它是不是现有某一问的一部分：是，就补进那一问的 `answer.md`，不建新目录。只有整层判断缺失，或者两个问题可以被一个更好的问题替代时，才调整这五个。

每一问的 `question.md` 写边界，`answer.md` 先给 `## 直接回答`，最后 `## 继续阅读`。改完跑 `python3 _digested/07_doc-checker/check_docs.py`。

## 继续阅读

- [系统总览](../_digested/01_system-architecture/README.md)：pstack 由哪些部分组成
- [概念手册](../_handbook_for_agent_engineering/README.md)：pstack 的术语与用法
- [维护约定](../_digested/MAINTAINING.md)：这三层文档怎样与上游同步
