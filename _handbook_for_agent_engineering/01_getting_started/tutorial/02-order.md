# 02 把顺序摆出来：playbook 步骤进 todo

> 教程 02 · 上一页：[01 选入口](./01-choose-entry.md) · 下一页：[03 先给数据一个形状](./03-shape.md)

## 眼前的问题

你用了 `/poteto-mode`，它说"已匹配 Bug fix"。接下来最容易发生的，是它直接开始读代码、改代码。

顺序一旦由临场发挥决定，复现、验证、评审这些门就会被跳过。跳过的步骤不会报错，只会在最后变成一句"已修复"。

## 一句话判断

**匹配到 playbook 后，先把该 playbook 的步骤原样复制进 todo。你在开工前就能看见路线；走错了，现在打断最便宜。**

![请求匹配 playbook，步骤进 todo](./figures/02-order.svg)

## 实际发生了什么

`poteto-mode` 读到请求后：

1. 匹配一个 playbook。
2. 打开 `playbooks/<title>.md`。
3. 把该 playbook 的步骤复制进 todo。
4. 再写这次任务特有的 todo。

为什么要原样复制，不概括？因为概括会丢步骤。一份 Bug fix 的步骤可能是"复现 → 找根因 → 修 → 在同一表面验证"；被概括成"修一下并验证"之后，复现和同一表面验证就没了。

todo 是最便宜的状态记录。它不完美，但它在你开工前就把"打算怎么走"摆在桌面上。

## 一个例子

Bug fix 的步骤（大意）：

```text
1. 在真实表面复现
2. 找到根因，不修症状
3. 写一个会失败的测试（有便宜测试路径时）
4. 修
5. 在同一表面验证
6. 收口：提交、PR、证据
```

如果 agent 直接从第 4 步开始，你会在最后看到一份"已修复"的报告，但不知道第 1 步做没做、第 5 步跑没跑。

步骤进 todo 之后，你可以在第 1 步之前就问："你打算在哪复现？"这比事后追问便宜得多。

## 你现在能做什么

mode 匹配到 playbook 后，先看 todo，再让它开工。

- 路线不对：现在打断，换 playbook 或换入口。
- 某一步看不懂：问它这一步要产出什么。
- 任务比 playbook 小：直接调单 skill，不要套完整流程。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Playbooks 一节
- [`skills/poteto-mode/playbooks/`](../../../skills/poteto-mode/playbooks/)
- [`docs/guide/02-poteto-mode.md`](../../../docs/guide/02-poteto-mode.md)
