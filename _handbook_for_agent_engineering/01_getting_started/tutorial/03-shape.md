# 03 先给数据一个形状

> 教程 03 · 上一页：[02 把顺序摆出来](./02-order.md) · 下一页：[04 先画形状再写代码](./04-design.md)

## 眼前的问题

你要给列表页加批量归档。直觉是：加一个按钮、加一个确认框、调一个接口。

这些是界面和动作。它们下面还有一个更早的决定：**归档这件事，数据长什么样？**

## 一句话判断

**写代码之前，先命名数据形状：输入、输出、失败出口。形状对了，后面的代码会变简单；形状错了，后面每个分支都在替它打补丁。**

![输入、数据形状、输出与失败出口](./figures/03-shape.svg)

## 把形状写出来

批量归档可以写成三个东西：

**输入。**

```text
Selection =
  | { scope: "page" }
  | { scope: "all" }
  | { scope: "ids", ids: Id[] }
```

**输出。**

```text
ArchiveResult = {
  archived: Id[],
  skipped: { id: Id, reason: "already-archived" | "permission" }[]
}
```

**失败出口。**

- 空选择：什么都不做，还是报错？
- 全部已归档：成功但 `archived` 为空，还是失败？
- 没权限：整批失败，还是逐条 `skipped`？

这三个问题不回答，代码里就会出现一堆散落的 `if`：这里判断空、那里判断权限、另一个地方又假设全部成功。

## 为什么先做这件事

数据形状决定后面每个决定的可逆性。

- 输入写成 `ids: Id[]`，后面就要处理空数组、重复 id、不存在的 id。
- 输入写成带 `scope` 的联合类型，空选择和"整页"就是两个不同的状态，代码不用猜。
- 输出把 `archived` 和 `skipped` 分开，失败就不是一个布尔值，而是一份可以展示、可以重试的清单。

这就是"把领域写进结构"：不是多写类型，是让错误状态写不出来，让正确的路径只有一条。

## 你现在能做什么

在让 agent 写代码之前，先让它回答三个问题：

1. 输入有哪几种形状？
2. 输出有哪几种结果？
3. 失败有哪几个出口？

如果它答不出来，先做只读调查或一个原型，不要直接进实现。

## 源码

- [`skills/poteto-mode/SKILL.md`](../../../skills/poteto-mode/SKILL.md) 的 Non-negotiables（先命名 data shape）
- [`skills/principle-model-the-domain/SKILL.md`](../../../skills/principle-model-the-domain/SKILL.md)
- [`skills/principle-foundational-thinking/SKILL.md`](../../../skills/principle-foundational-thinking/SKILL.md)
