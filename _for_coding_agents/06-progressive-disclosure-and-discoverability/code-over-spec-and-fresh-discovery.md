# 反重型 Spec、冷启动短路径与“冷读活地图”

> **核心判断**：Poteto 确实不支持把写代码前的大段 Markdown Spec 当成默认流程（*"personally, i don't believe in planning. the best spec is code"*），但她的真实用意**绝不是把 Fresh Agent 扔进黑盒里让它盲猜代码**。她砍掉的是**会漂移、惹来假想评审的纸面 Spec 层**，换上的是**探索用原型定案 + 动码前四条冷启动短路径 + 专为冷读 Agent 维护的活地图**。

---

## 一、源码级校准：Poteto 到底反对什么、又保留了什么？

| 常见误读 | 上游真实立场（逐条有源码出处） | 落到外部业务仓的动作 |
|---|---|---|
| “她完全不要计划、不要文档，让 Fresh Agent 自己 grep 就完事了” | **错。** `docs/guide/03-understand.md` 明文警告：*“别因为觉得 Agent 反正会读代码就跳过理解步骤；没追踪清心智模型的 Agent 会在第一个看似合理的地方打表面补丁。”* | 改陌生子系统前，先跑只读探索建清心智模型，再动第一行修改。 |
| “她反对所有文档和计划” | **不准确。** 她反对的是**代码之前、脱离运行的重型 Spec 官僚主义**，以及**拿对抗评审去审空泛纸面计划**（评审员只会发明现实里不发生的风险）。 | 探索分叉走一次性 **`prototype`**（定完扔掉）；共享包/公共 API **先写面向调用方的 README 或教程**作为实现自检标靶。 |
| “那大跨度多 PR 任务怎么协同？” | `playbooks/multi-phase-plan.md` 存在，但刻意**不是默认入口**：1–2 文件明显改动直接跳过；必须等**设计收敛后**再写，内容是逐 PR 带真实运行面/性能校验盒的执行清单；多天项目可临时提交进仓库让其他 Agent 看见进度，**合完即删**（*“Delete it when the work lands.”*）。 | 计划是**后置、临时、可验证的执行清单**，绝不留成常驻腐烂的平行 Spec 文档。 |
| “写 Spec 至少能对齐需求吧？” | pstack 明确不覆盖长期 Spec 生命周期与合规追溯；面对模糊/噪声需求，它用更便宜的前置对齐动作替代写厚 Spec：**`/in-your-own-words`**（先复述目标防误读）、**`/reframe`**（先找准领域行话与邻域边界）、**`/sharpen`**（拉深不扩范围）。 | 需求发虚先做一轮复述与重框定；真有跨团队合规追溯诉求时，外挂受控 Spec 仓并清醒承担维护账。 |

---

## 二、Fresh Agent 进仓零猜测：四条冷启动短路径

Fresh Agent 零记忆进仓最容易踩的坑，是**拿一种手段去查所有事实**（例如试图光读代码猜出历史动机，或只翻自己聊天记录漏掉线上报错与 revert）。pstack 把“进仓前找全所需信息”拆成四条不重叠、极短的专用通道：

| Fresh Agent 要搞清什么 | 唯一短路径（pstack 原语） | 为什么能秒停瞎猜（防呆护栏） |
|---|---|---|
| **1. 现在代码怎么跑？新代码该放哪一层、归哪个包管？** | **`/how`**（派 1 个只读 subagent 单遍追踪架构与运行流） | 直接面向“高级工程师冷启动上手”写心智模型，专答 mechanics 与 **placement / ownership / layering**，原始扫描隔离在只读子代理内不污染主线程。 |
| **2. 为什么当年写成这样？这个阈值或绕路还成立吗？** | **`/why`**（只读历史记录，不靠代码猜） | 硬性规定**从 `git log`、提交信息与 PR 讨论作答**；引作者原话、把推断明标为推断、记录没写就直说没写——彻底杜绝 Agent 看代码编故事。 |
| **3. 之前做到哪了？历史上踩过什么反复发作的坑？** | **`/recall`**（双记录并行召回）+ **`session-pickup`**（单分支接力） | `recall` 并行扫**本地近期会话**（按真实修改时间 `ls -t` 排序，绝不按 UUID 乱扫，仅限当前工作区）+ **共享记录**（git revert、issue tracker、线上错误追踪与长文档，长 Bug 尾巴全在共享记录里），再拿活体 `git`/`gh` 核真；接单条已有分支走 `session-pickup`，把前任轨迹当权威输入不重做已完成工作，仅在真产物上核验宣称的“已完成”。 |
| **4. 用户到底要解决什么？我有没有被猜测带偏？** | **`/in-your-own-words`** + 派活先留 **`what you already know`**（症状/复现/日志），**藏起猜测原因** | 在写第一行代码前暴露误读（只花 1 轮消息而非 1 次错修）；把已知症状与日志给全能省掉半小时盲搜，但提前说出猜测会把搜索锁死在错方向。 |

---

## 三、只为“代码自身说不清的事”写冷读活地图（且自带防腐闭环）

代码能回答“逻辑怎么写”，但单靠读代码，Fresh Agent 很难在几秒内搞清两件事：**① 怎么把真实应用冷启动到可用态并像用户一样驱动它；② 哪些关键不变量受形式验证保护、模型跟代码有没有脱节**。pstack 对这两类知识给出极硬的“冷读地图契约”：

### 1. 真表面运行活地图：`verify-<app>/SKILL.md` + `features/README.md`
`create-verification-skill` 开篇定调：**“这份文件是写给下一个 Agent、不是写给人类看的——它会在任务中途被一个从未见过本应用的 Agent 冷读。”**

- **盘问代码仓而非盘问人类**：先直接从 `package.json`、`Makefile`、路由、现有测试脚手架抽清 **Surface / Run / Drive / Observe / Isolate** 五项，只问代码里观察不到的东西；若当前 checkout 本身起不来，先修好底座绝不基于坏环境写假指南。
- **主入口固定 6 节、零占位符**：
  1. `Launch`：从空数据目录冷启动到**可用态**（含 migration 与 seed，不是“进程响了”）的精确命令与清理方式；
  2. `Doctor`：1 条只读健康检查（进程、版本、端口归属、鉴权），遇异常先跑它；
  3. `Drive`：本仓真实命令与稳定句柄（ARIA label / `data-*` / 路由 / 提示词），禁坐标与 Tab 顺序；
  4. `Evidence`：同时抓动作、结果态与持久化副作用，明写 dry-run 到底跳过了什么；
  5. `Cleanup`：只杀本轮拉起的进程与临时态，**绝不删证据目录**；
  6. `Helpers`：附带脚本必须直接可执行且在正文给出调用方式，**让读者逆向推敲用法的脚本不算 helper**。
- **特征地图（`features/README.md` + 每特性 1 文件）固定 4 节**：
  - `Sub-features` · `How to get to it (user POV)` · `Driving it with <harness>`（以 `Preconditions:` 开头，逐条配精确命令与可观测结果）· `Gotchas`（seed 缺前置直接失败并记入此处，**绝不削弱验证路径凑绿**）。
  - 严禁塞入内部实现细节，只留用户路径、稳定句柄、前置态、命令与证据。
- **强制防腐闭环（`maintain-verification-skill`）**：
  - 源码直言：**“应用一改，特征地图立刻开始腐烂。”**
  - 维护 Pass 严格三步：① **Index hygiene**（读 `features/README.md` 并 glob 兄弟文件，立刻清理漏列、多余、重复与死链）；② **并行源码波**（每特性 1 个只读 subagent 对照源码标漂移与引用）；③ **必须实跑一轮真应用**，明确区隔 `doc drift`（只修地图目录）、`harness gap`（修脚本重跑）与 `product gap`（绝不靠改文档掩盖线上 Bug），只产出 `clean / changed / blocked` 三态之一。

### 2. 形式验证边界地图：覆盖清单 + 上次同步 commit SHA
`create-formal-verification-skill` 同样明确要求写给“任务中途冷读的下一个 Agent”：
- 必须用本仓真实路径与符号名写清：**覆盖了哪些文件与函数**、**上次确认模型与代码一致的 commit SHA**、**一条便宜可重跑的命令**、以及**如何区分代码真 Bug 与模型漂移**。
- 下一个 Fresh Agent 进来改代码，拿 `git diff <sync-sha>..HEAD` 对照覆盖清单，1 秒就知道自己的改动有没有踩进高危不变量区，无需通读全仓文档。

---

## 四、一张决策表：什么时候不用写 Spec，什么时候必须留活地图？

| 信息类型 | 该放哪（最短路径） | 怎么防过时 |
|---|---|---|
| 模块逻辑、类型契约、非法态防线 | 直接放进**代码、强类型与报错直指替代路径的 Lint** | 编译器与 CI 每轮自证，零文档维护成本 |
| 探索期未决架构/交互分叉 | 一次性 scratch **`prototype`**（定完扔掉） | 丢弃即零负债 |
| 共享包/对外 API 公开用法 | 先写面向调用方的 **README / 教程**，倒推实现 | 以真实用法驱动实现与示例测试 |
| 历史决策原因与阈值由来 | **`git` 提交记录与 PR 讨论**，按需用 `/why` 读 | 原生随代码演进，不抄第二份 |
| 跨多 PR / 多日施工协同 | 设计定型后写 **`multi-phase-plan`** 清单 | **合完立刻删除** |
| 冷启动应用、真表面驱动与形式验证边界 | **`verify-<app>` + `feature map`** / 形式验证同步 SHA | `maintain-verification-skill` 定期源码+实跑校准；同步 SHA 自动标漂移 |

---

## 五、渐进深挖指针（上游源码）

- **要核对“无规划 skill / 用代码规划 / 合完删计划”与理解前置警告原话** → [`README.md`](https://github.com/cursor/plugins/blob/main/pstack/README.md) · [`docs/guide/03-understand.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/03-understand.md) · [`docs/guide/04-design.md`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md) · [`playbooks/multi-phase-plan.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) · [`prompting.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md)
- **要拿 Fresh Agent 四条冷启动短路径原条款** → [`how`](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md) · [`why`](https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md) · [`recall`](https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md) · [`playbooks/session-pickup.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/session-pickup.md) · [`in-your-own-words`](https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md)
- **要拿冷读活地图完整契约（含 `feature map` 范例与维护循环）** → [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`feature-map-example/README.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/references/feature-map-example/README.md) · [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) · [`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-formal-verification-skill/SKILL.md)
