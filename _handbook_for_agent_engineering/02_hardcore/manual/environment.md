# 6 环境、反散文与复利：约束升维、`no-prose` 盲测消融与团队落地

> 硬核手册 · 第 6 章 ｜ 上一章：[第 5 章：对抗与形式验证](./review.md) ｜ 下一章：[第 7 章：定位、争议与边界](./positioning.md) ｜ 入门对应：[教程 09（把经验写回环境）](../../01_getting_started/tutorial/09-learn.md)

> **一句话：** 假定每个贡献者都是只看当前文件的短视 Agent——同一错误出现两次就升维进架构/类型/lint/测试；把 Agent 文档当负债而非资产，用 `no-prose` 盲测消融砍掉一切跑不赢门槛的散文。

![反熵增环境工程：约束升维与盲测消融](./figures/constraint-ablation.svg)

> **读图判断：** 大多数仓库只加规矩不删废话；pstack 左手砌金字塔升维约束，右手拿三臂盲测刀砍散文。

## 背后的判断

大多数团队在引入 Coding Agent 后，都会掉进同一个“散文膨胀陷阱”：Agent 犯一次错，就在 `AGENTS.md` 或 `.cursor/rules/` 里加三条注意事项；三个月后规则文件膨胀到几千行，Agent 既读不完也经常跳过，老错误依然反复出现。

pstack 给出了全仓库最锋利的一条仓库设计公理（[`skills/correct/SKILL.md`](../../../skills/correct/SKILL.md)）：

> *“Assume every contributor is an agent that sees only the files it opened, copies the nearest example, and takes the shortest path that compiles. Design the repo so a change that looks right from one file is right for the whole repo.”*

从这条公理出发，环境建设必须双向发力：**一方面用 `correct` 把重复错误不断往高强制层升维；另一方面用 `no-prose` + `eval` 把失去价值的散文与 skill 毫不留情地消融删掉。**

## 6.1 `correct`：同一错误出现两次，在最高可行层封死

[`correct`](../../../skills/correct/SKILL.md) 扫描近期 commit、revert、review 评论、指令文件和解释 workaround 的注释，把出现两次以上的失误归为错误类，按强制力从高到低修复：

1. **架构（最高效）：** 每份状态单一 owner、每件事一条受支持的路；隐藏内部实现让错误 import 直接失败；用单一真相源替换手工同步列表；**删掉旧路和 Agent 会顺手照抄的死代码**。
2. **类型，再加 Lint / CI：** 让非法状态在编译期根本写不出来；写不出来还不够，就加 lint/CI 检查，**报错信息里直接写明应该改用哪个文件、类型或函数**（存量多时先只拦截新增）。
3. **行为测试：** 行为坏了必红、仅改内部不红；修掉或删掉那些实现一改就红或行为坏了仍绿的假测试。
4. **文档 / Agent 规则（最末兜底）：** 只写无法机械编码的判断类教训——因为 Agent 跳过文档时不会有任何东西报错。

三条收口纪律：① 每条新检查必须在真实历史错误上失败过；② 例外必须标在出错行上并附原因、到期日与人批准；③ 在指令文件里维护一张“规则 ↔ 强制执行手段”对照表，**一旦某类错误在结构上不可能再发生，立刻删掉那条文字规则**。

源码：[`skills/correct/SKILL.md`](../../../skills/correct/SKILL.md)；[`skills/principle-encode-lessons-in-structure/SKILL.md`](../../../skills/principle-encode-lessons-in-structure/SKILL.md)。

## 6.2 `no-prose` 与 `eval`：把提示词当负债，用盲测消融删文档

[`no-prose`](../../../skills/no-prose/SKILL.md) 是 pstack 最反常识、也最硬核的减法工程——它把“文档/规则到底有没有用”从主观拍脑袋变成了严谨的对照实验：

1. **逐条盘点与清零：** 盘点 `AGENTS.md`、`CLAUDE.md`、`.cursor/rules/**`、`.cursor/skills/**` 与架构文档的字节数，**按单条断言而非整文件分类**为“重述代码/类型”、“可机械强制”与“不可归约判断”。删掉重述代码的废话，把可强制条款转成类型/lint/测试并**彻底删掉对应的散文（绝不与检查并存）**；同时保护未实测代码的安全/运维红线不被误删。
2. **预注册剪枝门槛 + 三组隔离对照：** 若仍有散文幸存，挑 1–2 个代表性真实任务，**先预注册淘汰线**（例如：大文本组的中位数未领先小文本组 ≥ 2 分或出现任一探针回归即删除），在仅文本不同的干净 commit 上各跑 3 次独立重复：
   - **Condition A：** 全量现有规则与 skills；
   - **Condition B：** 仅保留领域规则；
   - **Condition C：** 极简根指令（零 skill、零额外文档）。
3. **反污染盲评纪律（[`playbooks/eval.md`](../../../skills/poteto-mode/playbooks/eval.md)）：**
   - 候选者可见的任何路径、文件名和 prompt 里**严禁出现 `eval`、`test`、`judge`、`experiment`、`rubric`、`score`、`compare`、`benchmark`、`candidate`、`arena`**（防止模型察觉自己在考试而刷分）；
   - 严禁诱导自报“你用了哪些 skill/principle”，完全从产出代码形状和原始 transcript 判定；
   - 读原始 transcript 核查：文档到底是被**真正打开**了，还是只是躺在系统提示里？对照组有没有偷看兄弟分支或 git 历史？统计时先报全量 **intention-to-treat** 结果；
   - 剥离分支名、SHA 和笔记后，先跑确定性探针，再由**异厂商盲评 judge**评分；两两比较必须**互换 A/B 顺序跑两遍**（顺序翻转即算平局）消位置偏置，并核查胜者是不是仅仅因为写得更长（啰嗦偏置）。
4. **按预设门槛铁面删文：** 未达线的文档、规则或 skill 直接删除，绝不用“感觉还有用”合理化保留；跨重复出现的失误继续转回测试/类型/lint。

外部作者 Desty 读完 90 个上游 commit 也印证了同一趋势：随新模型变强，pstack 不断删除“怎么做”的可推导步骤，只一字不动地保留“谁裁判、对哪份代码生效”的不可推导约束（见 [共鸣与分歧](../../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-5能删的删掉能变成检查的变成检查)）。

源码：[`skills/no-prose/SKILL.md`](../../../skills/no-prose/SKILL.md)；[`skills/poteto-mode/playbooks/eval.md`](../../../skills/poteto-mode/playbooks/eval.md)。

## 6.3 `reflect` 与 `automate-me`：沉淀真正长寿的经验，造自己的刀

- **[`reflect`](../../../skills/reflect/SKILL.md)（会话级复盘）：** 读整段 transcript 挖五类信号（用户纠正、摸索出的命令与怪癖、本可自取的上下文、跳过或未实跑的检查、应触发未触发的 skill）。**只有同时满足三个条件才进 skill**：六个月后仍成立、会改变未来 Agent 行为、能落到本次用过的某个 skill 上。产出分 `Accepted` / `Rejected` / `Backlog`（能用 lint/脚本拦的进 backlog 不写散文），等明确批准才改本地副本，绝不自动开 PR 或 push。
- **[`automate-me`](../../../skills/automate-me/SKILL.md)（个人化入口）：** 扫近期真实会话，只抽离你稳定不同于默认的工作方式，生成 `<your-name>-mode`（底层复用 pstack，不复制全文）。只出现一次或被推翻的习惯算噪声，不固化；一次性复杂工作交给 [`figure-it-out`](../../../skills/figure-it-out/SKILL.md) 用完即弃，绝不为一次性任务造 skill。

源码：[`skills/reflect/SKILL.md`](../../../skills/reflect/SKILL.md)；[`skills/automate-me/SKILL.md`](../../../skills/automate-me/SKILL.md)；[`skills/figure-it-out/SKILL.md`](../../../skills/figure-it-out/SKILL.md)。

## 6.4 团队落地：先统一基建，克制试点

团队采用不要一上来全员铺开 60 个 skill，先统一三层骨架：

| 层 | 放什么 | 谁维护 |
|---|---|---|
| skill 来源 | 统一 plugin 或仓库快照版本 | 指定 1 名 owner |
| 团队硬约束 | `worker.md` 与共享 skill（验证门槛、禁改路径） | owner + PR review |
| 验收与验证基建 | `verify-<app>`、feature map、非作者 verdict 口径 | 团队共同约定 |

模型偏好（`setup-pstack`）留在个人本地不提交。试点只从前两级起步：**只读 Investigation → 单 Bug fix**；验收试点不看“装了多少 skill”，看**返工次数、review 轮次、非作者 verdict 覆盖率**。

## 6.5 正面继承与反面躲避

- **正面继承 ✓：** 把 `correct` 的“短视 Agent 仓库设计公理”贴在团队工程规范首页；定期用 `no-prose` 清理不断膨胀的 `AGENTS.md` / rules，对存疑规则真跑盲测消融；把“每个厨师有自己的刀”落到实处——只沉淀自己踩过两次的坑。
- **反面躲避 ⚠：**
  1. **减法依赖“模型只进不退”：** 删掉可推导脚手架后，一旦团队切到更弱/更便宜的模型，或者某版模型局部退化，没有自动兜底。
  2. **盲测消融本身很贵：** 3 组 × 3 次重复 + 异厂商盲评需要大量 token，只适合用来裁撤长期常驻的高成本根规则或核心 skill，别拿它测一条两行说明。
  3. **团队共享 skill 无人维护即腐烂：** 没有指定 owner 和定期 `maintain-verification-skill`，文档和验证脚本会迅速过时反噬。

## 代价与边界

### 它不解决什么

- **不是所有错都能编码。** 一次性判断、会漂移的临时细节（SHA/版本号/计数）、产品取舍都不该写进规则。
- **没有细粒度依赖锁定。** 混装多来源 skill 时无法声明版本组合。
- **修改 skill 不会热更新进行中的会话。** 改动只对后续新触发的任务生效。

## 源码

- [`skills/correct/SKILL.md`](../../../skills/correct/SKILL.md)
- [`skills/no-prose/SKILL.md`](../../../skills/no-prose/SKILL.md)、[`skills/poteto-mode/playbooks/eval.md`](../../../skills/poteto-mode/playbooks/eval.md)
- [`skills/reflect/SKILL.md`](../../../skills/reflect/SKILL.md)、[`skills/automate-me/SKILL.md`](../../../skills/automate-me/SKILL.md)
- [`skills/principle-encode-lessons-in-structure/SKILL.md`](../../../skills/principle-encode-lessons-in-structure/SKILL.md)
- [`skills/poteto-mode/worker.md`](../../../skills/poteto-mode/worker.md)
- 延伸对照：[共鸣与分歧](../../../_digested/06_comparisons-and-critiques/corroboration.md#赌注-5能删的删掉能变成检查的变成检查)
