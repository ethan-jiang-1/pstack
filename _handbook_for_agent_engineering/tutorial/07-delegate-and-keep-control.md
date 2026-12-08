# 用 kickoff 派 subagent

> 教程 07 / 12 · 上一页：[06 用 tdd 先看见红](./06-tdd-red-first.md) · 下一页：[08 用 verdict 证明](./08-prove-the-promise.md)

## 眼前困惑

你把一块工作交给 subagent，回来看见一句"做完了"。diff 里有些你没同意的改动，验证步骤也说不清跑没跑。问题通常不在模型，而在输入：你没有给出一份能让陌生执行者独立完成的 kickoff。

pstack 的 subagent 默认值是：后台运行、agent 模式（`readonly` 会剥掉 MCP）、给文件指针而不内联、按角色指定模型。源码：`skills/poteto-mode/SKILL.md#Subagents`。

## 现在动作

### 1. 写 kickoff：先让它读 worker.md

kickoff 的第一行固定是 `Read <path>/worker.md before anything else.`，然后写这一次的任务。`worker.md` 承载所有任务共享的规则，不在每条 kickoff 里重抄：

```text
目标：让勾选导出只导出选中的行。
范围：可以写 exporter/ 与 export-page/；不改 skills/ 与 package.json；独占 branch feat/export-selection。
验收：勾选 3 行导出 3 行，表头与全量一致；无勾选时按钮禁用并提示。
验证：`pnpm test exporter`；打开导出页勾选 3 行、下载并读行数。
```

源码：`skills/poteto-mode/worker.md`。

写不出一句话的目标或能通过/失败的验收，说明 unit 还没切好，先不要 spawn；含糊的 kickoff 会安静地失败，因为 worker 不能反问你。

### 2. 默认开 fresh subagent

给新任务开新 subagent，带 consolidated scope：原始 kickoff、后续指令、上一个 agent 的报告和分支。只有新工作确实依赖旧 agent 的状态（本地 checkout、未提交改动、还在跑的进程）时才 resume。源码：`skills/poteto-mode/SKILL.md#Subagents`。

### 3. 选对 subagent 类型

playbook 步骤里的委派用 `poteto-agent`；`interrogate`、`swarm`、`arena` 自带 `subagent_type`，不被覆盖。源码：`skills/poteto-mode/SKILL.md#Subagents`。

### 4. 父 agent 保留判断

子 agent 的产出要自己复核：看 diff、跑检查、写总结，不原样转述"我改好了"。源码：`skills/poteto-mode/SKILL.md#Subagents`。

### 5. `control surface` 不是父 agent 的控制权

pstack 的 `control surface` / `control skill` 指 `control-ui`、`control-cli` 这类驱动真实应用的东西。父 agent 保留的是 kickoff、todo 和最终判断；不要把这三样叫 `control surface`。

## 可见成果

一份 kickoff，加一个明确的 subagent 类型与 fresh/resume 选择。

## 休息点

可以停在这里。下一步是把 subagent 的结果收回来，用 verdict 而不是自报来判断。

## 下一段

[08 用 verdict 证明](./08-prove-the-promise.md)：`prove-it-works` 看真实产物，`shipping` 要非作者 verifier 的 `PASS` 或 `PASS+NOTES`。
