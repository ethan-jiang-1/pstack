# 左头深挖：边界解析、权威 Schema、构造式数据建模与并发幂等

> **核心判断**：中间业务代码之所以长成一坨没人敢动的防御性 `if/else`，不是因为需求天然复杂，而是因为脏数据流穿了边界、非法状态被类型允许存在、以及多个执行者暗中写同一块状态。把左头的数据形状焊死，一半中间代码会直接消失。

---

## 一、边界纪律：两把刀切出“薄壳 + 纯核心”

任何跨进系统的外部输入——**LLM 输出 JSON、Tool 返回、HTTP/RPC 载荷、CLI 参数、配置文件、环境变量、IPC/`postMessage`、本地落盘文件、数据库行**——在解析前一律视为 `unknown`（绝不用 `any`）。

遇到任何一段校验、判空或类型缩窄代码，直接拿 `boundary-discipline` 的两把刀裁决：
1. **这份数据此刻正在跨过系统边界吗？** 不是 → 校验冗余，删掉，直接信内部领域类型。
2. **这段业务逻辑能抽成无框架依赖的纯函数，让外层薄壳只管 I/O 与调用吗？** 能 → 立刻抽出。

硬边界细则：
- **`Record<string, unknown>` 必须死在边界解析器里**：一旦跨过边界，进入核心逻辑的只能是具名领域类型，不准把原始传输对象、HTTP Request 或 ORM/框架对象泄进公开接口。
- **区分在线协议（Wire format）与持久化 JSON**：在线协议（Protobuf / JSON-RPC / 外部 API）解析时允许 `ignoreUnknownFields`，避免上游加字段打断旧客户端；持久化 JSON 落盘必须带版本号并包 `try/catch` 做结构化解析迁移。
- **别在深层调用链重复校验**：深层函数里到处写 `if (!user || !user.id) return`，等于公开承认外层边界形同虚设。

---

## 二、权威 Schema 单一事实源：消灭三头漂移

仓库里最常见的自找麻烦，是同时维护三份会彼此漂移的东西：**一份运行时 Schema、一份手抄 Interface、再加一堆逐字段 `if` 手写类型守卫**。只留唯一真相源：

### 1. Schema 优先（推荐）：Schema 拥有形状，类型直接派生
复用仓库已经信任的运行时 Schema 库（如 Zod / Valibot / Pydantic / serde），绝不为单条守卫新拉依赖。

```ts
// 反例：平行接口 + 撒谎型手写守卫（少验一个字段照样编译通过）
type User = { id: string; role: "admin" | "member" };
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data; // 漏了 role！
}

// 正例：权威 Schema 拥有形状，类型与解析器同源派生
const UserSchema = z.object({
  id: z.string().uuid(),
  role: z.enum(["admin", "member"]),
});
type User = z.infer<typeof UserSchema>;

// 不变量边界用 parse；失败属于正常业务分支时用 safeParse
export function parseUser(input: unknown): User {
  return UserSchema.parse(input);
}
```

### 2. 类型先存在时：双向钉死校验器，让编译器抓漏验
如果领域类型由外部契约先行给定，必须给校验器显式标上它所证明的目标类型——删掉 Schema 里任意一个字段直接编译报错：

```ts
type User = { id: string; name: string };
// 删掉 name 字段，编译期立刻报红，杜绝“校验少于类型承诺”
const userSchema: z.ZodType<User> = z.object({ id: z.string(), name: z.string() });
```

### 3. 已有 `.proto` / OpenAPI / GraphQL / DB Migration 时：派生而非重写
直接从生成类型用 `Pick` / `Omit` / `Parameters` / `ReturnType` / `Awaited` / `typeof` 派生视图类型，禁止手抄一份长得差不多的平行 `Summary` 接口。

---

## 三、构造式建模、品牌原语与“最简全函数”防过度设计

与其用注释祈祷调用方遵守约束，或把运行期守卫复制到十个函数里，不如**从零件上让非法值根本构造不出来**：

| 烂形状（靠注释/运行期 `if` 祈祷） | 构造式好形状（非法状态不可表示） | 为什么消灭了中间 `How` |
|---|---|---|
| `{ loading: boolean; diff?: GitDiff; error?: string }` | `{ kind: "loading" } \| { kind: "ready"; diff: GitDiff } \| { kind: "error"; error: string }` | 彻底消灭“既 `loading` 又有 `error`”等 5 种矛盾组合 |
| `function pickWinner(xs: string[])`（每个函数里都写 `if (!xs.length) throw`） | `type NonEmpty<T> = [T, ...T[]]` + 边界用 `isNonEmpty` 一次收窄 | 非空事实随类型向下传递，内部零判空 |
| `{ start: Date; end: Date } // start <= end` | `{ start: Date; durationMs: number }` + 派生 `rangeEnd()` | 负区间无法构造，不需要注释祈祷 |
| 注释写“数组长度必为偶数” | `type Pairs<T> = [T, T][]` + 读视图 `pairs.flat()` | 奇数长度直接编译失败 |
| `focus(agentId: string, runId: string)`（传反仍能编译） | `type AgentId = string & { readonly __brand: "AgentId" }` | 同原语不同语义传反即报错 |

### 品牌原语与收窄层级硬规则
- **品牌只能由真实校验守卫颁发，严禁 `as` 铸造**：`function isAgentId(x: string): x is AgentId { return isUUID(x); }`；一个撒谎的类型守卫比 `as` 更毒，因为它披着“已验证”的名字把 Bug 藏起来。
- **收窄层级（从优到劣）**：`1. 可辨识联合 switch（配 inline const _exhaustive: never = x;）` > `2. in 运算符` > `3. typeof / instanceof` > `4. 真实校验型自定义守卫（isX / hasX）` > `5. as（仅限已校验之后）`。校验字面量对象结构用 `satisfies` 而非 `as`，保留字面量类型不拓宽。
- **遇到旧代码里的 `as` 怎么清**：先诊断为何编译器推不出——缺判别字（改可辨识联合）、源类型过宽如 `Record<string, unknown>`（先收窄）、未解析外部边界（补权威 Schema）、或确属不可表达（改品牌类型或 `satisfies`）。

### 最简全函数刹车（严防“类型体操走火入魔”）
- **只要所有操作在宽松类型上都是全函数，就别强行收紧**：`sum(xs: number[])` 对 `[]` 返回 `0` 完全合法，保持 `number[]`。
- **只有当宽松类型逼你写 `!`、`arr[0] as T` 或“不可能走到这里”的 `throw` 时，才收紧输入（`NonEmpty<T>`）或放宽返回（`T \| undefined`）**。
- **不要条件反射给每个数字加品牌**：`durationMs` 保持普通 `number`，只有当别的裸数字真可能错传到这个位置时才加品牌。
- **保留局部清晰的无聊代码**：形状局部、简单、几乎不会增长时，不强上状态机或复杂抽象——任何**只增加间接层、却没删掉分支或非法状态**的抽象都直接毙掉。

---

## 四、用领域数据结构替换过程分支，动手前画两套互斥形状

看到下面哪种过程代码症状，直接替换为对应的数据结构：

| 中间 `How` 的坏味道 | 换成什么数据结构 |
|---|---|
| 两个以上必须同步更新的布尔/阶段旗标 | **显式状态机**（合法迁移表，拒绝非法跳转） |
| 跨多个文件重复出现的同类 `if/else` 或 `switch` | **可辨识联合 + 穷尽检查**，或 **声明式 Map / 注册表** |
| 随处直接改字段的零散状态突变 | **纯 Reducer（`(state, event) => nextState`）** |
| 超过 2–3 个易混淆的顺序位置参数 | **具名对象参数**（热路径如每帧渲染、词法/语法解析器除外） |
| 反复线性扫描或手工维护派生一致性 | **匹配主访问模式的索引、队列或规范化集合** |

**跨边界动刀前的 `architect` 双形状测试**：先追清所有受影响系统，再强迫自己画出**两套真正互斥的数据/模块形状**（绝不拿真方案配稻草人），只按三条硬尺二选一：
1. **每份状态是否只有唯一归属者？**
2. **每件事是否只有唯一受支持的做法？**
3. **调用方需要知道的信息是不是最少？**

如果某个区域的绕路补丁反复出现，停下局部修补，按双形状从第一性原理重切数据边界。

---

## 五、广义左头契约：并发隔离、幂等收敛与状态机形式化

当系统里有并发 Agent、异步任务或可崩溃重启的流程时，数据形状不只包括内存类型，还包括**持久化与并发写入的形状**：

1. **共享写先问一句再决定隔离还是加锁**：在让两个执行者（进程/子代理/线程）共享任何状态前，先问——**“如果另一个执行者此刻并发改了它，会发生什么？”** 只要答案不是“毫无影响”，默认按执行者拆开写入目标（独立文件、独立 key 前缀、独立分支、独立 `git worktree`），读时汇聚；只在“单一共享写者”是真实业务不变量时才上锁、单写者或 CAS。两个并发 worker 各自改同一个 `state.json` 里的不同字段，依然是共享可变状态。
2. **幂等收敛（任意崩溃点重跑结果一致）**：
   - 每一步变更必须由**当前真实存在的状态**与目标状态的差量推导，严禁依赖“上一轮本来想做什么”。
   - 任何可能残留的产物（锁文件、临时文件、半写入记录、已认领任务）必须携带**在任意崩溃点都成立的过期证据**，让下一次运行能客观识别并接管/回收。
   - 落盘写新文件永远走**写临时路径 → 原子重命名到位**；自检问题：“跑两遍会怎样？上一轮在任意一行崩溃会怎样？”只要结果取决于残留物，就补对账收敛步。
3. **并发交错与重试乱序超过人脑推演时**：直接用 TLA+ / `statechart` 把状态与操作写成 `INVARIANT` 规约跑全状态检查——**绝不削弱 `INVARIANT` 来凑通过**，并把最短反例逐动作回放到真实代码里复现。

---

## 六、动态语言 / 多语言等价落点

核心原则与语言无关，切到非 TypeScript 仓时按同一套纪律落位：
- **Python**：边界用 Pydantic `BaseModel`（`model_validate`）或 `msgspec` 唯一解析，内部用 `@dataclass(frozen=True)` + `Literal` 可辨识联合 + `NewType` 品牌原语 + `assert_never`（配合 `pyright` / `mypy --strict` 穷尽检查），核心变换保持无框架纯函数。
- **Go / Rust**：Rust 原生用 `enum` + `match` 穷尽 + newtype 结构体 + `serde` 边界解析；Go 用接口/封装构造函数守住不变量，边界 `json.Decoder` / protobuf 唯一解码成领域结构体，杜绝 `map[string]any` 流穿内部。

---

## 七、渐进深挖指针（上游源码）

- **要看 TS 全部 16 条规则与完整正反代码示例** → [`typescript-best-practices/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/SKILL.md) · [`typescript-best-practices/references/patterns.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/references/patterns.md)
- **要核对四项左头核心原则原话（领域建模 / 边界纪律 / 类型纪律 / 底座先行）** → [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md) · [`boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`type-system-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md) · [`foundational-thinking`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-foundational-thinking/SKILL.md)
- **要核对双形状架构、并发拆写、幂等收敛与状态机形式验证细则** → [`architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md) · [`separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) · [`make-operations-idempotent`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md) · [`statechart`](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md)
