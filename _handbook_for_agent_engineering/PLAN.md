# pstack 手册：结构

> 一本从通俗到硬核的手册。教程给一条连续的路，手册给概念与取舍，硬核附录给源码级细节。
>
> 只用 pstack 自身的词；没有源码出处的断言不写。写作约束见 [`STYLE.md`](./STYLE.md)，术语见 [`CONTEXT.md`](./CONTEXT.md)，逐页源码映射见 [`PROVENANCE.md`](./PROVENANCE.md)。
>
> 本文件描述手册现在长什么样，不记录写作过程。哪一页的断言对不上源码，就改那一页。

## 三段

| 段 | 读者 | 回答什么 | 规模 |
|---|---|---|---|
| 教程 | 第一次用 pstack | 一次任务怎样从 prompt 走到落地 | 10 页 |
| 手册 | 用过，要查机制 | 每个机制怎么用、代价是什么 | 7 章 |
| 硬核附录 | 要改 pstack 或审它 | 源码级规则、字段、边界 | 2 页 |

## 教程：10 页

| 页 | 讲什么 | 你会拿到 |
|---|---|---|
| 00 | 先把"什么算对"说清楚：prompt 的五个位置 | 一条能进 mode 的 prompt |
| 01 | 选入口：`/poteto-mode` 还是单 skill | 一个入口决定 |
| 02 | 把顺序摆出来：playbook 步骤进 todo | 一个开工前就能看见的路线 |
| 03 | 先给数据一个形状 | 输入、输出、失败出口 |
| 04 | 先画形状再写代码：`architect`、`prototype`、`arena` | 两个候选形状，或一个可比较的原型 |
| 05 | 切成可验证的单元 | 四个 checkpoint，或一个 multi-phase plan |
| 06 | 把工作交出去：kickoff 与 `worker.md` | 一份能独立执行的 brief |
| 07 | 用证据收口：`tdd`、真实产物、非作者 verdict | 一条能打开看的证据 |
| 08 | 落地：连续段、patch-id、`babysit` | 一段 verified run |
| 09 | 把经验写回环境：`correct`、`reflect`、`automate-me` | 一条会失败的检查，或一次环境改动 |

教程用两个例子：

- 00–02 用"导出丢最后一行"讲入口与顺序。
- 03–09 用"列表页批量归档"讲数据形状、设计、切片、委派、证据、落地和复利。

## 手册：7 章

| 章 | 主题 | 主要源码 |
|---|---|---|
| 1 | 意图与入口：prompt、mode、playbook、skill | `docs/guide/02`、`poteto-mode` |
| 2 | 设计与计划：data shape、`architect`、`prototype`、`arena`、plan | `architect`、`prototype`、`arena`、`feature`、`multi-phase-plan` |
| 3 | 委派与自主：subagent、brief、角色、上下文、授权、长任务 | `poteto-mode` 的 Subagents / Autonomy、`worker.md` |
| 4 | 验证与落地：`tdd`、验证 skill、`benchmark-checklist`、verdict、patch-id、`shipping` | `tdd`、`shipping`、`benchmark-checklist` |
| 5 | 对抗与评审：`interrogate`、`blast-radius`、`no-comments`、形式验证 | `interrogate`、`blast-radius`、`no-comments` |
| 6 | 环境与复利：`correct`、`reflect`、`encode-lessons-in-structure`、团队 | `correct`、`reflect`、`create-verification-skill` |
| 7 | 定位与边界：为什么没有 spec、为什么 router 手动、为什么 verdict 必须非作者 | `README.md`、`shipping`、`figure-it-out` |

## 硬核附录：2 页

| 页 | 回答什么 |
|---|---|
| A 源码级机制 | 60 个 skill 里谁会被模型触发、playbook 的骨架、verdict 与 patch-id 的精确规则、brief 与角色、harness 映射 |
| B 检查器与维护 | `check_docs.py` 验什么、页面契约、计数与链接怎么保持正确、新增页面怎么过 |

## 明确不覆盖

pstack 不写 spec，不做需求发现，不做发布 / 灰度 / 回滚 / 发布后监控，也没有组织级多人协作协议。它停在 verified landing；部署只是 **Always pause** 里的一个不可逆动作。这些话题不建章节。

## 结构约束

1. **只用 pstack 的词。** 允许与禁止的术语见 [`STYLE.md`](./STYLE.md)，`principle-*` 一律视为允许。
2. **图文并茂。** 每页至少一张图，图放在 [`figures/`](./figures/)；图只解释一个关系，不装饰。图是阅读入口，不是正文的替代。复用 digest 或 FAQ 的共享图时直接链过去，不复制。
3. **每页开头一句话。** 先给这一页的判断，再展开。教程页再加一个"你现在能做什么"。
4. **每节末尾给源码位置。** 路径形如 `skills/<name>/SKILL.md`、`skills/poteto-mode/playbooks/<name>.md`、`agents/<name>.md`、`docs/guide/<n>.md`。
5. **链接与锚点必须解析。** 检查脚本见 [`_digest/tools/check_docs.py`](../_digest/tools/check_docs.py)，把链接、锚点、术语和计数一起验。
6. **不写日期。** 页面只描述当前行为；某个说法随上游变化时改页面，不保留"某日已完成"的记录。
7. **细节分层。** 教程不解释所有字段；字段进手册；例外、精确规则和失败模式进硬核附录。
