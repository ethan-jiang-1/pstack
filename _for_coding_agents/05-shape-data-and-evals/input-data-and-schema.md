# 左头深挖：防短视 Agent 投毒、边界 Schema 与构造式数据建模

> **核心判断**：在 Coding Agent 参与开发的仓库里，脏形状、旧 API 与宽松类型不只是“代码不够优雅”——它们是会被下一个失忆 Agent 无限克隆的毒源。先用数据结构把合法与非法在编译期切开，一半中间 `How` 会直接消失。

---

## 一、为什么 Agent 仓必须先焊左头？（三条 pstack 底层铁律）

1. **短视 Agent 投毒公理（`correct` + `migrate-callers-then-delete-legacy-apis`）**：假设每个进仓的贡献者都是失忆的短视 Agent——只看打开的两三个文件、照抄最近的例子、走最短可编译路径。把仓库设计成**只看单个文件看起来对的改法，对整个仓库就真的对**：
   - 把反复出现的错按最高有效层级封死：**架构与数据结构消除 > 类型 / 报错直指替代文件或函数的 Lint > 行为测试 > 文档排最末**。
   - 引入新内部 API 时，**同一波迁清所有调用方并立即删旧入口与死代码**，同时删掉只保护重构前内部细节的旧测试——绝不留“先并存以后再清”的兼容毒饵（仅对外部不可控调用方保留版本化窗口）。
2. **守卫合法性判据（`fix-root-causes`）**：AI 最爱顺手写防御性判空与 `try/catch` 兜底。用一条硬尺立刻判真假——**守卫只在它处理的状态本身合法时才是修法；如果那个状态根本不该存在，加 guard、retry、吞错、clamp 或丢弃状态都是在藏 Bug**，必须追到系统第一次走歪处从源头消除，顺带扫清全仓同类故障模式。
3. **派码前由主控先拍定 `named data shape`（`feature.md` + `architect`）**：放手中间的 `How` 绝不是把模糊需求甩给子代理让它边写边凑结构。跨边界动刀前，主控先追清受影响系统，强迫自己画**两套真正互斥的数据/模块形状**（绝不拿真方案配稻草人），只按三条硬尺择一——① 每份状态唯一归属；② 每件事唯一受支持做法；③ 调用方需要知道的信息最少——把**具名数据形状与组织结构**（状态机 / 表 / 注册表 / 强类型模型）拍死在 scope 里，再交给子代理填实现逻辑。同一区域绕路补丁反复出现时，停手重切数据边界。

---

## 二、边界纪律：两把刀切出“薄壳 + 纯核心”

任何跨进系统的外部输入——**LLM 输出 JSON、Tool 返回、HTTP/RPC 载荷、CLI 参数、配置文件、环境变量、IPC/`postMessage`、本地落盘文件、数据库行**——在解析前一律视为 `unknown`（绝不用 `any`）。

遇到任何一段校验、判空或类型缩窄代码，拿 `boundary-discipline` 两把刀裁决：
1. **这份数据此刻正在跨过系统边界吗？** 不是 → 校验冗余，直接删掉，全信内部领域类型。
2. **这段业务逻辑能抽成无框架依赖的纯函数，让外层薄壳只管 I/O 与编排吗？** 能 → 立刻抽出。

边界硬细则：
- **`Record<string, unknown>` 必须死在边界解析器里**：跨过边界进入核心逻辑的只能是具名领域类型，绝不把传输对象、HTTP Request 或 ORM/框架类型泄到公开接口。
- **在线协议 vs 持久化 JSON**：Wire format（Protobuf / JSON-RPC / 外部 API）解析时开启 `ignoreUnknownFields` 保向前兼容；持久化 JSON 落盘必须带版本号并包 `try/catch` 做显式解析迁移。

---

## 三、权威 Schema 单一事实源：消灭三头漂移

杜绝同时维护会彼此漂移的三套东西（运行时 Schema + 手抄平行 Interface + 逐字段 `if` 手写守卫），复用仓库已有 Schema 库（绝不为单条守卫新拉依赖）：

```ts
// 反例：平行接口 + 撒谎型手写守卫（漏验 role 照样编译通过）
type User = { id: string; role: "admin" | "member" };
function isUser(data: unknown): data is User {
  return typeof data === "object" && data !== null && "id" in data;
}

// 正例 1（Schema 优先）：权威 Schema 拥有形状，类型同源派生
const UserSchema = z.object({ id: z.string().uuid(), role: z.enum(["admin", "member"]) });
type User = z.infer<typeof UserSchema>;
export const parseUser = (input: unknown): User => UserSchema.parse(input); // 预期失败分支用 safeParse

// 正例 2（类型先存在时）：双向钉死校验器，删掉任意字段直接编译报错
type Account = { id: string; name: string };
const accountSchema: z.ZodType<Account> = z.object({ id: z.string(), name: z.string() });
```

已有 `.proto`、OpenAPI、GraphQL 或 DB Migration 生成类型时，用 `Pick` / `Omit` / `Parameters` / `ReturnType` / `Awaited` / `typeof` 派生视图类型，禁止手抄一份平行接口。

---

## 四、构造式建模、收窄层级与“最简全函数”刹车

从类型零件上让非法值根本构造不出来，而不是靠注释祈祷或四处复制运行期检查：

| 烂形状（靠注释/运行期 `if` 祈祷） | 构造式好形状（非法状态不可表示） | 消灭了哪块中间 `How` |
|---|---|---|
| `{ loading: boolean; diff?: GitDiff; error?: string }` | `{ kind: "loading" } \| { kind: "ready"; diff: GitDiff } \| { kind: "error"; error: string }` | 消灭“既 `loading` 又有 `error`”等 5 种矛盾组合 |
| `pickWinner(xs: string[])`（到处重复 `if (!xs.length) throw`） | `type NonEmpty<T> = [T, ...T[]]` + 边界 `isNonEmpty` 一次收窄 | 非空事实随类型传递，内部零判空 |
| `{ start: Date; end: Date } // start <= end` | `{ start: Date; durationMs: number }` + 派生 `rangeEnd()` | 负区间无法构造，注释直接删掉 |
| 注释写“数组长度必为偶数” | `type Pairs<T> = [T, T][]` + 读视图 `pairs.flat()` | 奇数长度直接编译报错 |
| `focus(agentId: string, runId: string)` | `type AgentId = string & { readonly __brand: "AgentId" }` | 同原语不同语义传反即报错 |

### 收窄层级与数据替换规则
- **品牌只由真实校验守卫颁发，严禁 `as` 铸造**：撒谎的守卫比 `as` 更毒；收窄按从优到劣走：`可辨识联合 switch（配 inline const _exhaustive: never = x;）` > `in` > `typeof`/`instanceof` > 真实校验守卫（`isX`/`hasX`） > `as`（仅限已校验后）；校验字面量用 `satisfies` 不拓宽类型。
- **过程分支 → 领域结构速查**：多个同步布尔/阶段检查 → **状态机**；跨文件重复分支 → **可辨识联合 / Map / 注册表**；零散字段突变 → **纯 Reducer**；多易混位置参数 → **具名对象参数**（热路径如每帧渲染、词法/语法解析器豁免）；高频扫描 → 匹配主访问模式的索引/队列/规范化集合。

### 最简全函数刹车（严防“过度类型体操”）
- **只要所有操作在宽松类型上都是全函数，就保持宽松**：`sum(xs: number[])` 对 `[]` 返回 `0` 完全合法，别强上 `NonEmpty`。
- **只有当宽松类型逼你写 `!`、`arr[0] as T` 或“不可能走到”的 `throw` 时，才收紧输入（`NonEmpty<T>`）或放宽返回（`T \| undefined`）**；不要条件反射给 `durationMs` 之类裸数字都套品牌。
- **保留局部清晰的无聊代码**：形状局部且几乎不会增长时，不强加抽象——任何**只增间接层、没删掉分支或非法状态**的抽象一律毙掉。

---

## 五、广义左头契约：并发隔离、幂等收敛与多语言落点

1. **共享写先问一句再决定隔离还是加锁（`foundational-thinking` + `separate-before-serializing-shared-state`）**：两个执行者共享任何状态前先问——**“如果另一执行者此刻并发改了它，会怎样？”** 只要答案不是“毫无影响”，默认按执行者拆开写入目标（独立文件/key/分支/`git worktree`），读时汇聚；只在“单一共享写者”是真实业务不变量时上锁/CAS。各自改同一 `state.json` 的不同字段仍是共享可变状态。
2. **幂等收敛（`make-operations-idempotent`）**：每步变更只从**当前真实状态**与目标的差量推导，不依赖“上一轮本来想做什么”；锁、临时文件、半写入记录和已认领任务必须在任意崩溃点都带可客观判过期的证据；新文件永远走**临时路径 → 原子重命名**。自检：“连跑两遍会怎样？在任意一行崩溃会怎样？”结果依赖残留物就补对账步。
3. **状态交错超过人脑推演**：用 TLA+ / `statechart` 写 `INVARIANT` 全状态检验，绝不削弱属性凑绿，把最短反例逐动作回放到真实代码。
4. **动态语言 / 多语言等价落点**：Python 边界用 Pydantic `model_validate` / `msgspec` 唯一解析，内部用 `@dataclass(frozen=True)` + `Literal` 可辨识联合 + `NewType` + `assert_never` 配 `pyright`/`mypy --strict` CI 强检；Rust 原生 `enum` + `match` + newtype + `serde`；Go 边界一次性解码进封装构造函数守住不变量的领域结构体，杜绝 `map[string]any` 流穿内部。

---

## 六、渐进深挖指针（上游源码）

- **要核对短视 Agent 公理、一波删旧 API 与守卫合法性判据原话** → [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) · [`migrate-callers-then-delete-legacy-apis`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · [`fix-root-causes`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md)
- **要核对派码前先钉 `named data shape` 与双形状架构细则** → [`playbooks/feature.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md) · [`architect`](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md) · [`model-the-domain`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-model-the-domain/SKILL.md)
- **要看边界、类型纪律、TS 完整 16 条范例、并发拆写与幂等收敛原话** → [`boundary-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-boundary-discipline/SKILL.md) · [`type-system-discipline`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-type-system-discipline/SKILL.md) · [`typescript-best-practices/references/patterns.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/typescript-best-practices/references/patterns.md) · [`separate-before-serializing-shared-state`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-separate-before-serializing-shared-state/SKILL.md) · [`make-operations-idempotent`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-make-operations-idempotent/SKILL.md) · [`statechart`](https://github.com/cursor/plugins/blob/main/pstack/skills/statechart/SKILL.md)
