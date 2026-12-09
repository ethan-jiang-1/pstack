# 教程地图

教程从一条 prompt 开始，走一遍 pstack 的实际流程：prompt 五项 → mode/playbook → todo → data shape → `architect` → 切片 → `tdd` → kickoff → verdict → `interrogate` → `shipping` → `correct` / `reflect`。每页只处理一个机制，并给源码位置。

> 只使用 pstack 的 skill、playbook、字段、角色与状态；没有 pstack 依据的概念不写。结构见 [PLAN.md](../PLAN.md)，术语见 [CONTEXT.md](../CONTEXT.md)。

## 一条连续的路径

```text
00 把 prompt 写成 pstack 能接住的样子
  → 01 用 mode 还是单 skill
  → 02 把 playbook 步骤放进 todo
  → 03 先命名 data shape
  → 04 用 architect 画 public surface
  → 05 把工作切成可委派的单元
  → 06 用 tdd 先看见红
  → 07 用 kickoff 派 subagent
  → 08 用 verdict 证明
  → 09 用 interrogate 评审
  → 10 把验证过的一段栈落地
  → 11 用 correct 与 reflect 改环境
  → 教程之后
```

## 为什么这条路径是这个顺序

十二步的顺序不是教学编排，而是**一次改动必须依次通过的四道关**：

1. **意图能不能被固定**（00–02）。说不清的请求，后面每一步都在替它猜。
2. **形状能不能先定**（03–05）。数据形状决定后面每个决定的可逆性；切片决定每一步能不能被单独证明。
3. **有没有独立的证据**（06–08）。红绿、真实产物、非作者 verdict，堵的是三个不同的洞。
4. **能不能安全地交出去**（09–11）。评审、落地、把经验写回环境。

这个顺序里最容易被跳过的是第二道：直接开始写实现，等发现形状不对时，前面所有代码都成了沉没成本。第 03–05 步存在的理由就是把这个错误提前到最便宜的地方。

反过来，如果任务小到只有一步，不要走完整条路径。路径是给"跨多步、会被别人接手"的工作准备的；单点任务直接调对应的 skill。

源码：`skills/poteto-mode/SKILL.md#Playbooks`、`skills/poteto-mode/playbooks/feature.md`、`skills/principle-model-the-domain/SKILL.md`。

## 每页的五个区块

| 区块 | 问题 |
|---|---|
| 眼前困惑 | 这一页要解决的具体卡点 |
| 现在动作 | 这一页只让读者做的一件事 |
| 可见成果 | 十分钟后能看见、复述或留下的东西 |
| 休息点 | 为什么现在可以停 |
| 下一段 | 下一页处理哪个机制 |

## 台阶清单

| 台阶 | 主题 | 可见成果 |
|---|---|---|
| [`00` 从这里开始](./00-start-here.md) | prompt 五项 | 一条能进 mode 的 prompt |
| [`01` 用 mode 还是单 skill](./01-define.md) | 入口选择与 AskQuestion 分类 | 一个入口决定 |
| [`02` 把 playbook 步骤放进 todo](./02-playbook-steps-into-todo.md) | playbook 匹配与 `skip` | 一个带步骤的 todo |
| [`03` 先命名 data shape](./03-name-the-data-shape.md) | 类型与可观察结果 | 输入 / 输出 / 失败出口 |
| [`04` 用 architect 画 public surface](./04-architect-the-public-surface.md) | Phase B 草图 | 一个 `not implemented` 草图 |
| [`05` 把工作切成可委派的单元](./05-cut-work-into-delegable-units.md) | throughput checkpoint / plan | 四条 checkpoint 或一个 plan |
| [`06` 用 tdd 先看见红](./06-tdd-red-first.md) | red-green 与 skip | 一条先失败后通过的检查 |
| [`07` 用 kickoff 派 subagent](./07-delegate-and-keep-control.md) | kickoff 与 worker.md | 一份可独立执行的 kickoff |
| [`08` 用 verdict 证明](./08-prove-the-promise.md) | verdict / patch-id | 非作者 `PASS` 或 `PASS+NOTES` |
| [`09` 用 interrogate 评审](./09-review-for-merge.md) | 多模型评审与四桶 | 一个 lead verdict |
| [`10` 把验证过的一段栈落地](./10-land-the-verified-run.md) | shipping / babysit | 一段 contiguous verified run |
| [`11` 用 correct 与 reflect 改环境](./11-improve-the-environment.md) | 结构约束与 skill 修改 | 一条会失败的检查或一次 reflect 结论 |
| [`教程之后`](./after-tutorial.md) | 按卡点查手册 | 七章入口 |

## 与手册的关系

教程给一条连续路径；手册按机制给完整字段、例外和源码位置。卡住时，从 [手册目录](../manual/README.md) 的卡点表进入。

教程只走一条路。想先看系统全貌再决定读不读，去 [系统总览](../../_digest/system/README.md)；想按操作者的判断与动作来想，去 [pstack 思路](../../_faq_on_digest/README.md)。
