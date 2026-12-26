# 抽象度、层级深度与目录结构边界（30 秒溯源尺）

> **核心判断**：先说实话——pstack **刻意不规定**业务代码仓必须长成某种固定目录树模板（例如 `src/domain/application/infra` 要分几层、单目录放几个文件）。但对直接决定 Fresh Agent 探索跳数的**抽象深度、间接层数量、模块封装边界与 Harness 目录扁平度**，它有一套极其锋利的量化硬尺。

---

## 一、先划清源码边界：pstack 管什么、刻意不管什么

| 维度 | pstack 明确规定且极锋利的硬尺 | pstack 刻意不规定的（不要替它脑补） |
|---|---|---|
| **抽象度与代码层数** | **30 秒溯源测试**（`minimize-reader-load`）、折叠单调用方 wrapper 与透传层、绝不信任不删分支/非法态的抽象（`model-the-domain`）、偏向删除与最小 diff（`laziness-protocol`） | 固定的面向对象分层套路、单函数行数教条、泛化的“最佳实践分层图” |
| **模块边界与导出封装** | 三尺择形（唯一 owner / 唯一受支持做法 / 调用方需知最少，`architect`）、**隐藏内部模块让错误 import 直接编译报错**（`correct`）、一波迁清删旧 API 绝不留毒饵例子 | 通用业务仓的文件夹命名树（改由 `/how` 结合真实仓回答“这代码该放哪一层、归哪个包”） |
| **Harness / 活地图目录形态** | 从 `pstack` 自身物理结构与 `maintain-verification-skill` 实证可见：**一级扁平索引 + 最多一层按需子目录 + 严密索引卫生 + 工具包与用户配置目录隔离 + 并发写按目录隔离** | 强行按领域再套 3–4 层分类子目录，或在文档里手工抄录全仓目录树 |

---

## 二、抽象深度与跳数控制：30 秒溯源尺（`minimize-reader-load`）

Fresh Agent 进仓慢、爱猜错，头号凶手往往不是代码总量，而是**阅读负担（Reader Load）**。pstack 把它拆成两条彼此独立的轴：

1. **层数轴**：从“提出问题”到“找到真实答案”之间，必须穿过多少层转发、适配器与中间抽象；
2. **状态轴**：为了看懂眼前这 20 行代码，读者脑中必须同时挂着多少隐蔽状态或跨文件可变状态。

**唯一验收测试（30 秒测试）**：
> **“一个新读者（或 Fresh Agent）能不能在 30 秒内答出两个问题：‘X 从哪来？’和‘什么能改变 X？’如果不能，就立刻砍层或砍状态。”**

四条直接落刀动作：
- **折叠只做转发的空心层**：只有一个调用方的 wrapper、没有第二个实现的 adapter、纯透传（pass-through）方法——**直接内联删掉**。
- **逐级收缩可变状态作用域**：`返回值 > 局部变量 > 对象字段 > 模块状态 > 全局状态`；凡能通过计算派生的字段，绝不靠手工双写同步。
- **不变量在边界声明一次就够**：不要把同一条校验或假设复制到下游每个消费者里，既增加层数又制造漂移。
- **重构的终极否决尺（`playbooks/refactoring.md`）**：一次重构做完，如果 diff **没有在某处实打实降低阅读负担**，直接回滚——把直白的代码拆成四层“架构更优雅”的文件属于失败重构。

---

## 三、反多余抽象四把刀（让 Fresh Agent 一眼看懂、一改就对）

1. **反伪抽象判据（`model-the-domain`）**：
   - 合法抽象只做一件事——**用数据结构（状态机、可辨识联合、表/注册表、纯 Reducer）删掉散落分支或让非法状态写不出来**。
   - 凡是**只增加间接跳数、却没删掉任何分支或非法状态**的抽象，一律不可信；如果眼前逻辑形状清晰、局部、不太会增长，**就留着无聊的平直代码（boring code）**。
2. **决策收拢 + 删空壳中转（`laziness-protocol` + `subtract-before-you-add`）**：
   - 别把同一个判断散落在四五个文件里——收拢到单一真相源，往下只传一个简单布尔/枚举结果；永远先删死代码、多余校验和单调用 wrapper，再在更薄的底座上加新逻辑。
   - **文档与参考层同样适用**：*“When a reference has no novel content, delete it rather than leaving a stub.”*（如果一份参考文件没有新增硬货，立刻删掉，绝不留一个让 Fresh Agent 白跳一跳的空壳中转页。）
3. **单文件局部正确 + 物理隐藏内部实现（`correct` + `architect`）**：
   - **短视 Agent 布局公理**：假设 Fresh Agent 只看打开的两三个文件并照抄最近例子。把目录和模块设计成——**从单文件看过去最顺手的改法，对全仓就是唯一合法改法**。
   - **用导出边界代替目录说明书**：不要在 `AGENTS.md` 里写“禁止跨层 import `internal/`”；通过 package `exports` / barrel / 语言可见性把内部模块物理藏起来，让错误 import **直接编译报错**，并且报错或 Lint 直接点名该改用哪个公开文件、类型或函数。
4. **一波删旧 API 与死代码（`migrate-callers-then-delete-legacy-apis`）**：
   - 仓库里并存的新旧两套内部接口，对 Fresh Agent 就是高浓度毒饵——搜索命中旧接口的概率往往和旧调用方数量成正比。新内部 API 落地，同一波迁清全部调用方并立刻删除旧实现、旧兼容壳与旧内部测试。

---

## 四、Harness 与活地图目录的扁平两层范式（从 pstack 源码实证提炼）

虽然 pstack 不管业务代码的文件夹命名，但它**自己**作为给 Agent 读的目录树（60 个 skill、22 份 playbook、本地 `verify-<app>` 活地图与自动化包）呈现出一套极其一致、专治探索迷路的物理结构：

1. **一级扁平命名，拒绝按分类深套娃**：
   - 所有 60 个 skill 全部平铺在 `skills/<kebab-name>/SKILL.md`，哪怕有 24 条 `principle-*` 也用统一前缀平铺而非再套一层 `skills/principles/core/.../`。直接收益：任何兄弟文件互相引用永远只有固定一跳 `../<name>/SKILL.md`，零层级猜测。
2. **按需深料最多下沉一层子目录**：
   - 主入口文件保持极简，重型细节最多下沉一层固定命名的子目录：`references/`（范例与分诊表）、`playbooks/`（分支步骤）、`scripts/`（可执行工具）、`features/`（用户视角特征地图）。绝不建四五层深目录，让 Fresh Agent 最多两跳（索引 → 叶子）拿到全部答案。
3. **索引卫生胜过人工维护全仓目录树**：
   - `no-prose` 禁止把容易腐化的全仓目录树抄进 `AGENTS.md`（需要时让 Agent 现查，或按 `technical-writing` 要求给再生命令）；
   - 但对**显式导航索引**（如 `features/README.md`），`maintain-verification-skill` 第 1 步专门做 **Index hygiene**：读索引并 glob 同目录兄弟文件，补漏、删死链、去重，确保“索引列出的 = 目录里真实存在的”。
4. **“官方工具包 vs 用户配置”与“并发写入”按目录物理切开**：
   - 共享/可升级包与用户自有配置、特征地图物理分目录存放（如 `benny` 把包放在 `.cursor/automations/benny/`、用户配置和地图放 `.cursor/benny/`），更新包不覆盖自定义配置，Agent 也不会把模板当成线上真配置；
   - 并发 Agent 默认按执行者分目录或独立 `git worktree` 写入（绝不共用同一工作树或同写一个 `state.json`），读时汇聚。

---

## 五、渐进深挖指针（上游源码）

- **要核对 30 秒溯源测试、折叠单调用方 wrapper 与重构 reader-load 否决尺原话** → [`minimize-reader-load`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md) · [`playbooks/refactoring.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md)
- **要核对反多余抽象、删空壳 stub 与三尺择模块形状原话** → [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`laziness-protocol`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md) · [`subtract-before-you-add`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md) · [`architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md)
- **要核对隐藏内部模块防错 import、一波删旧 API、归属定位 `/how` 与目录隔离原话** → [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · [`how`](https://github.com/cursor/plugins/blob/main/pstack/skills/how/SKILL.md) · [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) · [`automations/benny/FOR_AGENTS.md`](https://github.com/cursor/plugins/blob/main/pstack/automations/benny/FOR_AGENTS.md)
