# 为什么要搞 22 份 playbook？直接让 agent 做不行吗？

> [FAQ 首页](../README.md) · [直接回答](./answer.md)

## 问题要解决什么

模型已经能读懂需求、能写代码、能自己拆步骤。那么再放 23 份"步骤协议"在仓库里，是不是把简单的事情复杂化了？很多人第一次看到 `playbooks/` 这个目录的反应是：这些内容写进提示词不就行了吗，为什么要单独维护 23 个文件？

这个问题讨论的是**这个类别为什么值得存在**：它换来了什么、什么时候可以直接做、以及它的代价。

## 不在本问题范围内

- 具体该选哪一份：见 [playbook 索引](../../_digest/playbooks/README.md) 的「按处境找」。
- 一份 playbook 长什么样、该按什么顺序读：见 [一份 playbook 的解剖](../../_digest/playbooks/anatomy.md)。
- 哪些步骤是 gate、失败出口怎么写：见 [自主与 gate](../../_digest/system/autonomy-and-gates.md)。
- 什么时候用 mode、什么时候用单点 skill：见 [01：用 mode 还是单 skill](../01_mode-or-single-skill/answer.md)。
