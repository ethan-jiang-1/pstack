# 03-anti-entropy-and-harness 边角细则、降级损失与诊断刀

> 本页是 [`BRIEF.md`](BRIEF.md) 的无重叠补充：只收正文未展开的源码级硬细则、跨 Harness 降级损失与刺痛盲区的反问刀。

---

## 1. 源码级边角细则与触发深挖

| 撞到什么具体分支 | 正文未展开的硬细节 | 值得深挖的上游源码（GitHub） |
|---|---|---|
| 跑大规模 `eval` 盲测前怕白烧钱（全满分或全零分） | 放量前先跑 1 次基线试跑（pilot baseline），先排除天花板效应（全过）与地板效应（全挂）再扩展重复次数 | [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| `eval` 测的是给人读的散文或判断质量 | 除异厂商裁判分外，**必须附脱敏的基线 vs 变体成对样本由人类直接盲审**，不把文字品味全交给 LLM 裁判 | [`playbooks/eval.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) |
| 跑 `reflect` 编辑本地 skill 怕误改插件缓存或顺手推远端 | 严禁改 `plugins/cache/`；审批前明示目标本地路径，获批后只复制到工作区/用户 skill 目录编辑，**绝不开 PR 或 push** | [`skills/reflect/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) |
| 判断该用 `automate-me` 还是普通 `create-skill` | `automate-me` 仅产出个人通用 `-mode` 入口，要求跨 2 段以上历史切片才升格、**引用其他 skill 路径绝不内联抄写**；单一窄任务或团队规约直接写普通 skill | [`skills/automate-me/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md) · [`playbooks/authoring-a-skill.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) |
| 无现成流程的一次性大迁移走 `figure-it-out` | 动工前先抓**变更前基线**，让后续检查读成“旧值 vs 新值”；脚手架与验证基线永远排在业务特性前面，绝不为一次性大活抽象永久通用 skill | [`skills/figure-it-out/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md) |

---

## 2. 跨 Harness 降级损失与补救

| 缺失的原生能力 | 真正丢掉的保障 | 实战补救 |
|---|---|---|
| 宿主不落盘可程序化读取的会话 transcript JSONL | 无法核验文件“真被打开 vs 只躺系统提示”以及是否偷看 git 历史/兄弟分支 | 盲测沙箱用剥离 git 历史与无关分支的独立只读临时目录物理切断泄漏，并在报告明写未审 transcript |
| 宿主不支持 `disable-model-invocation: true` | 高相似规则仍可能在无关任务里被自动拉进上下文稀释注意力 | 严控常驻根文档字节数，把重流程放进需显式路径读取的子文档，触发词写成窄、互斥口令 |
| 无内置多厂商盲测并发编排 | 极易退化成同厂商自评（受同源偏好与长度偏置污染） | 用另一家模型 CLI/API 跑离线双序成对盲评；若只能单厂商，优先扩大确定性探针占比并明写局限 |

---

## 3. 深度思考框架与非对称诊断刀

### 核心张力
- **常驻文字提醒 × 零常驻成本硬门禁**：往根文档加两句只要 10 秒，却对未来每一次无关对话永久收税且跳过不报错；做成报错直指替代 API 的类型/Lint 检查前期花 15 分钟，之后平时 0 token、犯错毫秒必红。
- **激进减法 × 低频高损红线**：清理废话立竿见影，但罕见信号不是噪声——安全、权限与生产运维红线在真检查跑过真红→真绿前必须保留文字防线。

### 动刀前的 3 把反问刀
1. **如果明天进来一个只打开了当前两个文件的失忆 Agent，顺手抄最近代码写出来的 PR 会不会复发这个坑？** 仓库里还有哪处旧示例或兼容层正在教它写错？
2. **我准备塞进 `AGENTS.md` 的这条规矩，如果以后永远删掉不写，但换成一个编译器报错或自定义 Lint，报错信息该怎么写才能让失忆 Agent 一步改对？**
3. **如果我把当前规则文档随机砍掉一半、拿 2 个真实历史任务做盲测对拍，哪一半的缺失根本测不出退化？**
