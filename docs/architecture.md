# 架构、调用与失败去向

九个入口保留：总入口按目标选阶段，八个阶段入口处理当前对象。箭头表示 Agent 应遵守的交接规则，不是自动调度 API。文档默认 humanizer-zh，编码必须经过 AOCI。

[横向图源 HTML](assets/architecture-horizontal.html) · [横向 SVG](assets/architecture-horizontal.svg) · [能力分工图源 HTML](assets/visual-routing.html) · [详细入口卡片](assets/architecture.svg) · [完整流程](process.md)

## 横向流程图

![Product Delivery 横向总览](assets/architecture-horizontal.svg)

只画七类工作、总入口和独立评审；每个阶段的失败细分见下方表格。总入口可直达已有依据支持的任意阶段，图中到需求的连线是从零开始的路径，不要求所有任务重走。虚线表示迭代反馈到受影响阶段，不是强制回到需求。

## UI 与画图的分工

![图表、网页 UI 与原型分别处理](assets/visual-routing.svg)

图表统一用 diagram-design。UI/UX Pro Max 在本包只用于网页 UI；Figma MCP 仅按需处理设计画布与原型，不再作为图表绘制的后端。两张图采用维护者选择的 diagram-design 默认风格，HTML 是可编辑源。

## 每个入口调用什么

所有文档性输出都经过 humanizer-zh，代码、配置、数据和原始日志不润色。下表是能力映射，不是要求每次调用全部 Skills；按任务和技术适用范围选择。专业技能的来源与安装条件见 [完整清单](skills-catalog.md)。

| 入口 | 主要 Skills | 专项 / 按需 | 工具与 MCP |
|---|---|---|---|
| 总入口 | product-delivery、humanizer-zh | 按当前对象选择专业技能 | 文件、Git、依赖检查；先核对当前宿主实际能力 |
| 需求 requirements | product-discovery、product-manager-toolkit、product-strategist | experiment-designer、marketing-strategy-pmm、pricing-strategy | diagram-design 流程图；资料、表格；可选 GitHub / 项目连接 |
| 产品设计 design | ux-researcher-designer、product-manager-toolkit | Web UI：ui-ux-pro-max；Web 实现设计：frontend-design；Apple：apple-hig-expert | 原型、设备；可选 Figma |
| 架构 architecture | senior-architect、senior-security、senior-devops | 适用 senior-backend / senior-frontend；observability-designer | diagram-design 架构图；官方资料、编译与基准；可选 GitHub / 只读云连接；写 PoC 必须 AOCI MCP |
| 开发 develop | writing-plans、test-driven-development、systematic-debugging | 按技术选 senior-backend / senior-frontend / vercel-react-native-skills；专项 senior-pm | Git、SDK、运行时；AOCI MCP 必需；可选 GitHub / Figma / Flutter |
| 评审 review | 按对象选产品、UX、架构、安全、QA 或 DevOps 技能 | 代码：requesting-code-review、receiving-code-review；适用 mobile-release | 文档版本、diff、证据；可选 GitHub PR；获准写修复代码时必须 AOCI MCP |
| 测试 test | webapp-testing、适用 senior-qa、senior-security、verification-before-completion | systematic-debugging | 测试框架、设备；可选 Playwright / Sentry；新增或修改测试代码必须 AOCI MCP |
| 发布 / 运维 release / ops | senior-devops、senior-security、verification-before-completion | mobile-release、systematic-debugging、observability-designer、incident-commander | diagram-design 部署恢复图；CI/CD、签名、分发、日志、备份；可选 GitHub / Sentry / 云连接；写脚本必须 AOCI MCP |
| 运营 / 迭代 operate / iterate | product-analytics、product-strategist、product-manager-toolkit | experiment-designer、marketing-strategy-pmm、pricing-strategy、customer-success-manager、support-ops | BI、脱敏工单；可选已有分析 / CRM 连接；迭代按影响回到对应节点 |

AOCI CLI 用于安装、初始化与校验，不能替代宿主通过 MCP 读取上下文和维护索引。AOCI 未就绪就停止代码写入；纯需求、设计文档、只读评审和运行已有测试不用为此初始化 AOCI。其他 MCP 按需使用，但依赖真实设备或环境的结果不能拿本地材料冒充。

## 评审失败回哪里

评审入口贯穿 G1–G7，不是开发后的单独一道工序。先固定对象和版本，再给证据、严重度、结论及复核点；没有独立审查者就标自审。下表的“回到”只表示返工方向，不自动授权修改、合并或发布；代码修复仍需授权和就绪的 AOCI。

| 检查点 | 不符合的情况 | 回到哪里 |
|---|---|---|
| G1 需求 | 问题依据、范围、规则或验收条件不足 | 需求，补齐后重审 G1 |
| G2 设计 | 体验问题 / 需求变化 | 分别回 产品设计 / 需求，重审受影响项 |
| G3 架构 | 方案或 PoC 不足 / 约束不成立 / 交互需调整 | 分别回 架构 / 需求 / 产品设计 |
| G4 代码 | 实现或测试问题 / 架构变更 | 列 开发返工项；方案变化先回 架构并重开 G3 |
| G5 测试验收 | 证据或环境缺失 / 功能缺陷 / 验收含糊 | 分别回 测试 / 开发 / 需求 |
| G6 发布 | 准备或授权不足 / 测试不足 / 功能或安全阻塞 | 分别留在 发布准备 / 回测试 / 列开发返工；均不发布 |
| 发布与交接 | 发布失败 | 运维，按批准预案止损、恢复并验证业务 |
| G7 复盘 | 数据不足 / 运行风险未清 | 分别回 运营 / 运维，补证据后复盘 |
| 迭代决策 | 需求、体验、架构、实现、验证、运营或运行发生变化 | 只回到对应节点，重开受影响的评审和验证，不重跑无关工作 |
| 迁移 / 下线 | 停止或替换产品 | 迭代入口规划，发布与运维入口实施；通知、迁移、数据处理、撤权与停费按授权执行，保留验证与回退窗口 |

## 三种工作模式

单步只处理一个选定对象；组合按输入依赖执行用户选择的节点，到停止点即停；指定检查直接使用给定对象、用例或预期，不重跑产品规划。组合前置不通过只阻塞受影响的下游，检查不默认修复。

任何入口开始代码写入前都经过 AOCI 就绪检查，结束时维护和核验索引；它不是图中只有“开发”节点才调用的装饰步骤。[模式规则](../skills/product-delivery/references/usage-modes.md) · [AOCI 接入](../skills/product-delivery/references/aoci.md)

## 独立入口与依赖参数

九个入口分别由宿主发现，例如 `$product-architecture`；阶段入口直接读取共同规则，不递归调用总入口。终端脚本的 `--stage` 只筛选安装依赖，不执行该阶段。不能把两者混为一个“自动开发命令”。

| 独立 Skill / 辅助操作 | 依赖选择参数 | 工作规则与预期交付 |
|---|---|---|
| `$product-delivery`：描述目标 | 根据当前任务确定 | 识别阶段、读依据、确认范围、继续最小可执行工作 |
| `$product-requirements`（需求） | requirements | 研究/规划/PRD，完成 G1 |
| `$product-design`（产品设计 / 设计） | design | 共同业务设计 + 本期分形态体验，完成 G2 |
| `$product-architecture`（架构） | architecture | 选型、ADR、契约、数据、风险与 PoC，完成 G3 |
| `$product-development`（开发） | develop | 计划、环境、纵向增量和测试，逐增量 G4 |
| `$product-review`（评审） | review | 按对象选专业能力，输出带基线的 G1–G7 结论 |
| `$product-testing`（测试） | test | 真实测试、缺陷、业务验收，完成 G5 |
| `$product-release`（发布 / 发布与运维） | release | 发布准备 G6、授权执行、验证和交接 |
| `$product-release`（运维） | ops（release 别名） | 运行维护或事故处理；不默认部署 |
| `$product-operations`（运营 / 运营与迭代） | operate（iterate 别名） | 数据、使用效果、支持与实验；不默认开发下一版 |
| `$product-operations`（迭代） | iterate | G7 后排下一版，分析受影响范围 |
| 检查环境 | check + 当前 stage | 只读检查技能、工具与连接，不自动安装 |
| 继续 | 读取已保存状态后选 stage | 核对文件/版本/证据，不盲信旧总结 |
| 导出文档 | 不新增 stage | 已确认内容 → humanizer-zh → 可用导出工具 → 打开检查 |

完整 Skills 列表、适用条件和工具见 [逐阶段指南](../skills/product-delivery/references/stages.md)。图为便于阅读列关键组合；默认安装候选与专项选择以 [注册表](../skills/product-delivery/registry.lock.json) 为准，Agent 仍应按实际任务减少调用。

## 不符合条件时怎么办

| 情况 | 下一步 | 禁止的替代做法 |
|---|---|---|
| 资料不足 | 一次说明当前关键缺项，继续不依赖缺项的工作 | 编需求、研究数据或授权 |
| humanizer-zh 缺失 | 按授权补装或请用户提供规则；阻塞提示可直接报告 | 静默换其他文风技能，声称已处理 |
| AOCI 运行时/MCP/有效索引缺失 | 停止代码写入，按明确项目和授权补接入；可继续纯读分析或已有测试执行 | 把 CLI 自检当宿主已读取，或只装 Skill 就声称编码环境就绪 |
| 普通 Skill 缺失 | 先找现有兼容能力，再预览固定来源，按授权安装 | 因高星直接执行任意上游脚本 |
| 同名/版本冲突 | 保留现有内容，报告来源和差异 | 自动删除、覆盖或伪造收据 |
| MCP 缺失/未登录 | 用已有 CLI 或脱敏材料；无法替代的操作等待授权 | 搜索凭证、假称已连接 |
| SDK/设备不足 | 继续可完成的设计/代码检查，设备相关结果标未测 | 用 Android 结果证明 HarmonyOS 或用模拟器证明真机 |
| G1/G2/G3 不通过 | 按问题回需求/设计/架构，变更后复核 | 先开发再说，或把用户确认当评审 |
| G4 不通过 | 列实现/测试返工项；已授权且 AOCI 就绪才修复，方案变化重开 G3 | 只改评审文字、直接合并 |
| G5 不通过 | 报告环境/证据缺口和缺陷；获准后补证据或按 AOCI 流程修复，必要时澄清验收条件 | 用旧版本报告给新版本放行 |
| G6 不通过/无授权 | 留在发布准备，不执行生产动作 | 自动部署或商店提交 |
| 发布失败/运行事故 | 按已批准预案止损，验证恢复；必要时请求决策 | 无限制重试、未经授权改数据 |
| 业务结果不理想 | 查数据质量和原因，研究/实验后决定迭代或停止 | 编指标或直接加功能 |
| 不适用的环节 | 记录理由并裁剪；保留相关核心验收和风险检查 | 全部项目强套重流程 |

“有条件通过”只适用于已接受的非阻塞遗留，不能绕过关键验收、安全或不可恢复发布风险。详细约束见 [评审规则](../skills/product-delivery/references/reviews.md)。

## 图如何维护

当前默认图源是 `assets/architecture-horizontal.html` 和 `assets/visual-routing.html`，由 diagram-design 工作流编写；SVG 从 HTML 导出，不手改导出件。维护者已选择该技能默认风格。原 Mermaid 文件仅留作历史导入材料，不再用于默认渲染。

从实际安装的 diagram-design 目录运行（将图稿参数改为本仓库的绝对路径）：

```sh
python scripts/self_check.py <图稿.html>
python scripts/verify_geometry.py <图稿.html>
python scripts/export_png.py <图稿.html> <临时预览.png> 1
python scripts/export_svg.py <图稿.html> <交付.svg>
```

先处理校验结果，再打开预览核对文字、连线和留白。PNG 需要 Python Playwright 与兼容浏览器；SVG 导出使用技能自带脚本。自带脚本缺环境时说明缺项，不静默换回旧画图技能。

详细入口卡片仍由本仓库 `scripts/render_architecture.py` 按数据生成，只是一份可缩放的信息表，不作为默认画图流程。卡片不依赖任何旧画图 Skill。当前两张主图按总览与分工拆分，长依赖清单、AOCI 完整顺序和失败分支放在本页表格，不因缩图而删除规则。

## 图表与原型能力

图表绘制统一调用 diagram-design，覆盖需求流程、产品旅程、系统架构、时序/数据关系、部署恢复和复盘图。网页 UI 由 ui-ux-pro-max 配合 UX/产品技能处理；页面与交互原型按需用 Figma。画图、UI、原型分别选择方法和验收证据，不相互替代。安装、校验、导出与失败回退见 [图表与原型](../skills/product-delivery/references/dependencies.md#图表与原型)。
