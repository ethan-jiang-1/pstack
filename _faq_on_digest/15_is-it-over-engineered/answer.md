# 它就是重，但"重"要按任务大小缩放

> [FAQ 首页](../README.md) · [问题原文](./question.md) · [概念与用法](../../_handbook_for_agent_engineering/README.md) · [反面的声音](../../_digest/landscape/critiques.md)

## 直接回答

**不用。改一个错别字不该走这一套。** 重是真的——外部对它的主流评价就是"过度设计"——但它重的地方在于**默认把严谨度拉满**，而 pstack 自己写了按风险缩放。

判断标准只有一条：**这次改动出错以后，你能不能自己发现、能不能撤回来。** 能，就别启动 playbook；不能，就启动。

![先问能不能兜住，再决定要不要启动 playbook](./figures/risk-scale.svg)

## 三份成本，通常只被提到一份

| 成本 | 具体是什么 | 谁会真的痛 |
|---|---|---|
| token | 一次运行会派多个 subagent，模型还分层 | 自己付账的人 |
| 前置基建 | 每个 app 要有能跑的验证路径、有会失败的 lint | 项目还没有这些的人 |
| 注意力 | 24 条判断词汇、23 份流程、九个 brief 字段 | 刚开始用的人 |

第二份最容易被忽略，也最贵：这套东西的效果有很大一部分来自"你的项目已经有能触发失败的东西"。没有的话，你得先建那个东西，那才是真正的前置投入。

源码：[`skills/poteto-mode/SKILL.md#autonomy`](../../skills/poteto-mode/SKILL.md#autonomy)、[`skills/poteto-mode/playbooks/orchestrate.md#verification`](../../skills/poteto-mode/playbooks/orchestrate.md#verification)。

## 什么时候它就是不值

- **改动可逆、影响面一行以内。** 改文案、改注释、改一个常量。
- **你自己就是唯一的读者，也没有人会重跑你的东西。**
- **验证成本高于改动本身。** 为了确认一个错别字去起 dev server，是仪式不是验证。
- **你还在探索阶段，方向没定。** 这时候需要的是快点错，不是审得严。

对应到源码里的写法：`orchestrate` 明确说"整个产物只是重跑一条命令"的 verifier 是仪式；`prove-it-works` 说的是"证据要指向真实产物"，而不是"证据要最多"。

## 什么时候它才值

三个检验，做完再决定，别信任何推荐语：

1. **成本检验。** 挑一件上周做过的小事，按它走一遍，记时间。外部有人做过同类对比（[出处与强度](../../_digest/landscape/critiques.md)）：不用它大约半小时，用它大约一小时，但多抓出了三条 agent 编造的假声明。慢一倍、稳一截——你要判断那一小时买到了什么。
2. **独立性检验。** 你现在手上的验证，是不是"作者自己说测过了"。如果是，它补的正是这个洞。
3. **瓶颈检验。** 你最近的返工是因为**顺序乱**（漏了复现、跳了验证、忘了谁该拍板），还是因为**做错东西**（需求理解错）？前者是它修的，后者它明确不管——它不写 spec。

三个都指向"不值"，那就别用。这套东西的价值完全建立在"你确实需要被审计的严谨度"这个前提上。

## 如果你只想轻一点用

不必全有或全无，按这个顺序减：

1. **先只用一个 playbook。** 不跑 mode，直接说"用 `bug fix`"。顺序还在，router 的固定成本没了。
2. **再减证据层。** 保留"在真实表面跑一次"，去掉独立 verifier——前提是改动可逆。
3. **最后减词汇层。** 24 条 principle 不必读全，被点到再读那一条，见 [03](../03_do-i-need-to-memorize-principles/answer.md)。

反过来，**最不该省的是"谁说了算"**：哪怕是轻量用法，也留一条"这次不是作者自己验收"。那是整套东西里最便宜、收益最高的一件。

源码：[`skills/poteto-mode/playbooks/shipping.md`](../../skills/poteto-mode/playbooks/shipping.md)、[`skills/principle-prove-it-works/SKILL.md`](../../skills/principle-prove-it-works/SKILL.md)。

## 继续阅读

- [反面的声音](../../_digest/landscape/critiques.md)：七条批评，哪些成立、哪些是立场差异
- [同类做法](../../_digest/landscape/alternatives.md)：如果它对你太重，什么样的更合适
- [06：自主边界](../06_how-much-autonomy-is-safe/answer.md)：授权到哪一步
- [当前行为的源码：`autonomy`](../../skills/poteto-mode/SKILL.md#autonomy)
