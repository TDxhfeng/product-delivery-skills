# Skills 与工具使用清单

已知任务直接调用对应阶段 Skill；不知道下一步、要组合或续接时用 `$product-delivery`。专业依赖负责局部方法，不要求用户手动串起全部名称。

当前是 **1 个总入口 + 8 个独立阶段 Skill + 35 个专业 Skill 依赖 + 1 项编码必需的 AOCI-CODE CLI/MCP 接入**。其中 12 个专业技能是专项候选，默认按任务选择。全量安装不等于每次全部调用。

## 本项目的九个入口

| Skill | 职责 | 典型用法 |
|---|---|---|
| product-delivery | 总入口、组合与续接 | `$product-delivery 组合：需求、需求评审、设计，只做到设计。` |
| product-requirements | 需求规划 | `$product-requirements 整理第一版范围和验收条件。` |
| product-design | 产品设计 | `$product-design 设计本期业务流程与各端体验。` |
| product-architecture | 技术架构 | `$product-architecture 比较选型、契约和风险。` |
| product-development | 开发实现 | `$product-development 实现这一增量，每步使用 AOCI。` |
| product-review | 分阶段评审 | `$product-review 只评审权限模型，不改文件。` |
| product-testing | 测试验收 | `$product-testing 只运行已有回归，不修复。` |
| product-release | 发布运维 | `$product-release 运维：只读分析故障，不重启。` |
| product-operations | 运营迭代 | `$product-operations 分析反馈并排下一版，不发消息。` |

九个入口由 `install-pack` 安装并用 `check-pack` 核验。阶段入口依赖同包核心的共同规则，不必先调用总入口；也不会因独立调用而跳过文档、AOCI 或权限约束。

## 专业 Skill 依赖

名称链接指向注册表锁定的上游版本。安装筛选列说明脚本按哪些阶段/标签选取，不是能力边界或每次执行清单；跨阶段需要的能力可以用 `--skill` 明确选择。`all` 表示通用，专项仍需按名称选，或明确全阶段安装。

| Skill | 负责什么 | 什么时候用 / 边界 | 安装筛选 | 类型 |
|---|---|---|---|---|
| [humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) | 文档表达与事实保护 | 所有文档输出；不改代码、配置、数据和原始日志 | all / all | 文档必需 |
| [writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md) | 编写可执行实施计划 | 已确认范围后拆任务、依赖和验证步骤 | develop / all | 基础候选 |
| [test-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md) | 测试驱动实现 | 先失败测试，再实现与重构 | develop / all | 基础候选 |
| [systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) | 按证据定位问题 | 测试失败、缺陷、性能问题和故障诊断 | develop, test, release, iterate / all | 基础候选 |
| [requesting-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/SKILL.md) | 准备并发起代码审查 | 固定变更范围与审查依据，不自动合并 | review / all | 基础候选 |
| [receiving-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md) | 核对并处理代码审查意见 | 复现问题、判断建议、按授权修复和回归 | review / all | 基础候选 |
| [verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) | 交付前核对验证证据 | 不能把计划、启动或生成结果当完成 | develop, review, test, release / all | 基础候选 |
| [frontend-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) | Web 界面视觉与实现设计 | 仅适用网页；不代替完整产品设计 | design / web | 基础候选 |
| [webapp-testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md) | Web 应用交互测试 | 真实浏览器/应用环境，不冒充原生端测试 | test / web | 基础候选 |
| [product-discovery](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-discovery/SKILL.md) | 发现问题、检验产品假设 | 机会判断、研究与需求验证 | requirements, iterate / all | 基础候选 |
| [product-manager-toolkit](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-manager-toolkit/SKILL.md) | 需求规格与优先级 | PRD、用户研究材料、范围和需求评审 | requirements, iterate, design / all | 基础候选 |
| [product-strategist](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-strategist/SKILL.md) | 产品方向与目标 | 定位、目标、路线图及效果复盘 | requirements, iterate / all | 基础候选 |
| [ux-researcher-designer](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/ux-researcher-designer/SKILL.md) | 用户研究与体验设计 | 用户任务、旅程、产品交互和可用性验证 | design / all | 基础候选 |
| [senior-architect](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-architect/SKILL.md) | 架构决策与取舍 | 系统边界、选型、接口、数据和技术风险 | architecture / all | 基础候选 |
| [senior-backend](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-backend/SKILL.md) | 后端服务实现与分析 | 按实际语言/框架和该技能覆盖范围使用 | architecture, develop / backend | 基础候选 |
| [senior-security](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-security/SKILL.md) | 设计和实现中的安全风险 | 权限、威胁与数据风险，不代表合规认证 | architecture, review, release / all | 基础候选 |
| [senior-frontend](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-frontend/SKILL.md) | 适用前端工程的开发与检查 | React / Next.js / TypeScript 等实际适用栈 | develop / web | 基础候选 |
| [senior-qa](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-qa/SKILL.md) | 适用工程的测试设计与质量检查 | 以其 React / Next.js 等范围为准，不是全平台 QA | test / web | 基础候选 |
| [senior-devops](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-devops/SKILL.md) | 交付与运行工程 | CI/CD、环境、发布、监控和恢复设计 | architecture, release / all | 基础候选 |
| [product-analytics](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-analytics/SKILL.md) | 产品数据与使用效果分析 | 先核对口径和质量，再解释指标变化 | iterate / all | 基础候选 |
| [apple-hig-expert](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/apple-hig-expert/skills/apple-hig-expert/SKILL.md) | Apple 平台体验设计 | 适用 Apple 交互；本注册表按 ios 标签选择 | design / ios | 基础候选 |
| [mobile-release](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/mobile-release/SKILL.md) | 适用移动端发布流程 | iOS/Android/RN/Flutter；不视为鸿蒙发布工具 | release / ios, android, react-native, flutter | 基础候选 |
| [vercel-react-native-skills](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-native-skills/SKILL.md) | React Native / Expo 工程建议 | 只在选用相应跨端技术时使用 | develop / react-native | 基础候选 |
| [senior-pm](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/project-management/skills/senior-pm/SKILL.md) | 项目资源与多工作流安排 | 实际多人依赖、容量、风险或排期，不给小任务强加管理层 | requirements, develop, iterate / all | 专项 |
| [experiment-designer](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/experiment-designer/SKILL.md) | 产品实验设计与结果分析 | 有明确假设和适用样本条件，不强报显著性 | requirements, iterate / all | 专项 |
| [marketing-strategy-pmm](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/marketing-strategy-pmm/SKILL.md) | 定位与上市/推广规划 | 目标用户、价值表达和渠道假设，外部执行另授权 | requirements, release, iterate / all | 专项 |
| [customer-success-manager](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/customer-success-manager/SKILL.md) | 客户成功与账户健康分析 | 适用客户业务；评分不等于已验证流失预测 | iterate / all | 专项 |
| [support-ops](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/support-ops/SKILL.md) | 客服与工单运营 | 响应规则、排班/负载、问题分类和知识库需求 | iterate / all | 专项 |
| [observability-designer](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/observability-designer/SKILL.md) | 可观测性设计 | SLI/SLO、日志、指标、追踪、告警和仪表板 | architecture, release / all | 专项 |
| [incident-commander](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/incident-commander/SKILL.md) | 可用性事故协调与复盘 | 故障影响、处置时间线、恢复与事后改进 | release / all | 专项 |
| [pricing-strategy](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/pricing-strategy/SKILL.md) | 适用 SaaS 定价与套餐设计 | 不要强套内部工具或所有商业模式；调价另授权 | requirements, iterate / all | 专项 |

| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9b553f6f9ae69c4fa6d9cbeccc97f96d4c229d87/.claude/skills/ui-ux-pro-max/SKILL.md) | 界面、交互与设计规范；不是原型运行时 | 按本次图稿对象选用 | design, review / all | 专项 |
| [visual-explainer](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/SKILL.md) | 架构讲解、方案对比与图形化报告；需 Node/浏览器 | 按本次图稿对象选用 | architecture, review, iterate / all | 专项 |
| [drawio](https://github.com/jgraph/drawio-mcp/blob/e04d66a98d3c7ff78b39dc71a7f6f9f8e89016d3/plugins/codex/drawio/skills/drawio/SKILL.md) | 官方可编辑流程、架构、线框图；MCP 另接入 | 按本次图稿对象选用 | requirements, design, architecture, review, release / all | 专项 |
| [mermaid-diagrams](https://github.com/softaworks/agent-toolkit/blob/3027f20f3181758385a1bb8c022d4041dfb4de84/skills/mermaid-diagrams/SKILL.md) | C4、ER、时序、状态与流程图源；渲染器另检查 | 按本次图稿对象选用 | requirements, design, architecture, review, release / all | 专项 |

## 编码必需工具：AOCI-CODE

| 对象 | 实际类型 | 用在何处 | 如何使用 |
|---|---|---|---|
| [aoci-code](https://github.com/aoci-spec/aoci-code) | CLI + MCP；没有 SKILL.md | 任何阶段的代码写入、PoC、修复、测试/迁移/运维脚本 | 编码前确认有效索引上下文，增量结束维护并核验；未就绪不写代码 |

它不在 `registry.lock.json` 的 Skill 复制清单中，独立记录在 [integrations.lock.json](../skills/product-delivery/integrations.lock.json)。遵循 FSL-1.1-MIT，不归入本项目 MIT。运行时准备、项目初始化、宿主连接、首次语义索引是不同步骤；见 [接入指南](../skills/product-delivery/references/aoci.md)。

## 怎么点名使用

通常描述问题即可；有明确偏好时通过主入口指定，保留文档和证据规则：

```text
$product-architecture 使用 senior-architect 和 senior-security 检查这份接口与数据方案，只评审不改代码。
```

```text
$product-delivery 组合：用 product-manager-toolkit 整理需求，完成需求评审后，再用 ux-researcher-designer 设计主流程；不开发。
```

```text
$product-delivery 检查：使用 webapp-testing 验证这个测试环境的登录失败、无权限和超时场景，保留证据，不修改业务代码。
```

缺少对应能力时先发现已有兼容安装，再按 [安装指南](installation.md) 补缺。不凭同名判断等价，也不把 Skill 安装成功当 SDK、账号、设备和 MCP 已就绪。

## 工具与 MCP 的区别

- Git、终端、编译器、SDK、测试框架执行实际工作，按项目与环境选择。
- AOCI MCP 是编码前置；GitHub、Figma、Playwright、Sentry 等是按任务选用的外部连接。
- 原生 iOS、Android、HarmonyOS、桌面等没有在本清单里虚构一个“全端开发技能”。按通用设计/架构/TDD 配合对应官方工具，缺实际环境就标未测。

查看 [标准使用示例](../README.md#开始使用)、[20 环节调用手册](../README.md#20-个环节都可以怎么调用) 和 [工具接入](../skills/product-delivery/references/dependencies.md#可选-mcp)。

## 图表能力的来源

2026-12-06 GitHub API 快照：UI/UX Pro Max 159,651 星，Visual Explainer 11,540 星，draw.io MCP 仓库 5,940 星，Agent Toolkit（Mermaid Diagrams 所在仓库）2,750 星。星数属于整个来源仓库，不属于单个 Skill；不是穷尽 GitHub 的排名，也不是安全背书。四个 Skill 已锁定提交、归档 SHA256、真实目录与许可证。

UI/UX Pro Max、Visual Explainer、Agent Toolkit 采用 MIT；draw.io 采用 Apache-2.0，随安装保留许可。Excalidraw 候选本轮未纳入：核查时部分仓库未返回明确许可，且与已有可编辑图能力重叠；不把“未纳入”写成其不可用。Figma 使用官方服务条款，不冒称本项目 MIT。

draw.io/Figma 的远程连接另记在 integrations.lock.json；该文件是接入清单，不是宿主配置。实际安装、账号、读写与导出检查见 [图表与原型](../skills/product-delivery/references/dependencies.md#图表与原型)。
