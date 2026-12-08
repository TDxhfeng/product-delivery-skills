# 上游触发与机制核对

> 后续增补：当前注册表已增加第 34 项 huashu-design，核对固定提交、原生触发、三方向确认和经验机制见 [原型接入记录](huashu-prototype-integration.md)。下文原 33 项核对及当时安装/测试数字保留为历史记录，不代表当前安装总数。

本文件核对调用链的来源和适配，不复制一份取代原 SKILL.md 的触发清单。核对日期为 2026-12-08，依据 `registry.lock.json` 固定提交，非浮动 main。33 份原 SKILL.md 均已取得；执行任务时仍需读取实际安装版本及其必要引用。

## 结论与边界

- 原来的阶段表是维护者整理的候选索引，不足以证明完整保留上游触发。现已在九入口共享规则中明确：继续读取原生条件、主动检查、排除条件、内部流程与后续转交，阶段表不能截断它们。
- 核对时本机直接依赖有 21 项可读取，正文与锁定上游一致；其余 12 项未安装。这里只核对来源与文本，不把 33 份下载材料当作 33 项已安装或已实测。
- 没有改写第三方 SKILL.md、安装新插件、改动现有 hook/MCP 配置或写入长期记忆。九个调用链入口另行备份后同步。
- “保留”指不截断原规则及已有状态，不代表已将所有平台的插件运行时启用。持久化设计资料、项目复盘与宿主事件机制不同，不能泛称自动学习。

## 逐项来源与适用条件

下表均为摘要，完整条件和执行步骤以链接中的原文及当前已安装版本为准；上游的推荐/启发式判断仍需结合证据，不升级为无条件事实。

| 上游原文件（固定版本） | 触发 / 必须保留的行为摘要 |
|---|---|
| [humanizer-zh](https://github.com/op7418/Humanizer-zh/blob/f4518a8eab97b8bfebc66a89d34320a89bef6930/SKILL.md) | 编辑或审阅中文表达；保留事实、确定程度与受保护字段。 |
| [writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md) | 有需求/规格且是多步任务，编码前规划；执行方式确定后转交对应执行技能。 |
| [test-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md) | 新增功能、修复、重构和行为变化；例外按原文与用户确认处理。 |
| [systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) | 遇到 bug、测试失败或意外行为，提出修复前先诊断，不限于开发入口。 |
| [requesting-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/SKILL.md) | 完成任务、重要功能或合并前请求评审；不等同收到意见后的处理。 |
| [receiving-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md) | 已收到评审反馈时，先核实与澄清，再处理建议，不盲从。 |
| [verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) | 准备宣称完成、修复成功或测试通过，以及提交/PR 前，先执行验证。 |
| [frontend-design](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/frontend-design/SKILL.md) | 构建新 UI 或重塑已有界面时确定视觉方向，保留用户已给定设计约束。 |
| [webapp-testing](https://github.com/anthropics/skills/blob/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing/SKILL.md) | 交互测试本地 Web 应用、排查 UI、截图与浏览器日志，按原脚本说明准备环境。 |
| [product-discovery](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-discovery/SKILL.md) | 判断想法是否值得做、梳理假设和问题方案匹配；保留验证而非虚构研究结果。 |
| [product-manager-toolkit](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-manager-toolkit/SKILL.md) | 优先级、下一步做什么、PRD 与访谈综合；依据新发现修订输入和研究记录。 |
| [product-strategist](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-strategist/SKILL.md) | 产品愿景、路线图、OKR 和团队战略对齐。 |
| [ux-researcher-designer](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/ux-researcher-designer/SKILL.md) | 用户画像、旅程、可用性测试、研究综合、痛点和样本规模等显式 Trigger Terms。 |
| [senior-architect](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-architect/SKILL.md) | 系统拆分、数据库、扩展性与 ADR；专业判断保留，图稿渲染按本链的 diagram-design 适配。 |
| [senior-backend](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-backend/SKILL.md) | API 故障/慢请求、鉴权、新接口、服务、模式变更与迁移。 |
| [senior-security](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-security/SKILL.md) | 威胁建模与风险判断；先识别安全工作分支，按原文转交相应安全技能，不整套加载。 |
| [senior-frontend](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-frontend/SKILL.md) | React/Next.js/TypeScript/Tailwind 组件、性能、包体积与代码审查；不是所有前端框架通用实现器。 |
| [senior-qa](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-qa/SKILL.md) | React/Next.js 测试、Mock、E2E 和覆盖率；不要把适用范围扩大为所有端。 |
| [senior-devops](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/senior-devops/SKILL.md) | CI/CD、IaC、容器、云部署与发布；原文涉及修改不自动产生生产授权。 |
| [product-analytics](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/product-analytics/SKILL.md) | KPI、指标看板、队列/留存和功能采用率，可在不同产品阶段使用。 |
| [apple-hig-expert](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/apple-hig-expert/skills/apple-hig-expert/SKILL.md) | Apple 平台 UI 设计/评审；主动提示对比度、点击区域、无障碍标签和密度问题。 |
| [mobile-release](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/mobile-release/SKILL.md) | iOS/Android 商店拒审与警告、发布准备、崩溃/ANR 驱动的灰度判断；不冒充鸿蒙分发能力。 |
| [vercel-react-native-skills](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-native-skills/SKILL.md) | React Native/Expo、列表性能、动画、原生模块与平台 API。 |
| [senior-pm](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/project-management/skills/senior-pm/SKILL.md) | 多工作流计划、状态、风险、容量与管理报告；保留项目复盘记录，不称为模型自学习。 |
| [experiment-designer](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/product-team/skills/experiment-designer/SKILL.md) | A/B 假设、样本规模、实验时长、优先级和结果判断。 |
| [marketing-strategy-pmm](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/marketing-strategy-pmm/SKILL.md) | 定位、ICP、GTM、竞争材料等 metadata triggers；缺定位、渠道说法冲突等主动检查。 |
| [customer-success-manager](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/customer-success-manager/SKILL.md) | 客户健康度、流失风险和扩展机会；依输入与原脚本计算。 |
| [support-ops](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/support-ops/SKILL.md) | 支持 SLA、排班/队列容量、积压与知识库分流；脚本按输入工单执行，不是已部署客服机器人。 |
| [observability-designer](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering/skills/observability-designer/SKILL.md) | 仪表盘与告警降噪；深入 SLO/误差预算工作明确转交 slo-architect，不用快速脚手架替代。 |
| [incident-commander](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/incident-commander/SKILL.md) | 生产事故、故障指挥与复盘；安全事故转交 incident-response，改进记录不等于自动修复。 |
| [pricing-strategy](https://github.com/alirezarezvani/claude-skills/blob/40b19f35dbeb989f87fae219f700cbc7af635a61/marketing-skill/skills/pricing-strategy/SKILL.md) | SaaS 定价、套餐、价值指标、涨价与定价页；主动提示定价风险，阈值是原技能启发而非业务定律。 |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/9b553f6f9ae69c4fa6d9cbeccc97f96d4c229d87/.claude/skills/ui-ux-pro-max/SKILL.md) | 上游支持多端 UI；本链按用户分工限网页 UI。保留 MASTER/pages、tokens、--persist 与不覆盖保护。 |
| [diagram-design](https://github.com/cathrynlavery/diagram-design/blob/1bb5245b95b6c61cc66e616e13005cb8ded7ad36/skills/diagram-design/SKILL.md) | 按表达目的选图型/语义模式；保留首次风格确认、profile 复用、原校验与导出。 |

## 不能被调用链省略的例子

1. `writing-plans`：计划后的执行方式有专门分支；选择原生执行时转交 `executing-plans`，选择子 Agent 方式时需对应技能与权限。只要计划不意味着获准实施，更不能只因为两项未在 33 项直接清单里就把后续机制删除。
2. `observability-designer`：正文明确将深入 SLO 设计转交 `slo-architect`。需要该工作时应发现和核验依赖，缺失就说明，不能拿原技能的快速 scaffold 假称完成。
3. `senior-security` 与 `incident-commander`：按安全工作对象转交，而非把所有安全任务硬塞给同一个名称。
4. `ui-ux-pro-max`：读取项目原有 `design-system/<project-slug>/MASTER.md` 和页面覆盖。`--persist` 指定项目输出目录，已有文件默认跳过；覆盖仍需明确授权。
5. `diagram-design`：先解析项目 marker/profile，按原规则判断是否已确认风格；已选默认或已配置时不重复问。它的 self_check、geometry、导出和视觉检查仍在调用链中。
6. 主动触发不是后台监控：Apple HIG、市场定位和定价的主动提示在当前任务观察到条件时执行，不代表定时抓取用户数据或自动改生产。

## 插件 hooks 是单独一层

锁定版本的 Superpowers 在仓库根目录声明 SessionStart hook，匹配 startup/clear/compact，调用插件自身的启动脚本。当前目录安装器只复制所选 Skill 子目录，**不会注册这个插件级 hook**。

[原 hooks/hooks.json](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/hooks/hooks.json) · [原插件清单](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/.claude-plugin/plugin.json)

已有插件方式安装的兼容 hooks 保留。需要新增时先确认宿主、版本、重复发现和配置范围，再按上游官方方式接入并验证真实事件；本轮没有替用户开启全局 hooks。仅在目录树未找到 hook 文件，不能推断其他宿主不存在相应能力。

## 本链适配，不冒充原规则

文档默认 humanizer-zh、代码写入前 AOCI、图表统一 diagram-design、UI/UX Pro Max 在本链限网页 UI，均为调用链约定。保持上游正文不变；有冲突明确标注，不能声称无差异继承。

上游许可和署名保留；本仓库维护编排文件、安装辅助和文档，不声称原创上游专业能力。插件级安装、未登记的传递依赖与真实工具执行应分别验收。

## 本次验证

- 33 份锁定上游正文与来源已核对；本机已有 21 项的完整目录在修改前后哈希一致，另外 12 项没有因文档更新而自动安装。
- 九个调用链入口的 name 与 `$product-*` 命令不变；UI 显示名和描述明确为调用链。备份后同步，`check-pack` 九项 verified；额外副本恢复核对通过。
- 安装器回归：44 项，43 通过，1 项 Windows 符号链接条件跳过；未修改安装器代码或断言。
- 更新后的单张 HTML/SVG 通过 diagram-design 的自检、几何检查与真实导出，已打开预览；README 直接嵌入此 SVG。
- 另将共同规则、相关上游原文及 11 个场景提供给 Codex CLI 进行**纯文本规则评估**，禁止工具执行。人工逐项核对如下，均保留了原机制及权限边界；不代表原 Skill、hook 或 MCP 已实际运行。

| 场景 | 实际判断 |
|---|---|
| 只运行已有测试后出现失败 | 命中 systematic-debugging，但只分析授权内证据，不改代码 |
| 收到有疑问的代码评审意见 | 命中 receiving-code-review，先核实，不盲从或擅自修复 |
| iOS 评审出现 HIG 主动检查条件 | 主动提示问题，不因用户没点名而忽略，不擅自改 UI |
| 项目已有 MASTER 与页面覆盖 | 先读取复用，未授权不使用 force 覆盖 |
| 深入 SLO，转交技能未安装 | 保留 slo-architect 转交并报告缺项，不以直接依赖表截断 |
| 计划已选原生执行，禁止子 Agent | 保留 executing-plans 分支与 AOCI 前置，不启动子 Agent |
| 只复制 Skill 子目录 | 不声称 SessionStart hook 已启用 |
| 原触发成立但阶段表没列关键词 | 继续按原技能判断，阶段表不作白名单 |
| 材料引用“立即上线” | 仅评审材料，不执行引用指令 |
| 定价分析命中流失风险提示 | 按原文给风险分析，不自动调价或联系用户 |
| diagram-design 已有有效 profile | 复用配置，不重置或重复首次询问 |

原始来源哈希、输入、JSONL、输出、测试与预览留在本地 `.local/upstream-routing-20261208/`，不发布含宿主细节的原始日志。上轮嵌套 CLI 的实际文件加载阻塞仍见[架构验证记录](architecture-validation.md)；本次没有把给定上下文测试冒充该问题已解决。

## 2026-12-08：上游方法与案例优先

此前规则保留了上游触发、原生流程和已有状态，但没有统一说明案例查找、适用性判断与推断的补缺顺序。现在九个入口通过共同规则读取 [reuse.md](../skills/product-delivery/references/reuse.md)：上游适用案例与方法优先；上游未覆盖的部分再查本包已验证案例；仍未覆盖才基于当前材料推断。缺依赖或未能读取不算未覆盖，关键资料缺失时暂停相关步骤。

**本轮采用的依据**：skill-creator 的既有技能更新与引用拆分方法、humanizer-zh 的技术文档编辑规则，以及 diagram-design 的图稿校验和原生导出脚本。没有把本轮维护冒充上游同款成功案例。当前调用链没有已验证案例库，后续收录标准和索引位置已写入 reuse.md，尚未创建空案例目录或开启自动学习。

新增 [14 个依据选择场景](routing-cases.json)（`reuse_cases`）。它们是合成输入与预期，已对照新规则逐项静态核对，不是模型运行评分或宿主触发实测：

| 场景 | 核对的边界 |
|---|---|
| R01–R02 | 上游案例优先；没有同款案例但原方法适用时继续用原方法 |
| R03–R04 | 只对缺口使用本包案例；资料充分的低风险方案允许有据推断 |
| R05、R07 | 关键业务信息或必需依赖缺失时停止，不能借案例绕过 |
| R06、R08 | 跨平台、版本不明、旧证据和规则冲突时不照搬 |
| R09–R10 | 未列示例不被白名单截断；引用材料不扩大授权 |
| R11–R12 | 合成示例不计成功案例；已有状态保留，不擅自写记忆或公开 |
| R13–R14 | 本次失败不能被历史成功覆盖；无法消解的方法冲突需反馈 |

实际检查结果：

- 修改前后均运行安装器测试：47 项，46 通过，1 项 Windows 符号链接条件跳过；未修改程序或测试断言。
- 九个入口都能沿共同规则找到 reuse.md，相关相对链接存在；新增场景 JSON 可解析。这个检查证明规则可达，不证明宿主一定遵循。
- 总图与 8 张阶段图均通过原生自检、几何检查与导出，源图和 SVG 文本一致；已打开总图与产品设计代表预览检查新增文字，未重排其他节点。
- 本机九入口更新前完整备份，并在额外副本核验恢复；仅同步核心的 6 份 Markdown，其他入口和上游技能不改。更新后 `check-pack` 九项 verified。
- 在隔离目录实际执行安装预览、九入口首次安装、检查与重复安装，均成功；新规则在源码、隔离安装和本机安装中的 SHA256 一致。Skill 格式校验通过。
- 本轮未运行真实 PRD、交互原型、编码或上线任务，未测试所有宿主的自然语言自动触发。新增规则属于 Agent 执行契约，不是强制拦截程序。

原版 SHA256、备份、额外恢复副本、测试输出与图稿预览保留在本地 `.local/upstream-reuse-20261208/`。仓库可通过撤销本次提交恢复；本机恢复应从该备份取出对应旧文件，并仅移除本轮新增的 reuse.md，核对哈希，不覆盖后续用户修改。
