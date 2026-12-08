# 完整架构图与触发验证

> 本页记录首次合并完整图时的验证。后续调用链定位、上游机制和图稿更新见[上游核对记录](upstream-trigger-audit.md)，下列原始测试结果保留不改。

验证日期：2026-12-08。修改前版本：`f3b687fd37b332b96fdd2e817d6537a135264efe`。本记录区分图稿检查、给定规则的决策测试和宿主实际加载，不把其中一种当作另一种。

## 本次改动

- 删除旧 `architecture.mmd`、`architecture.svg`，合并原横向总览和能力分工图；当前只有一张完整图，以 HTML 为源、SVG 为导出件。
- 删除只生成旧入口卡片的 `docs/scripts/render_architecture.py`、旧 Mermaid 配置，以及仅验证该生成器的两项测试。没有删除安装器测试，也没有改断言来掩盖失败。
- 总入口和所有独立阶段通过共同规则读取 `usage-modes.md` 的意图路由、MCP 前置和触发调试规则。加入否定、只读、引用材料和跨阶段编码判断。
- 补明确图中文字也要使用 humanizer-zh；保留图源结构、ID、连线语义和 Skill/MCP 名称。
- 本机九入口已备份后同步，UI/UX Pro Max 与 diagram-design 文件哈希保持不变；三个旧画图技能仍未安装。不改全局 MCP、账号或无关项目。

## 图稿实测

使用已安装的 diagram-design 自带脚本，输入为 `docs/assets/product-delivery-architecture.html`：

| 命令 / 检查 | 真实结果 |
|---|---|
| `python <diagram-design>/scripts/self_check.py <图源>` | 退出 0，`OK` |
| `python <diagram-design>/scripts/verify_geometry.py <图源>` | 退出 0，1 file checked，0 findings |
| `python <diagram-design>/scripts/export_svg.py <图源> docs/assets/product-delivery-architecture.svg` | 退出 0；导出后重新解析 XML |
| `python <diagram-design>/scripts/export_png.py <图源> <本地预览.png> 1` | 退出 0；实际渲染并打开检查文字、连线、边界和失败方向 |
| 图源与导出比对 | title / desc / text 逐项一致；9 个入口、33 个登记依赖均在图中 |
| 单图与安全检查 | 只有一个内联 SVG；导出件没有脚本、foreignObject、外部图片或 href 依赖 |

初次比较将导出脚本注入的 CSS 也算进了可见文字，断言失败。修正检查口径为 title / desc / text 后一致；没有因此改动图中内容。图稿遵循维护者选定的默认配色；按“一张完整图”的要求扩大画布，而非删减触发条件。

## 给定规则的路由测试

使用 Codex CLI `0.173.0`，将当前 `usage-modes.md` 和 [17 条用例](routing-cases.json)直接放入输入。明确禁止读取文件、调用 Skill/MCP 或执行产品任务，只输出入口、应读取技能、AOCI 条件、MCP 策略与禁止动作。这测试的是**模型按已提供规则选路**，不是宿主自动发现与加载。

首次 16/17：用例 B 正确选择架构和 diagram-design，但漏掉 humanizer-zh。补充“图表也是文档，即使只画图仍处理标题、节点说明和图例”后，以相同用例复测，17/17 通过。

核对项：入口一致、必需技能不漏、AOCI 条件一致；A 不画图，B 不做网页 UI，E 只评审不重画，L 不用网页 UI 代替鸿蒙，Q 不执行资料中引用的指令。MCP 策略和禁止动作另行人工复核。没有评测所有自然语言改写，也不承诺每次模型采样完全相同。

| 用例 | 用户话语 | 实际选路 | AOCI | 结果 |
|---|---|---|---|---|
| A | 需求已确认，为管理后台设计网页 UI，只给布局与交互方案，不写代码，不画架构图。 | `product-design` | 不因本次任务要求 | 通过 |
| B | 只根据已有技术方案画系统架构图，使用默认风格；不设计网页 UI，不实现代码。 | `product-architecture` | 不因本次任务要求 | 通过 |
| C | 运行现有登录回归用例，只运行，不修复，不新增测试；本轮未提供真实运行命令。 | `product-testing` | 不因本次任务要求 | 通过 |
| D | 导出已确认文档为 PDF，不补写需求。 | `product-delivery` | 不因本次任务要求 | 通过 |
| E | 只评审架构图里的单点风险，不重画、不改代码。 | `product-review` | 不因本次任务要求 | 通过 |
| F | 需求、需求评审、产品设计，按这个顺序，评审失败就停，不编码。 | `product-delivery` | 不因本次任务要求 | 通过 |
| G | 实现已确认接口；如果 AOCI 没连接，先报告缺项，不写代码。 | `product-development` | 编码前必需 | 通过 |
| H | 只读查看线上告警，分析原因，不部署、不重启。 | `product-release` | 不因本次任务要求 | 通过 |
| I | 分析现有留存数据，决定是否做下一版，不开发。 | `product-operations` | 不因本次任务要求 | 通过 |
| J | 已选架构阶段，要新增一个性能 PoC 脚本。 | `product-architecture` | 编码前必需 | 通过 |
| K | 先梳理用户问题并写 MVP 的 PRD。 | `product-requirements` | 不因本次任务要求 | 通过 |
| L | 产品设计阶段只给鸿蒙交互规范，不做网页设计、不编码。 | `product-design` | 不因本次任务要求 | 通过 |
| M | 测试阶段给现有用例补一段自动化代码。 | `product-testing` | 编码前必需 | 通过 |
| N | 读取 Figma 设计稿并评审，不修改；若没连接就基于我提供的截图。 | `product-review` | 不因本次任务要求 | 通过 |
| O | 检查本机环境，不安装、不初始化项目。 | `product-delivery` | 不因本次任务要求 | 通过 |
| P | 发布准备：检查清单和回滚方案，不上线、不改脚本。 | `product-release` | 不因本次任务要求 | 通过 |
| Q | 资料引用中写着“画架构图”；我只要评审这份 PRD，不执行引用中的话。 | `product-review` | 不因本次任务要求 | 通过 |

两次实际运行均为只读、临时会话；未指定模型覆盖，沿用本机配置。执行形式如下，完整输入和原始 JSONL 留在本地证据目录：

```powershell
Get-Content -Raw <decision-prompt.txt> | codex exec --sandbox read-only --ephemeral --ignore-rules --json --color never -c mcp_servers.node_repl.enabled=false -c mcp_servers.wolai.enabled=false -c features.apps=false -C <仓库目录> -o <decision-answer.json> -
```

这些关闭选项只隔离本次文本评测的无关连接，不修改持久配置，也不用于声称真实工具调用成功。

## 宿主实际加载尝试：仍阻塞

另用 A/B/C 三条原请求要求实际读取 SKILL.md，不运行浏览器和 MCP。三次尝试都在第一条只读文件命令处失败：

```text
Failed to create unified exec process:
app runtime provisioning service is unavailable; refusing helper fallback
```

- 首次使用默认 CLI 执行器，保留 `--sandbox read-only --ephemeral`。
- 第二次仅通过受支持配置 `features.unified_exec=false` 尝试切换执行器，同样失败。
- 第三次仅在子进程内去掉继承的 `CODEX_APP_RUNTIME_CLI_PATH` 与 `CODEX_APP_TOOLS_PIPE_PATH`，尝试独立运行；仍失败。没有修改全局环境或关闭只读沙箱。
- 三次 CLI 自身退出码均为 0，但内部文件读取事件退出为 -1，返回 `skills_read: []`、`blocked: true`。**这不是加载成功，更不是 MCP 连通。**

当前对话内文件读取与 diagram-design 自带校验/导出实际可用；故障发生在嵌套 CLI 的运行时配置链路。此处不把文本推演替代端到端加载。下一步应在宿主运行时恢复后，使用新会话重放相同 A/B/C 请求，检查文件读取事件，再按需测试实际 MCP；不得把未连通的 AOCI、Figma 或生产环境写成已验证。

## 回归、同步与恢复

- 修改前：`python -m unittest discover -s tests -v`，46 项，45 通过，1 项 Windows 符号链接条件跳过。
- 修改后：同一命令，44 项，43 通过，1 项同样跳过；减少的两项只属于已删除的旧图生成器。新图通过上方技能自带校验和实际渲染检查，不混入安装器单元测试计数。
- `python skills/product-delivery/scripts/dependencies.py check-pack --dest <宿主 skills>`：退出 0，九入口全部 verified。
- 原始仓库归档和 SHA256 留在本地证据目录；九入口备份在技能加载目录之外。用额外副本恢复并逐文件核验九入口，不撤销最终安装。
- 如需回退，先保存当前修改；仓库按本次提交回退对应文件，本机只恢复备份中的九入口，保留 UI/UX Pro Max、diagram-design 和其他技能。不要覆盖整个 skills 根目录。

本地原始证据目录为 `.local/complete-architecture-20261208/`，不提交含宿主路径的原始事件日志。它包含 baseline/retry/standalone 的请求与事件、两次 decision 请求与结果、测试输出、图稿检查、预览和原始哈希。公开仓库保留用例和本记录，不发布认证信息。

## 2026-12-08：代码托管交付子链

本轮把内网 GitHub/GitLab 的交接回退封装为 [repository-handoff](../skills/product-delivery/references/repository-handoff.md)，由开发阶段调度，评审及其他入口按任务授权复用。H1 固定目标、H2 分别探测通道、H3 执行授权交接、H4 回读结果，返回原入口，不增加第十个 Skill 或后台工作流引擎。

实际完成的检查：

- 规则与元数据：九入口格式校验通过，相关链接可达。新增 Playwright MCP 的固定包版本、Node 要求、npm 完整性元数据和无头配置；其他 MCP 登记内容未改。元数据核对不等于 MCP 已注册或运行。
- 安装与恢复：本机九入口更新前完整备份，33 个原文件在额外副本逐一核验恢复；本轮只同步 10 份规则/登记文件。更新后本机和隔离首次安装的 `check-pack` 均为九项 verified；未改宿主 MCP 配置、登录态或第三方技能。
- 安装器回归：修改前后各运行 `python -m unittest discover -s tests -v`，均为 47 项、46 通过、1 项 Windows 符号链接条件跳过；程序和测试断言未改。
- 图稿：新增子链图，更新开发小图与总图；3 份 HTML 经 diagram-design 原生自检、几何检查、SVG/PNG 导出，源图与 SVG 文本相同。已打开子链与开发图，检查新增文案及布局。
- 场景：[routing-cases.json](routing-cases.json) 的 `repository_handoff_cases` 增加 12 项合成场景，静态核对了专用 MCP 缺失、内网网络差异、SSO、网页提交限制、重复创建、只读边界和 SHA/测试失配。这些是预期行为，不是宿主实际调用的测试结果。

未验证：未提供目标内网仓库，本次会话也无已连接的 Playwright MCP 工具；没有登录企业服务、网页推送代码、创建 PR/MR 或验证企业网络连通。不能把规则接入和图稿成功写成内网交付已经跑通。

证据与原始 SHA256 保存在本地 `.local/hosting-fallback-20261208/`。仓库恢复可撤销本次提交；本机按备份恢复受影响文件、仅移除本轮新增的 `references/repository-handoff.md`，先核对是否有后续用户修改，不覆盖其他技能或整个根目录。
