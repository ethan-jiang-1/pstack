# pstack 手册：结构

> 目标不是写一本独立方法书，而是把 pstack 自己的概念讲清楚。没有 pstack 出处的章节不建；没有 pstack 对应物的名字不发明。写作约束见 [`STYLE.md`](./STYLE.md)，术语见 [`CONTEXT.md`](./CONTEXT.md)，逐单元源码映射见 [`PROVENANCE.md`](./PROVENANCE.md)。
>
> 本文件描述手册**现在长什么样**，不记录写作过程。哪一页的断言对不上源码，就改那一页，不在这里记进度。

## 教程：12 步

| 步骤 | 讲什么 | 主要源码 |
|---|---|---|
| 00 | prompt 的五项：goal、done check、proof、what you already know、real constraints | `docs/guide/02-poteto-mode.md` |
| 01 | 用 `/poteto-mode` 还是单 skill；AskQuestion 什么时候该问 | `skills/poteto-mode/SKILL.md#Non-negotiables` |
| 02 | mode 匹配 playbook，把步骤逐字复制进 todo，跳过写 `skip` | `skills/poteto-mode/SKILL.md#Playbooks` |
| 03 | 先命名 data shape；可观察结果写在 plan 的 You see 与 Verify | `principle-model-the-domain`、`feature.md` |
| 04 | `architect` Phase B：public surface、`not implemented` 草图、design red flags | `skills/architect/SKILL.md` |
| 05 | `feature` step 3 的 throughput checkpoint；`multi-phase-plan` 的 one PR = one change | `feature.md`、`multi-phase-plan.md` |
| 06 | `tdd` 的红绿回路，以及测试路径不便宜时跳过 | `skills/tdd/SKILL.md` |
| 07 | 用 kickoff 派 subagent；`poteto-agent`、fresh、角色行 | `poteto-mode#Subagents`、`worker.md` |
| 08 | `prove-it-works`；`shipping` 的 verdict、PASS / PASS+NOTES / FAIL、patch-id | `principle-prove-it-works`、`shipping.md` |
| 09 | `interrogate`：scope、frozen intent、rubric + code-quality、四个桶 | `skills/interrogate/SKILL.md` |
| 10 | `shipping` 落地；`babysit` 推到 merge-ready；部署只是 Always pause | `shipping.md`、`babysit.md` |
| 11 | `correct` 与 `reflect`：把重复错误和会话经验写回结构 | `skills/correct/SKILL.md`、`skills/reflect/SKILL.md` |

教程后导航：`tutorial/after-tutorial.md`。

## 手册：7 章

| 章 | 单元 | 主要源码 |
|---|---|---|
| 1 Prompt、mode 与 todo | 1.1 prompt 五项；1.2 mode/playbook/todo/skip；1.3 AskQuestion 分类；1.4 kickoff 与 spec 边界 | `docs/guide/02`、`poteto-mode` |
| 2 Architect、feature 与 multi-phase-plan | 2.1 data shape；2.2 architect Phase B；2.3 feature step 3 + multi-phase plan | `architect`、`feature.md`、`multi-phase-plan.md` |
| 3 Subagent 与 kickoff | 3.1 Subagents 默认值；3.2 kickoff 与 worker.md；3.3 fresh / resume；3.4 多天项目与队列 | `poteto-mode#Subagents`、`worker.md`、`figure-it-out` |
| 4 验证与 verdict | 4.1 tdd；4.2 prove-it-works；4.3 benchmark-checklist；4.4 verdict / patch-id / contiguous run | `tdd`、`prove-it-works`、`benchmark-checklist`、`shipping.md` |
| 5 评审与落地 | 5.1 interrogate；5.2 no-comments；5.3 shipping；5.4 babysit / session pickup / pause safely | `interrogate`、`no-comments`、`shipping.md`、`babysit.md`、`session-pickup.md`、`pause-safely.md` |
| 6 环境 | 6.1 correct；6.2 reflect；6.3 encode-lessons-in-structure + create/maintain-verification-skill | `correct`、`reflect`、`encode-lessons-in-structure`、`create-verification-skill` |
| 7 定位 | 7.1 不写 spec；7.2 单一手动 router；7.3 非作者 verdict；7.4 拥有流程但保留单点；7.5 买什么 / 不买什么 | `README.md#why-are-there-no-planning-skills`、`poteto-mode`、`shipping.md`、`figure-it-out`、`sharpen` |

## 明确不覆盖

pstack 不写 spec，不做发布 / 灰度 / 回滚 / 发布后监控。它停在 verified landing；部署只是 **Always pause** 里的一个不可逆动作。这些话题不建章节。

## 结构约束

这些是手册的硬约束，改页时按它检查，不用进度表：

1. **只用 pstack 的词。** 允许与禁止的术语见 [`STYLE.md`](./STYLE.md)，`principle-*` 一律视为允许。
2. **纯文本，不配图。** 手册不放 SVG 或图片；需要图示时用文字把顺序写清楚，或用表格对照。这是手册的体裁选择：它要能离线读、能打印、能一整段复制进 prompt。图在 digest 的 [`figures/`](../_digest/figures/) 与各 FAQ 条目的 `figures/` 里，需要看图时从那里进。
3. **每章有固定三层。** 章首 `## 背后的判断` 回答「为什么这样设计」，其后紧跟 `### 它不解决什么`（代价与能力边界）与 `### 这一节的外部对照`（外面有没有独立得出同样结论的人）。外部对照那节只写判断与链接，材料本身留在 `_digest/landscape/`。
4. **每节末尾给源码位置。** 路径形如 `skills/<name>/SKILL.md`、`skills/poteto-mode/playbooks/<name>.md`、`agents/<name>.md`、`docs/guide/<n>.md`。
5. **链接与锚点必须解析。** 检查脚本见 [`_digest/tools/check_docs.py`](../_digest/tools/check_docs.py)，把链接、锚点、术语和计数一起验。
6. **不写日期。** 页面只描述当前行为；某个说法随上游变化时改页面，不保留"某日已完成"的记录。
