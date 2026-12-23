# 领人入门：15 分钟抓灵魂，1 小时跑通闭环

> **给谁看：** 第一次听说土豆姐 / pstack，或已经装上却不知道从哪条命令开跑的实践者。你不需要背 60 个 skill，也不需要懂底层状态机——按下面两步走完，你就已经掌握了 pstack 80% 的威力。
>
> 返回 [手册总入口](../README.md) · 准备好深潜机制与源码时去 [硬核深潜 `02_hardcore/`](../02_hardcore/README.md)

---

## 推荐阅读次序（按步打卡）

### Step 1（10–15 分钟）：先抢走核心思想与正反账本

直接读 [**`CORE_IDEAS.md`：核心思想与正反取舍**](./CORE_IDEAS.md)。

你会先看到两张定调的大图：
- [**信任架构全景图**](./figures/trust-architecture.svg) — 一眼看懂 pstack 最值钱的那堵红墙：`NO SELF`（写代码的人永远不能给自己发通行证）。
- [**ROI 四象限与正反取舍账本**](./figures/inherit-vs-avoid.svg) — 哪些反常识做法值得立刻抄进你的工作流，哪些重流程和坑必须绕开。

### Step 2（30–45 分钟）：跟着两条真实任务线跑完 10 页教程

进入 [**`tutorial/`：从 prompt 到落地的 10 页实战教程**](./tutorial/README.md)。

全教程不罗列零散技巧，而是用两条连贯的真实任务从头跑到尾：
- **第 00–02 页（“导出丢最后一行”）**：写清 `done check` 与 `proof` → 选 `/poteto-mode` 还是单 skill → 看步骤原样锁进 todo。
- **第 03–07 页（“列表页批量归档”）**：先定数据形状 → 跨边界设计选型 → 切成可并发验证的单元 → 写出不炸主线程的 brief → 拿真实产物和非作者 verdict 收口。
- **第 08–09 页（落地与复利）**：用 3-PR stack 讲连续段与 `patch-id` 落地；用 `dist/` 问题讲 `correct` / `reflect` 把教训写进仓库结构。

| 阶段 | 教程页 | 读完你会拿到什么 |
|---|---|---|
| 起手三板斧 | [00 写清什么算对](./tutorial/00-start-here.md) → [01 选入口](./tutorial/01-choose-entry.md) → [02 摆出顺序](./tutorial/02-order.md) | 一条可验收的 prompt + 入口决定 + 开工前可见路线 |
| 设计与切片 | [03 先定数据形状](./tutorial/03-shape.md) → [04 画形状再写码](./tutorial/04-design.md) → [05 切验证单元](./tutorial/05-slice.md) | 数据形状草图 + 双候选比较 + 并发安全切片 |
| 委派与收口 | [06 交出去干](./tutorial/06-delegate.md) → [07 用证据收口](./tutorial/07-evidence.md) | 一份 `worker.md` brief + 能打开看的真实证据 |
| 落地与复利 | [08 安全落地](./tutorial/08-land.md) → [09 写回环境](./tutorial/09-learn.md) | 底部连续验证段落地 + 一条会失败的结构检查 |

---

## 本区全部 10 张图解 ↔ 对应正文

| 图解位置 | 看什么 | 对应阅读页 |
|---|---|---|
| [`figures/handbook-arc.svg`](./figures/handbook-arc.svg) | 全书双轨分众地图 | [手册总入口](../README.md) |
| [`figures/trust-architecture.svg`](./figures/trust-architecture.svg) | 生产平面 vs 裁判平面红墙隔离 | [`CORE_IDEAS.md`](./CORE_IDEAS.md) |
| [`figures/inherit-vs-avoid.svg`](./figures/inherit-vs-avoid.svg) | 正面继承 vs 反面躲避 ROI 四象限 | [`CORE_IDEAS.md`](./CORE_IDEAS.md) |
| [`tutorial/figures/00-five-slots.svg`](./tutorial/figures/00-five-slots.svg) | Prompt 五格压缩管道 | [教程 00](./tutorial/00-start-here.md) |
| [`tutorial/figures/01-entry.svg`](./tutorial/figures/01-entry.svg) | 入口路由决策树（0/10 实证 vs 手动前门） | [教程 01](./tutorial/01-choose-entry.md) |
| [`tutorial/figures/02-order.svg`](./tutorial/figures/02-order.svg) | 反概括步骤锁 | [教程 02](./tutorial/02-order.md) |
| [`tutorial/figures/03-shape.svg`](./tutorial/figures/03-shape.svg) | 形状先于代码 | [教程 03](./tutorial/03-shape.md) |
| [`tutorial/figures/04-design.svg`](./tutorial/figures/04-design.svg) | 跨边界设计选型漏斗 | [教程 04](./tutorial/04-design.md) |
| [`tutorial/figures/05-slice.svg`](./tutorial/figures/05-slice.svg) | 切片与并发安全四闸门 | [教程 05](./tutorial/05-slice.md) |
| [`tutorial/figures/07-evidence.svg`](./tutorial/figures/07-evidence.svg) | 四道证据防线（绿 CI + 三层真正证据） | [教程 07](./tutorial/07-evidence.md) |

---

## 跑完入门，下一步去哪？

- **想把这些机制抄进你自己的团队/框架** → 进 [**硬核深潜 `02_hardcore/`**](../02_hardcore/README.md)（7 章机制拆解、分布式容错、盲测消融与源码核对）。
- **想 5 分钟快速回看“值不值 / 凭什么猛 / 10 分钟怎么抄”与现成模板** → 进 [**灵魂三问 `_faq_on_digested/`**](../../_faq_on_digested/README.md)。
- **想看这套体系的“味道”与 36 个单 skill 拆解** → 进 [**体系解读 `_digested/`**](../../_digested/README.md)。
