# Focused Brief — 从零建立真实运行面验证基建与 `feature map`（单文件自包含）

> **什么时候只看这一页**：当你进入一个只有假 Mock 单测、或缺少可脚本化驱动真实应用方式的业务仓库，需要建一套“冷启动 Agent 半途读完就能跑起来、驱动真实用户路径、留下可查证据并干净收尾”的验证基建时，直接单用这一页。本页零本地依赖、可直接拷走使用，不依赖 Cursor 或安装 pstack。

## 一、先守五条硬底线

1. **先查代码库，不要先审问用户**：启动命令、端口、seed、鉴权、既有测试夹具先从仓库源码和脚本摸清，只向人类问仓库里观测不到的事。
2. **未亲手端到端跑通的验证指南只是草稿**：交付前必须照着自己写的步骤从头跑一遍（Launch → Doctor → Drive 1 个核心功能 → 核查 Evidence → Cleanup）。
3. **清理绝不能删掉证据，也绝不能按进程名乱杀**：只杀本次自己启动的 PID；清理跑完后**必须断言证据文件仍在指定目录完好无损**，把证据一起清掉的清理脚本直接判失败。
4. **遇到缺 seed 或前置失败绝不削弱旅程凑绿**：记入对应功能的 `Gotchas` 并报失败，严禁绕开坏入口、改弱断言或走仅供测试的后门 setter。
5. **不轻信 `--dry-run` 或“端口监听”**：就绪必须是**真正可服务**（含迁移与 seed 跑完）；使用 dry-run 时实测观察它到底有没有发网络请求、写文件或改 git ref。

## 二、三步搭起冷启动可用的验证基建

### 第一步：先摸清五个仓库事实
- **Surface**：用户真正接触哪个面（Web UI / CLI / TUI / 桌面 / API / 移动 / 库）？多表面时选主表面并记其余。
- **Run**：仓库自带的启动方式、端口、环境变量、迁移与 seed、鉴权方式；若当前检出本身都编不过或起不来，先修或精确汇报，别在坏底座上写假步骤。
- **Drive**：优先复用仓库已有驱动器（Playwright/Cypress、expect、PTY、curl），其次选通用方案（Web/Electron 用浏览器或 CDP，CLI/TUI 用独立 tmux/PTY，服务用真实 HTTP）。
- **Observe**：能捕获哪些真实产物（截图、终端记录、响应体、日志、退出码、DB 状态与落盘文件）。
- **Isolate**：能不能并排开两个互不干扰的实例（独立端口、独立数据目录、独立 profile）？如果不能，**明文拒绝双开**，宁可拒跑也不破坏人类正在用的会话。

### 第二步：写实五件套（零占位符，面向冷启动 Agent）
- **Launch**：从**空数据目录**一键拉起到可用状态（含迁移与 seed），给出明确就绪判据（日志行/提示符/真实查询就绪，不只是端口通了）及退出方式。短生命周期 CLI/TUI 写一次构建 + 每次驱动开独立 PTY/tmux。
- **Doctor**：一条只读自检命令（进程活着、构建版本对、端口归我、鉴权有效），以后出任何怪象先跑它。
- **Drive**：用本仓库真实稳定的句柄（ARIA、data 属性、路由、CLI 子命令），不用脆弱坐标或 Tab 顺序；附带任何辅助脚本必须可执行且在正文给出调用示例。
- **Evidence**：写清证据落盘位置与标准——同时记录**动作 + 可见结果 + 真实副作用**（写文件、插库行、外发消息）；仅在生产边界原本就隔离外部系统处允许桩。
- **Cleanup**：只杀自己拉起的进程与临时目录，清理后验证证据完好。

### 第三步：种下 3–5 条 `feature map` 并跑通验真
- 从路由、命令、菜单或文档挑出最高频的 3–5 个用户功能，建索引与单功能档案，每份回答四个问题：子功能边界、用户视角如何到达、如何用驱动脚本操作、已知坑（`Gotchas`）。
- 全流程亲跑一遍；如果是用替身环境（如容器代替干净 VM、本地栈代替远端）验证的，逐条列清替身多做了哪些真实目标环境不会做的准备步骤，那些步骤在真实目标跑过前标为未验证。
- 若顺带汇报耗时或性能数字，查明真实 limiter、两边同口径生产调优、至少 5 轮交替采样，并确认错误计数与工作真在计时区间内发生（缺关键项判 `INCONCLUSIVE`）。

## 三、主动留白与后续维护

- **防地图变毒草**：应用演进后验证步骤和 `feature map` 极易漂移，定期核对（区分地图漂移与真 Bug），过期档案宁删勿留。
- **纯库 / 纯算法包**：真实运行面就是公共 API 与真实编译产物，不必强塞浏览器或服务进程模板。

## 四、可选深挖（上游 pstack GitHub 源码）

- [`skills/create-verification-skill/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md) · [`skills/maintain-verification-skill/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md) · [`skills/principle-prove-it-works/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md) · [`skills/benchmark-checklist/SKILL.md`](https://github.com/cursor/plugins/blob/main/pstack/skills/benchmark-checklist/SKILL.md)
- 完整验证与合入上下文可另取同套稳态包 `02-verification-and-trust`。
