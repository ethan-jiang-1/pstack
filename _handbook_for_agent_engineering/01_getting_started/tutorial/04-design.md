# 04 先画形状再写代码

> 教程 04 · 上一页：[03 先给数据一个形状](./03-shape.md) · 下一页：[05 切成可验证的单元](./05-slice.md)

## 眼前的问题

批量归档的数据形状有了。接下来是：这个动作住在哪？

- 对话框自己管选中、提交、错误，再调用归档接口？
- 还是一个 hook 管状态，对话框只负责显示？

这不是代码风格。这是形状。形状定错，后面每个调用者都要知道内部规则；形状定对，调用者只需要知道一件事。

## 一句话判断

**跨函数边界之前，先画两个形状：类型、签名、模块边界。选"每份状态一个 owner、每件事一条路、调用者知道最少"的那个。**

![两个候选形状，按三条标准选](./figures/04-design.svg)

## 两个形状

**形状 A：对话框拥有状态。**

```text
ArchiveDialog
  owns selected, submitting, error
  calls archive(ids)
  parent refreshes the list
```

**形状 B：hook 拥有状态。**

```text
useArchive(selection)
  owns status, result
  exposes archive()
ArchiveBar
  displays status, calls archive()
  parent passes onDone
```

按三条标准比：

| 标准 | 形状 A | 形状 B |
|---|---|---|
| 每份状态一个 owner | 选中在对话框，刷新在父组件，错误在对话框 | 归档相关状态都在 hook |
| 每件事一条路 | 归档只能从对话框发起 | 归档只能从 hook 发起 |
| 调用者知道最少 | 父组件要知道对话框怎么刷新 | 父组件只知道 `onDone` |

形状 B 通常更好：状态有单一 owner，调用者不需要知道归档内部发生了什么。

## 什么时候做原型

如果问题不是"形状怎么定"，而是"哪种感觉更好"，做原型，不要讨论。

- 模态框还是行内条？
- 归档后是留在列表里，还是跳到"已归档"？
- 批量操作栏出现在顶部还是底部？

这些能靠跑一次看出来。`/poteto-mode prototype a few options for the bulk archive bar`，让它把几个变体放在一个切换器后面，驱动一遍，留下截图。

## 什么时候用 arena

如果形状很贵、改起来很痛，比如公开 API、数据格式、跨服务协议，用 `arena` 开多个候选，让不同模型各做一个，再由另一个厂商的 judge 评。

一行组件的布局不值得 arena。一个会被很多调用者依赖的接口值得。

## 你现在能做什么

在让 agent 写实现之前，让它给你两个形状，每个不超过十行：类型、签名、谁拥有哪份状态。

然后按三条标准选，或者做一个原型把感觉问题变成可观察的问题。

## 源码

- [`skills/architect/SKILL.md`](../../../skills/architect/SKILL.md)
- [`skills/poteto-mode/playbooks/prototype.md`](../../../skills/poteto-mode/playbooks/prototype.md)
- [`skills/arena/SKILL.md`](../../../skills/arena/SKILL.md)
