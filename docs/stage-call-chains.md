# 各阶段的详细调用链

这里把总图拆成 **7 个阶段 + 贯穿式评审，共 8 张横向小图**。每张图单独列出触发、调用顺序、工具、交接材料、检查点和返工去向。点击图片可放大；这些是 Agent 应执行的规则，不是已经跑完的业务记录。

[回到总图](architecture.md) · [01 需求](#requirements) · [02 产品设计](#design) · [03 技术架构](#architecture) · [04 开发实现](#development) · [05 测试验收](#testing) · [06 发布与运维](#release) · [07 运营与迭代](#operations) · [08 贯穿式评审](#review)

## 先看共同约束

- 显式 `$入口名` 可直达；自然语言用于找候选，随后读取上游实际 SKILL.md 的触发、排除、主动检查和后续规则，不把图中的例句当关键词白名单。
- 每个节点先用上游适用案例与方法，未覆盖处才查本包已验证案例，仍未覆盖才根据当前资料推断；关键缺项暂停询问。没有同款案例但原方法适用就继续按原方法做。详情见 [依据选择规则](../skills/product-delivery/references/reuse.md)；当前本包没有已验证案例库。
- 图中的“按需 / 适用 / 失败时”都是条件，不是全量调用清单。缺 Skill 先核验固定来源并按授权安装；工具缺能力或权限时标阻塞，不伪造调用。
- 代码写入先满足 AOCI；纯文档、静态图源、只读评审和运行已有测试不为此初始化项目。图中的 AOCI 名称是简写，完整工具 schema 和步骤以当前 [AOCI 规则](../skills/product-delivery/references/aoci.md) 为准。
- 文档默认 humanizer-zh，图表用 diagram-design；网页 UI 与可交互原型是不同对象。只方案、只测试、只评审、不修改等明确范围优先。
- 通过检查不代表自动进入下一阶段；只有用户已授权的组合继续。未通过则回问题所属节点，只重开受影响部分。

<a id="requirements"></a>

## 01 需求 · 从问题证据到 G1

[![01 需求 · 从问题证据到 G1](assets/stage-chains/requirements.svg)](assets/stage-chains/requirements.svg)

[可编辑图源](assets/stage-chains/requirements.html)

```text
$product-requirements 整理这个想法的第一版范围、PRD 和需求评审，不编码。
```

需实验 → experiment-designer；市场定位 → marketing-strategy-pmm；适用 SaaS 定价 → pricing-strategy。

<a id="design"></a>

## 02 产品设计 · 制作、操作验证、G2

[![02 产品设计 · 制作、操作验证、G2](assets/stage-chains/design.svg)](assets/stage-chains/design.svg)

[可编辑图源](assets/stage-chains/design.html)

```text
$product-design 按这份需求做可交互原型，完成实际操作验证和 G2，只做到原型交付。
```

“只方案 / 只方向 / 不编码”优先；“使用 figema”仅切换本次工具；Figma 只读连接不等于能创建原型。

<a id="architecture"></a>

## 03 技术架构 · 从选型依据到 G3

[![03 技术架构 · 从选型依据到 G3](assets/stage-chains/architecture.svg)](assets/stage-chains/architecture.svg)

[可编辑图源](assets/stage-chains/architecture.html)

```text
$product-architecture 比较这两个技术方案，验证最大风险，给 ADR 和架构评审结论。
```

SLI / SLO / 告警设计 → observability-designer；其原生后续技能按条件转交，不被阶段表截断。

<a id="development"></a>

## 04 开发实现 · 每个增量都经 AOCI 与 G4

[![04 开发实现 · 每个增量都经 AOCI 与 G4](assets/stage-chains/development.svg)](assets/stage-chains/development.svg)

[可编辑图源](assets/stage-chains/development.html)

```text
$product-development 完成这个可验收增量，每步检查 AOCI，做测试和代码评审，不部署。
```

工程按技术选 senior-backend / senior-frontend / vercel-react-native-skills；多人依赖按需 senior-pm。

需要远端交接时，当前入口调度 [代码托管交付子链](../skills/product-delivery/references/repository-handoff.md)：核对目标 → 分别探测 Git 与托管连接 → 专用 MCP 不可用且网页可达时转 Playwright MCP（优先无头）→ 提交/草稿 PR 或 MR → 回读分支、SHA 与 diff。适用 GitHub/GitLab 及内网；只本地开发或只评审不自动上传，不自动合并。仅网页可写时先判断能否完整提交，缺网络/登录/权限则暂停。

<a id="repository-handoff"></a>

### 开发环节内部：代码托管交付子链

[![代码托管交付子链](assets/repository-handoff.svg)](assets/repository-handoff.svg)

[可编辑图源](assets/repository-handoff.html)。这是开发/评审中按条件调度的子链，不增加生命周期阶段。

AOCI 细链：发现真实工具 → `aoci_rules` → 完整消费 `aoci_overview` → 按需 `aoci_get_entries` / `aoci_search` → 核对源码 → 编码与 G4 → `aoci_maintain` → 按返回要求 `aoci_update_entry` → 索引终态和代码测试分别核验。工具参数、确认与批次遵循实时 Guide，不能伪造收据。

<a id="testing"></a>

## 05 测试验收 · 从固定版本到真实证据

[![05 测试验收 · 从固定版本到真实证据](assets/stage-chains/testing.svg)](assets/stage-chains/testing.svg)

[可编辑图源](assets/stage-chains/testing.html)

```text
$product-testing 只检查这个版本的核心流程，逐项报告通过、失败和未测，不自动修复。
```

只运行已有测试 / 浏览器操作无需为此初始化 AOCI；新增或修改测试代码仍需 AOCI，不把 mock 当真实边界。

**按产物选择验证工具**：移动产品的 HTML 原型也适用 webapp-testing，但这不是原生 iOS/Android/鸿蒙测试。原型操作证据交 G2，真实产品验收走 G5；单独测试只交报告。

<a id="release"></a>

## 06 发布与运维 · 先识别发布还是排障

[![06 发布与运维 · 先识别发布还是排障](assets/stage-chains/release.svg)](assets/stage-chains/release.svg)

[可编辑图源](assets/stage-chains/release.html)

```text
$product-release 运维：只读分析这次错误率上升，给处置方案，不重启、不部署。
```

监控 / SLO 设计 → observability-designer；Sentry / 云 MCP 需实际连接与最小权限，不代表已授权生产操作。

**两条模式不要混跑**：发布走“准备 → 演练/G6 → 生产授权 → 发布与验证”；运维走“影响基线 → 只读诊断 → 处置授权 → 恢复验证与复盘”。只读排障在诊断和报告处停止，不以需要走完整图为由重启或部署。

<a id="operations"></a>

## 07 运营与迭代 · 先证据，后决定做什么

[![07 运营与迭代 · 先证据，后决定做什么](assets/stage-chains/operations.svg)](assets/stage-chains/operations.svg)

[可编辑图源](assets/stage-chains/operations.html)

```text
$product-operations 分析用户反馈和数据，决定下一步验证什么，不发消息、不直接加功能。
```

分析 / CRM MCP 可选，本地脱敏材料也可分析；没有数据不写实际效果，没有授权不发营销消息。

<a id="review"></a>

## 08 贯穿式评审 · 按对象选择，不是最后一步

[![08 贯穿式评审 · 按对象选择，不是最后一步](assets/stage-chains/review.svg)](assets/stage-chains/review.svg)

[可编辑图源](assets/stage-chains/review.html)

```text
$product-review 对这个版本做设计和架构检查，列证据与返工方向，不改文件。
```

G2 必须看同版本原型操作证据；关键证据缺失不能有条件放行，也不能把自审写成独立评审。

## 评审时具体选哪些上游 Skills

| 对象 | 条件成立时读取 | 关键证据 |
|---|---|---|
| G1 需求 | product-manager-toolkit、product-discovery | 问题证据、范围、PRD 与验收 |
| G2 设计 | ux-researcher-designer、product-manager-toolkit；网页 UI 可用 ui-ux-pro-max，Apple 体验按需 apple-hig-expert | 同版本需求、原型和实际操作证据 |
| G3 架构 | senior-architect、senior-security；运行恢复按需 senior-devops | ADR、契约、风险、PoC / 基准 |
| G4 代码 | requesting-code-review、receiving-code-review；适用 senior-backend / senior-frontend 等工程技能 | 固定 diff、测试与问题复核 |
| G5 测试 | 适用 senior-qa、senior-security；verification-before-completion 核验证据 | 版本、用例、环境、实际结果、业务验收 |
| G6 发布 | senior-devops、适用 mobile-release | 演练、迁移、回滚、运行与分发材料 |
| G7 复盘 | 产品效果用 product-analytics / product-strategist；事故用 senior-devops / 适用 incident-commander | 真实结果、限制、责任与改进 |

## 依据与维护

规则来源：[阶段指南](../skills/product-delivery/references/stages.md)、[评审规则](../skills/product-delivery/references/reviews.md)、[原型调用链](../skills/product-delivery/references/dependencies.md#原型交付闭环制作--操作验证--设计评审)、[运营与运维](../skills/product-delivery/references/operations.md)。Skill 来源与固定版本见[清单](skills-catalog.md)。

每张图的 HTML 是图源，SVG 从同名 HTML 导出；不要各改一套。沿用已经确认的 diagram-design 默认配色，`fit` 横向画布为 1680 × 1024；离线系统中文字体回退，不依赖外部字体服务。主流程压缩成四个可交接节点，条件分工与完整工具名在图内和本页补充；未删除上游原生工作流。

小图引用当前共同规则，包括上游优先的依据选择；不代表实际发生过调用。图稿校验与导出结果不代表真实需求、原型、编码、发布等业务链已执行。
