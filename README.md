# product-delivery

**把已有 Skills、CLI 和 MCP 按任务串起来，不重写它们的专业能力。**

本仓库提供一组供 AI 助手读取的调用链 Skills：根据你的任务选择上游技能，检查所需工具，衔接输入、输出和下一步。需求、设计、架构、开发、评审、测试、发布及运营，是这些调用链的使用场景，不代表本仓库独立实现了这些专业能力。

专业方法、脚本、触发条件和主动检查仍来自各自的上游项目。本仓库负责入口路由、依赖检查、流程衔接、范围控制与进度记录；不会把第三方技能改名为自己的能力。`product-delivery-skills` 仓库名和 `$product-*` 命令保留兼容，不另造一套专业技能体系。

[安装](#安装) · [开始使用](#开始使用) · [八个入口](#八个工作入口) · [常用组合](#常用组合) · [按工作对象调用](#按工作对象调用) · [指定测试](#指定测试怎么说清楚) · [图表与原型](#画流程图架构图和原型) · [20 个环节](#20-个环节都可以怎么调用) · [常见问题](#常见问题)

## 它能帮你做什么

- **选择调用链**：用一个总入口找当前需要的技能，也可直接进入需求、设计、评审等阶段入口。
- **衔接上游技能**：把当前材料、约束和结果传给下一步，支持单步、组合及指定检查，不要求从头跑完整流程。
- **检查依赖与连接**：发现已有安装、版本和工具权限，按授权补缺；不把目录存在当作工具已可用。
- **保留原有机制**：读取上游的触发条件、主动检查、后续转交和可复用状态，不以本仓库的阶段表替代原规则。
- **记录真实进度**：区分已执行、未测和阻塞，保存交付依据，继续时核对当前文件与版本。

本仓库不提供独立模型、后台监控服务或自动交付引擎。实际执行依赖宿主 Agent、上游 Skills 和已接入的工具；安装调用链不等于已经连接 MCP、启用插件 hook，或完成产品验收。

## 原技能怎么触发，原有机制怎么保留

入口先按任务找候选，再读取原技能的 `description`、触发章节、排除条件和必要引用。执行中遇到新材料、测试失败、评审反馈或交付检查时，继续按原规则判断；不是只查本仓库列出的几个关键词。

| 上游机制 | 调用链如何处理 |
|---|---|
| 关键词与任务描述 | 保留上游 Trigger Terms、metadata triggers 和语义条件；否定、引用材料与当前范围优先核对 |
| 状态触发 | 例如出错时读取 systematic-debugging；收到评审意见时读取 receiving-code-review；宣称完成前按 verification-before-completion 验证 |
| 主动检查 | Apple HIG 的可用性问题、市场定位缺口、定价风险等，按原技能条件主动提示；提示不等于授权修改或上线 |
| 后续技能与脚本 | 保留原流程要求的校验、脚本和必要转交；Related Skills 按条件选，不全量加载；缺传递依赖明确说明 |
| 跨次复用 | UI/UX Pro Max 的设计规范、diagram-design 的风格配置，以及上游已有进度/复盘记录，先读取再续用，不另建一套竞争状态 |
| 插件 hook 与自动化 | 已有兼容配置不动；需要宿主支持和实际接入。单独复制 Skill 目录不代表插件级 hook 已启用，也不能声称自动学习 |

本链有几项**明确适配**：文档默认经过 humanizer-zh；每次代码写入先检查 AOCI；图表统一交给 diagram-design；ui-ux-pro-max 在本链用于网页 UI；可交互原型默认 huashu-design，明确要求时切换 Figma。这些不是上游的原生限制。上游流程与用户授权或宿主限制冲突时，说明被阻塞的动作，不静默删掉原规则，也不借“自动化”扩大权限。

当前清单含 34 项直接依赖，不等于安装了它们所有的后续技能和插件能力。[上游触发与机制核对](docs/upstream-trigger-audit.md)列出了固定来源、适用条件及已确认的安装边界。

## 一张图看完整流程

入口怎么选、每一步用哪些 Skills、什么条件调用 MCP，以及评审失败如何退回，都在这张图里。点击可放大查看。

[![完整触发架构](docs/assets/product-delivery-architecture.svg)](docs/assets/product-delivery-architecture.svg)

想看某一步内部怎么调用？查看 [8 张阶段调用链小图](docs/stage-call-chains.md)：分别说明需求、产品设计、架构、开发、测试、发布运维、运营迭代及贯穿式评审，包含 Skills / MCP 条件、交接材料与失败去向。

明确说“只评审”“不画图”“只运行已有测试”时，会按该范围处理，不因关键词误进入修改或开发。所有文档默认使用 humanizer-zh；图表与网页 UI 分开；任何阶段写代码都先满足 AOCI 条件。宿主的自动发现不由本包保证，未触发时可显式使用 `$入口名` 排查。

维护者可查看[规则与图源](docs/architecture.md)及[实际验证边界](docs/architecture-validation.md)，日常使用继续看下方安装和示例即可。

## 安装

需要 Git、Python 3.10+，以及能读取 `SKILL.md`、操作文件和运行命令的 Agent。以下安装器默认不覆盖已有内容，不安装 SDK，也不替你授权外部账号。

### 方式一：发给 Codex，让它完成安装

复制下面整段，发送给 Codex。它会安装总入口、八个独立阶段 Skill 和注册表中的全部专业 Skill 依赖，包括专项依赖；已有且可复用的技能不重复安装。

```text
请帮我安装产品交付 Skills 调用链工具：
https://github.com/TDxhfeng/product-delivery-skills

先阅读仓库的 README.md、docs/installation.md 和安装脚本，按“Codex 自动安装步骤”执行。
我授权你在当前 Codex 的实际技能目录安装 skills/product-delivery/entrypoints.json 列出的九个独立入口，以及 registry.lock.json 中全部已登记的 Skill 依赖，包括 humanizer-zh 和专项技能，不限阶段或平台。
另按 skills/product-delivery/references/aoci.md 和 skills/product-delivery/integrations.lock.json 准备并校验编码必需的 AOCI-CODE 运行时；未给出产品项目目录及初始化授权时，只准备工具，不执行 init/scan 或修改 MCP。
先检查已有技能：兼容的直接复用；同名内容、版本冲突和本地修改保留，不删除、不覆盖，不为重复安装而伪造收据。
使用仓库安装器，先预览再安装；九个入口使用 install-pack，完成后用 check-pack 核对；全部专业依赖选择 --stage all --platform all，实际写入需 --apply。若有可从其他位置复用的技能，只按 --skill 补装剩余缺项。
不要只给安装教程，请实际执行并核验。受网络、权限或环境限制时说明具体缺项，不把部分成功写成全部完成。
不修改全局 AGENTS.md，不安装无关 SDK 或 MCP，不搜集凭证，不登录账号、不购买服务。AOCI 的项目接入另按明确目录与授权执行。最后列出已安装、已复用、冲突和失败项，说明是否需要重载 Codex，并给出第一条使用示例。
```

这里的“全部 Skill 依赖”指注册表中的技能；AOCI 运行时按单独清单准备，项目接入不凭空完成。其他 SDK、MCP 与账号按具体产品需要另行准备。自动安装仍受 Codex 当前权限约束；缺少 Git/Python 或需人工授权时会停在对应步骤。

想先少装一点，可把指令中的“全部已登记的 Skill 依赖”改成“只安装 humanizer-zh，其他按当前阶段补齐”，并要求不要执行全量安装命令。

### 方式二：手动安装

以下先安装九个入口和 humanizer-zh，专业依赖后续按需补齐。

#### 1. 下载

```sh
git clone https://github.com/TDxhfeng/product-delivery-skills.git
cd product-delivery-skills
```

#### 2. 安装九个入口与文档依赖

**Codex**（默认用户技能目录）：

```sh
python skills/product-delivery/scripts/dependencies.py install-pack --dest "$HOME/.codex/skills" --apply
python skills/product-delivery/scripts/dependencies.py install --skill humanizer-zh --dest "$HOME/.codex/skills" --apply
```

**Claude Code**：

```sh
python skills/product-delivery/scripts/dependencies.py install-pack --dest "$HOME/.claude/skills" --apply
python skills/product-delivery/scripts/dependencies.py install --skill humanizer-zh --dest "$HOME/.claude/skills" --apply
```

命令可用于 PowerShell、macOS 和 Linux 常见 shell。Windows 没有 `python` 时可尝试 `py -3`。自定义 `CODEX_HOME` 或其他宿主，请把 `--dest` 改成实际技能目录；这些目录是安装示例，不代表已完成所有宿主的加载验证。

也可按 `skills/product-delivery/entrypoints.json` 将九个目录分别复制到宿主技能根目录，保持同级；每个目录保留 SKILL.md 和 agents，核心目录还须保留 references、scripts、assets 及清单。不要只复制总入口，也不要把整个仓库当成一个 Skill。已有同名冲突先保留并报告，不自动覆盖。

#### 3. 确认生效

重新加载技能或开启新会话，让 Agent 检查：

```text
请确认能发现 product-delivery、product-requirements、product-design、product-architecture、
product-development、product-review、product-testing、product-release、product-operations，
并能读取各自的 SKILL.md、中文描述和共同规则；同时确认 humanizer-zh 可用。
只检查是否可用，不创建产品文件、不安装其他依赖。
```

能读到文件不等于宿主已发现技能，需要在宿主技能列表或实际调用中确认。安装状态说明：

- `verified`：锁定来源与文件一致，可复用。
- `existing-unverified`：已有同名内容，无本安装器收据；保留并检查，不强制重装。
- `conflict`：版本或内容不同；不会自动覆盖。

手动安装后，其他专业技能可以按当前任务补齐；方式一则明确选择全量准备。遇到安装失败、版本冲突或需要更新时，再查阅文末的[安装排错资料](#进阶与维护资料)。

## 开始使用

本页包含安装与完整使用手册。下面的 `$product-*` 都是调用链入口：负责选用和衔接原技能，不是新的专业工具。复制示例并换成自己的材料即可；不需要先读 docs 里的实现文档。

**总入口选调用链，阶段入口组织当前这件事需要的原技能与工具。** 不知道从哪里开始、要组合多步或继续项目时，用 `$product-delivery`；只做需求就用 `$product-requirements`，只评审就用 `$product-review`。八个阶段都有独立目录和调用名称，不是总入口后面的文字参数；这些是编排入口，实际专业任务继续使用上游触发规则和方法。

在技能选择器输入 `$product-`，应能搜索这些入口；宿主可能同时列出其他已安装的产品技能。显示名带中文职责，实际调用使用下表中的名称。新装或更新后需重载技能或开启新会话，文件复制成功不等于当前会话已刷新。

在 Codex 对话框输入下面的示例，不是在终端运行。其他宿主使用自己的调用方式，或说“使用 product-delivery”。示例里的方括号替换为实际信息，也可以直接附上文件；已有材料不用重复填写。

### 三种用法：单步、组合、指定检查

| 模式 | 适合什么情况 | 可以直接复制 |
|---|---|---|
| 单步 | 只需要解决当前一个问题 | `$product-review 只评审这份接口设计，不重新规划产品、不改代码。` |
| 组合 | 一次完成自己选定的几个环节 | `$product-delivery 组合：$product-requirements → $product-review（需求）→ $product-design → $product-review（设计）。只做这些，前置不通过就停，不编码。` |
| 指定检查/测试 | 已有对象和预期，直接验证 | `$product-testing 只验证这个接口的重复提交、未授权访问和超时恢复，输出证据，不改业务代码。` |

也可以组合“代码评审 + 回归测试”或“架构评审 → 实施计划”。有依赖的步骤按顺序走，工作完成就停；不自动扩成全流程。检查发现问题默认只报告，只有明确授权修复才写代码。“组合”也不等于自动派子 Agent 或同时修改多个模块。

可用检查名称：**环境检查、需求检查、设计检查、架构检查、代码检查、验收测试、发布检查**。也能直接提供自己的用例或已有测试命令。

### 不知道从哪里开始

```text
$product-delivery 我想做一个产品，思路是：[描述你的想法]。
先判断当前该做哪一步，列出已有信息、关键缺项和下一步，不直接编码或发布。
```

### 八个工作入口

| 独立 Skill | 显示职责 | 用来做什么 | 示例 |
|---|---|---|---|
| `$product-requirements` | 需求规划 | 梳理问题、第一版范围、PRD 与验收条件 | [需求](#1-需求先明确做什么) |
| `$product-review` | 分阶段评审 | 检查需求、设计、架构、代码或发布条件，默认只审不改 | [评审](#2-评审需求写完就开始) |
| `$product-design` | 产品设计 | 先设计业务与用户任务，再设计本期各端体验 | [设计](#3-产品设计先产品后各端) |
| `$product-architecture` | 技术架构 | 比较语言、框架、接口、数据与部署，验证风险 | [架构](#4-架构选择技术并验证风险) |
| `$product-development` | 开发实现 | 实现增量，完成测试、代码评审和 AOCI 索引核验 | [开发](#5-开发一次完成一个可验收增量) |
| `$product-testing` | 测试验收 | 执行指定用例或验收，记录结果、证据与未测项 | [测试](#6-测试按验收条件收集证据) |
| `$product-release` | 发布运维 | 准备发布、回滚、交接，或诊断运行故障；不默认部署 | [发布与运维](#7-发布与运维上线和运行分开操作) |
| `$product-operations` | 运营迭代 | 分析使用效果、支持与反馈，安排实验和下一版 | [运营与迭代](#8-运营与迭代先看结果再决定做什么) |

总入口 `$product-delivery` 负责选择、组合和续接以上阶段。`product-release` 的“运维”管理服务运行；`product-operations` 的“运营”关注用户和产品效果，两者不混用。

下面按实际工作顺序演示。评审是贯穿流程的入口，放在需求后介绍；后续设计、架构、代码和发布仍要分别评审。

### 1. 需求：先明确做什么

**提供**：想法、目标用户、要解决的问题、时间/预算等已知约束。不知道的可以留空。

```text
$product-requirements 我的想法是 [想法]，面向 [用户]，想解决 [问题]。
梳理第一版范围、非目标、必要的产品形态和验收条件，形成需求文档。
区分事实与待验证假设，完成需求评审；有阻塞项先列出来，不进入设计或编码。
```

**调用的上游 Skills**：product-discovery、product-manager-toolkit、product-strategist。
**拿到什么**：范围、需求、验收条件和需求评审结论；通过后进入产品设计。

### 2. 评审：需求写完就开始

**提供**：待审文件或变更、对应需求、明确的版本。指出“只审不改”还是允许修复。

```text
$product-review 检查 [需求文档] 的问题依据、业务规则、异常、权限和验收条件。
只给问题、证据、严重度和结论，不修改文件；不通过时指出该退回哪一步。
```

评审对象变了，使用的专业能力也随之改变：

| 时机 | 可复制的调用 | 主要 Skills |
|---|---|---|
| 需求完成后 G1 | `$product-review 检查这份需求是否完整、可实现、可验收。` | product-manager-toolkit、product-discovery |
| 产品设计完成后 G2 | `$product-review 对照需求检查原型、分端交互、异常状态与无障碍。` | ux-researcher-designer、适用设计技能 |
| 架构实施前 G3 | `$product-review 对照需求检查技术方案、数据、安全、成本与恢复设计。` | senior-architect、senior-security、senior-devops |
| 每个开发增量 G4 | `$product-review 固定本次代码变更范围，检查正确性、迁移风险和测试。` | requesting-code-review、receiving-code-review、适用工程技能 |
| 测试与验收 G5 | `$product-review 检查测试证据是否对应候选版本，需求是否完成实际验收。` | 适用 senior-qa、verification-before-completion |
| 发布前 G6 | `$product-review 核对发布、回滚、备份、监控和权限，只检查不部署。` | senior-devops、适用 mobile-release |
| 运行复盘 G7 | `$product-review 对照目标复盘业务结果与运行问题，给下一步建议。` | product-analytics、product-strategist、senior-devops |

**拿到什么**：通过、有条件通过或不通过的结论及处理清单。自审会明确标注；评审通过不等于获得生产操作授权。

### 3. 产品设计：先产品，后各端

**提供**：通过评审的需求、本期形态与未来候选、已有原型或设计约束。

```text
$product-design 根据 [需求文档] 设计业务流程、功能结构和对象状态。
再为本期的 [形态] 设计交互、原型和异常状态；[未来形态] 只记录启动条件。
完成产品设计评审，不直接进入开发。
```

**调用的上游 Skills**：ux-researcher-designer、product-manager-toolkit；Web 按需用 frontend-design，Apple 体验按需用 apple-hig-expert。
**拿到什么**：产品设计、分形态体验和评审结论；不会拿同一张页面缩放代替各端设计。

### 4. 架构：选择技术并验证风险

**提供**：需求与设计、团队熟悉的技术、部署条件、性能/离线/安全等约束。

```text
$product-architecture 基于 [需求与设计]，比较适合的语言、框架、存储和部署方案。
写明选型依据、接口、数据与恢复方案；先验证关键技术风险，再完成架构评审。
不要默认微服务或跨端方案，也不要为未来候选预建工程。
```

**调用的上游 Skills**：senior-architect、senior-security、senior-devops；相关前后端能力按技术适用性补充。
**拿到什么**：架构、技术决策记录（ADR）、契约、风险证据与评审结论；关键风险未解决不进入对应开发。

### 5. 开发：一次完成一个可验收增量

**提供**：项目目录、已评审需求/设计/架构、本次范围。没有项目目录时先明确保存位置。

```text
$product-development 在 [项目目录] 按已确认方案实现 [本次用户任务]。
先核对前置评审和 AOCI 上下文，再拆实施计划，完成失败测试、实现、联调和代码评审。
每个编码增量结束后维护受影响索引并核验；AOCI 未就绪不静默跳过。
只做本次范围，不部署；交付运行方式、实际测试结果和未完成项。
```

**调用的上游 Skills**：writing-plans、test-driven-development、适用工程技能、代码评审技能、verification-before-completion；失败时用 systematic-debugging。
**拿到什么**：可运行增量、测试与评审记录。前端、后端、iOS、Android、HarmonyOS、桌面等的[细分调用见下文](#按工作对象调用)，不是一律套用 Web 技能。

### 6. 测试：按验收条件收集证据

**提供**：候选版本、验收条件、测试环境与设备，明确可以使用的数据和账号范围。

```text
$product-testing 对 [候选版本] 执行 [需求文档] 的验收场景。
核对权限、异常、兼容与恢复，按实际风险补充性能和安全测试。
分别列通过、失败和未测项，记录命令与环境；缺设备不冒充真机通过。
```

**调用的上游 Skills**：Web 用 webapp-testing；适用框架用 senior-qa；配合 senior-security、systematic-debugging、verification-before-completion。
**拿到什么**：测试证据、缺陷和验收状态；核心场景失败回开发，验收含糊回需求。

### 7. 发布与运维：上线和运行分开操作

**发布准备**：提供候选版本、测试结果、目标环境和恢复要求。

```text
$product-release 发布：为 [候选版本] 准备 [目标环境] 的发布方案。
核对测试、制品、迁移、备份、回滚、监控与运行责任，完成发布就绪评审。
目前只做检查和准备，不部署、不提交商店。
```

**运行排障**：提供故障现象、时间、影响范围与脱敏日志。

```text
$product-release 运维：分析 [故障现象]，先只读检查日志、指标和最近变更。
给出证据、假设、影响与处置选项，不重启、不回滚、不修改生产数据。
```

**调用的上游 Skills**：senior-devops、systematic-debugging、senior-security、verification-before-completion；手机发布按需 mobile-release，可观测性/事故按需 observability-designer、incident-commander。
**拿到什么**：发布/恢复方案或故障分析。实际发布和处置须明确目标、版本、范围与授权。

### 8. 运营与迭代：先看结果，再决定做什么

**运营分析**：提供产品目标、统计周期、脱敏数据或用户反馈。

```text
$product-operations 运营：根据 [数据或反馈] 分析用户在 [关键任务] 上遇到的问题。
先检查指标口径和数据质量，再给证据、假设和验证行动。
不直接发送用户消息、投放广告或调整价格。
```

**安排下一版**：提供复盘结论、候选需求、缺陷与资源约束。

```text
$product-operations 迭代：根据 [复盘与反馈] 排出下一版范围和非目标。
分析哪些需求、设计、架构和测试需要重开，只处理受影响的部分，不重跑整个项目。
```

**调用的上游 Skills**：product-analytics、product-strategist、product-manager-toolkit；实验、定位、定价、客户成功与客服专项按实际任务选择。
**拿到什么**：效果分析、行动/实验计划和下一版范围。证据不足先补研究，不直接加功能。

### 常用组合

组合可以从中间开始，只执行你选定的步骤，到约定位置就停。已有材料直接复用，不要求重新规划整个产品。

**需求到设计，不编码：**

```text
$product-delivery 组合：$product-requirements → $product-review（需求）→ $product-design → $product-review（设计）。
只完成这些，保留每步文件、结论和未决问题。前置不通过就停止依赖它的后续工作，不开发。
```

**代码评审加已有回归，只检查不修复：**

```text
$product-delivery 组合：$product-review 检查代码 + $product-testing 执行已有回归。
固定当前变更范围，只检查并报告，不自动修复、不提交。两项结果分别给出，不以测试通过代替审查。
```

**故障诊断到修复计划，不执行处置：**

```text
$product-delivery 组合：故障诊断 → 修复计划。
只读检查后给最小修复范围和验证方案，停在计划，不重启、不改代码。
```

**指定检查并授权修复：**

```text
$product-testing 检查并修复：验证这三个指定用例，只修复本次发现的问题。
每个修复及新增测试都先检查 AOCI，完成回归后维护索引；出现新范围或高风险操作先停下来说明。
```

更小的任务也可以直接说：`$product-design 只设计导入失败后的恢复交互，不改其他部分。` 或 `$product-delivery 组合：架构评审 → 实施计划。只做到计划，不写代码。`

### 按工作对象调用

示例中的语言与形态由项目实际选择决定。没有专属 Skill 时使用通用流程与官方工具，不假装已经具备全端开发能力。

| 对象 | 可复制的调用 | 能力与边界 |
|---|---|---|
| Web 产品设计 | `$product-design 只设计网页的导航、响应式、焦点、空/错/加载状态，不写代码。` | UX + frontend-design；先有产品业务依据 |
| 手机产品设计 | `$product-design 分别核对本期手机平台的导航、返回、权限、弱网和前后台体验，不默认所有平台一致。` | UX；Apple 用 HIG，其他查对应规范 |
| 桌面产品设计 | `$product-design 只设计多窗口、快捷键、文件拖放、离线和更新体验，不规划未需要的手机端。` | UX + 目标 OS/客户端规范 |
| 前端开发 | `$product-development 按已确认原型实现这个用户任务及异常状态，先检查 AOCI，包含组件/交互测试，不部署。` | 适用 senior-frontend 或实际框架工具 |
| 后端开发 | `$product-development 按已评审契约实现接口、权限、幂等和迁移，先使用 AOCI，包含契约与集成测试。` | senior-backend + TDD + 实际语言/存储 |
| iOS | `$product-development 只实现本期 iOS 任务，先用 AOCI，再核对原生或跨端选型、SDK、签名和设备条件，未测项明确列出。` | 架构/TDD + Apple 官方工具；构建条件独立核对 |
| Android | `$product-development 实现已确认 Android 任务，先使用 AOCI，检查系统权限、返回和后台约束，分别记录模拟器与真机结果。` | 实际 Android 工具链，不套 Web 测试结论 |
| HarmonyOS | `$product-development 按本期鸿蒙版本和设备实现任务，每个增量使用 AOCI；核对 ArkTS/ArkUI、生命周期和对应设备，不把 APK 结果当鸿蒙验证。` | 实际 DevEco/SDK/设备，缺环境标未测 |
| 桌面客户端 | `$product-development 按选定技术完成桌面任务，先检查 AOCI，验证文件权限、安装和升级，不提前加入未来端。` | 目标 OS 与所选原生/跨端工具 |
| React Native / Flutter | `$product-architecture 先判断该项目是否适合跨端，再决定是否使用；不要因技能已安装就直接选框架。` | RN 有登记专项工程能力；Flutter 用官方工具，不假称同一技能覆盖 |
| API / CLI / 插件 | `$product-review 只检查这个 API 或命令的输入、权限、错误和兼容契约，不强制设计图形页面。` | 对应契约/宿主规范，按需架构与安全 |
| 文档生成 | `$product-delivery 导出文档：整理已确认的需求与接口说明，保留编号、代码与条件，输出可编辑文档并检查。` | Markdown 或实际宿主文档工具；不改扩展名冒充导出 |

### 指定测试怎么说清楚

```text
$product-testing 验收测试：对象是 [版本/环境]，只测以下场景：
1. 未登录访问受保护接口，应拒绝且不泄露数据。
2. 相同业务请求重复提交，应满足已确认的幂等规则。
3. 下游超时，应按契约返回错误且不留下不一致数据。
使用隔离账号和数据；只执行已有测试或直接验证，不写业务代码、不操作生产。
逐项列预期、实际结果、证据与通过/失败/阻塞/不适用。没有环境就报告阻塞，不写通过。
```

这些预期是示例，应换成项目已确认的契约。若还没有测试实现，先说明能否直接验证；新增测试代码前要有授权及就绪的 AOCI。执行用户给定的命令前检查目标和副作用，不能因叫“测试”就运行破坏性生产操作。

### 辅助操作：检查环境、继续、导出文档

**检查环境，不安装：**

```text
$product-delivery 检查环境：按本次 [阶段与产品形态] 检查 Skills、运行时、SDK、设备和 MCP。
列出可复用项与缺项，只读检查，不安装、不登录账号。
```

**接续项目，不从头来：**

```text
$product-delivery 继续：读取 [项目目录] 的规则、进度和交付物，核对当前版本与测试。
告诉我已经完成什么、卡在哪里，从下一项可执行工作继续，不重做有效结果。
```

**生成交付文档，不改业务决定：**

```text
$product-delivery 导出文档：把 [已确认文档] 整理为 [Markdown / Word / PDF]。
保留需求编号、验收条件、代码和数据；导出后打开检查。
缺少对应工具时先说明，不能只改扩展名冒充转换。
```

不必在命令中重复点名 humanizer-zh；只说 `$product-delivery 导出文档` 也会应用共同文档规则，再确认要导出的材料和格式。所有文档性输出统一使用 humanizer-zh；导出工具、SDK 和 MCP 是否可用要另行检查，不因为 Skill 已安装就默认存在。

### 到底有哪些 Skills？

本项目包含 **1 个总入口 + 8 个独立阶段 Skill + 34 个已登记的专业 Skill 依赖**；其中 10 个是按任务选用的专项依赖。另有编码必需的 **AOCI-CODE CLI/MCP**，不冒充普通 Skill。安装齐全不等于每次调用全部能力。总入口与阶段入口共用规则，直接调用阶段也不会跳过 humanizer-zh、AOCI 或权限检查。

各入口的主要 Skills 已列在上方示例里，按工作对象选用即可。只有要检查具体来源、锁定版本或安装筛选时，才需要文末的依赖清单。

如果只想点名使用某个专业能力，仍可以通过总入口说明，例如：`$product-architecture 请用 senior-architect 检查这份数据同步方案，不改文件。` 这样能保留本项目的文档、评审和进度规则。

## 工作怎样推进

```text
想法与验证 → 产品规划 → 需求 → 需求评审
→ 产品设计与评审 → 架构与评审
→ 增量开发与代码评审 → 测试与业务验收
→ 发布就绪评审 → 发布与交接
→ 运营 + 运维 → 复盘、迭代，必要时迁移或下线
```

八个入口背后展开为 20 个工作环节。测试、安全与运营准备会提前参与；评审不通过就回到具体问题，不带着阻塞项继续，也不要求一律从头开始。

小产品可以压缩文档和会议，风险高的项目增加相应验证。这是一套参考行业实践整理的可裁剪流程，不是某个标准的认证实施。

### 20 个环节都可以怎么调用

八个入口是日常用法；需要更细地指定某一环节时，展开下表直接复制。无需跳转，也不必把所有环节都做一遍。

<details>
<summary>展开 20 个环节：输入、调用示例、交付与下一步</summary>

以下例子是使用模板，不表示已有这些文件或完成了这些验证。把“这份”“本期”等替换为当前材料，也可以直接附文件。只选需要的行，不必全抄。

| 环节 | 你需要提供 | 可复制的调用 | 交付 / 下一步 |
|---|---|---|---|
| 01 机会与问题 | 想法、用户与场景 | `$product-requirements 先把这个想法整理为用户、场景、问题、替代方案和价值假设，不扩成方案。` | 问题简报；不足则补资料 |
| 02 发现与验证 | 假设、已有研究或数据 | `$product-requirements 找出最需要验证的假设，设计低成本验证与停止条件，不编访谈结果。` | 假设与验证计划；有授权才开展实际研究 |
| 03 产品规划 | 验证结果、资源约束 | `$product-requirements 确定第一版范围、非目标和产品形态，把本期实现与未来候选分开。` | 范围、路线图、启动条件 |
| 04 需求规格 | 规则、角色与流程 | `$product-requirements 把确认的范围写成 PRD，补齐权限、状态、异常、非功能约束和验收条件。` | 可检查需求，进入 G1 |
| 05 需求评审 G1 | PRD 与证据 | `$product-review 做需求检查，列出遗漏、矛盾和不可验收项，只评审不改文件。` | 结论；不通过回需求/研究 |
| 06 产品设计 | 已评审需求 | `$product-design 先设计功能结构、业务流程、对象状态和主任务，不先画各端页面。` | 产品层设计 |
| 07 分形态体验与 G2 | 本期形态与产品设计 | `$product-delivery 组合：为本期各形态设计原型与异常状态，再做设计评审；不开发未来候选。` | 分端体验及 G2 |
| 08 技术方案与验证 | 需求/设计与技术约束 | `$product-architecture 比较语言、框架、数据和部署方案，先列关键风险；需要 PoC 时每次编码使用 AOCI。` | ADR、契约与真实风险证据 |
| 09 架构评审 G3 | 方案、契约、PoC 结果 | `$product-review 检查架构的安全、兼容、一致性、成本和恢复，关键风险未解决不得放行。` | 结论；失败回方案或需求/设计 |
| 10 交付准备 | 已评审范围、仓库、资源 | `$product-development 先拆可验收任务，检查环境、AOCI、CI 和测试策略，只交准备清单与计划。` | 任务、依赖、环境/接入缺项 |
| 11 增量实现与 G4 | 一个明确任务 | `$product-development 只实现这一个增量，先检查 AOCI，再做 TDD 和代码评审，结束维护索引并核验，不部署。` | 增量、测试、G4 与索引状态 |
| 12 系统与风险测试 | 版本、环境、用例 | `$product-testing 按这份矩阵跑集成、异常、权限和恢复场景，新增测试代码先走 AOCI，未测项明确列出。` | 实际报告和缺陷 |
| 13 业务验收 G5 | 需求验收与测试证据 | `$product-review 核对测试版本和需求覆盖，整理业务验收清单；未获业务方验收不能写已验收。` | G5 或待验收项 |
| 14 发布准备与 G6 | 制品、环境、测试报告 | `$product-release 发布：做发布检查，核对迁移、备份、回滚、监控、责任和授权，只检查不执行部署。` | 发布/恢复方案、G6 |
| 15 发布与交接 | 明确版本、目标及授权 | `$product-release 发布：在已确认的授权范围内执行本次发布，按预案观察业务与技术指标，达到停止条件即停。` | 实际发布/交接证据；仍需真实授权依据 |
| 16 产品运营与支持 | 指标、反馈、工单 | `$product-operations 运营：先核对数据质量，再分析首次任务失败和支持问题，给验证行动，不发消息或投放。` | 分析与行动/实验 |
| 17 技术运维与响应 | 影响、时间、日志 | `$product-release 运维：只读分析本次故障，给根因假设和恢复选项，不重启、不改数据；后续修复代码必须走 AOCI。` | 证据与处置建议 |
| 18 运行复盘 G7 | 业务结果、SLO、事件 | `$product-review 对照产品目标和运行目标复盘，区分已证实原因与假设，把改进行动分配到对应入口。` | G7 与改进责任 |
| 19 持续迭代 | 复盘、候选需求、技术债 | `$product-operations 迭代：排序下一版范围并分析影响，只重开受影响的需求、设计、架构和测试。` | 新范围及受影响检查点 |
| 20 迁移与退出 | 退出目标、使用者/依赖 | `$product-delivery 组合：先规划迁移与下线，再评审数据、通知、依赖和回退安排；不删除数据、不停服务。` | 退出方案与评审；实际执行另授权 |

</details>

## 每个编码增量都使用 AOCI-CODE

不只开发入口：架构 PoC、修 bug、重构、测试脚本和运维修复，只要写代码，就先取得 AOCI 的有效项目上下文；代码与测试稳定后维护索引并核验。代码通过和索引对齐分别记录，不能互相代替。

AOCI-CODE 提供 CLI/MCP，没有普通 SKILL.md。先准备已校验的运行时，明确产品项目目录和授权后再初始化、连接并建设索引。未就绪时停止代码写入，仍可做只读分析；只运行已有测试无需为此改代码或初始化项目。CLI 负责准备和校验，不能代替 MCP 的上下文读取与索引维护。

### 第一次准备编码时

把已确认的项目绝对路径填入下面示例，再发给 Agent。它会按项目实际情况检查和接入，不会因为主 Skill 装好了就假定 AOCI 已可用。

```text
$product-delivery 为 [产品项目绝对路径] 准备 AOCI MCP。
我授权在这个项目内完成必要的初始化和接入；先检查已有配置、索引与基线，保留备份，不覆盖自定义内容，不强制重扫已有基线。
按本技能锁定版本核验运行时，不改全局配置、不启用可选 hooks、不扩大扫描范围。
确认宿主实际发现 AOCI 工具，按实时规则完成必要的首次索引建设并核验。
需要我重载会话或补授权时说明；未就绪就报告缺项，不开始业务编码。
```

已有可用接入就复用，无需每次初始化。实际编码时，每个增量仍要读取上下文、维护受影响索引，并分别报告测试与索引状态。初始化成功不等于首次语义索引已完成；工具接入也不等于产品已经测试通过。

## 文档、工具与权限

所有文档性输出统一经过 **humanizer-zh**：保留事实、验收条件和完成状态，减少空话；代码、配置、数据与原始日志不润色。

默认使用本地文件、终端、Git 和项目工具。GitHub、Figma、Playwright、Sentry 等 MCP 按需连接，不是必装项；编码时的 AOCI MCP 是例外，必须先就绪。缺少服务可用已有 CLI 或脱敏材料替代；确实无法完成时说明缺项，不冒充已验证。

不会自动改全局规则、覆盖已有技能、购买服务、发布营销内容、修改生产数据或提交商店。专业依赖按固定版本安装，来源与许可保留。

## 画流程图、架构图和原型

**画图用 diagram-design；网页 UI 用 UI/UX Pro Max；可交互原型默认用 [huashu-design](https://github.com/alchaincyf/huashu-design)。** 不需要增加入口，描述当前要做的事即可。只有明确要求用 Figma 时，才为本次原型切换提供方。

| 想做什么 | 直接这样说 | 背后使用 |
|---|---|---|
| 业务流程、泳道、状态图 | `$product-requirements 把这份需求画成横向流程图，包含失败和人工处理分支。` | 产品技能 + diagram-design |
| 网页界面 | `$product-design 设计这份需求对应的网页 UI，先做布局、视觉和状态规范，不写代码。` | ux-researcher-designer + ui-ux-pro-max |
| 手机或桌面体验 | `$product-design 设计本期手机端核心任务和状态，不直接套用网页布局。` | UX/产品技能 + 对应形态规范 |
| 默认可交互原型 | `$product-design 按这份需求做可点击原型，先给方向让我选，再实现并验证关键点击路径，文件放在 [项目目录]。` | huashu-design；UX/产品技能提供业务依据 |
| 指定 Figma 原型 | `$product-design 这次使用 Figma，在我授权的 [文件链接] 中做可点击原型，先检查实际工具能力。` | Figma MCP；不自动改全局默认 |
| 架构、时序、数据关系图 | `$product-architecture 从当前代码画系统总览和登录时序，保留图源，未知关系单独标注。` | senior-architect + diagram-design |
| 方案对比图 | `$product-architecture 把两种部署方案画成对比图，说明变化，不部署。` | senior-architect + diagram-design |
| 图稿评审 | `$product-review 对照这版需求和架构评审这些图，检查遗漏、矛盾和异常分支，不改图。` | 对应专业技能 + 图源与基线 |
| 原型交互检查 | `$product-testing 只检查这个可点击原型的登录、返回和失败重试，保留证据，不改代码。` | 浏览器 / Playwright；设备行为用对应环境 |
| 部署与恢复图 | `$product-release 按测试环境画部署拓扑和恢复流程，不连接或修改生产。` | senior-devops + diagram-design |

可以只做一步，也可以组合：

```text
$product-delivery 组合：需求流程图 → 需求评审 → 网页 UI 设计 → 设计评审。
流程图用 diagram-design，网页 UI 用 UI/UX Pro Max。
只做到设计；评审不通过就回对应步骤，不继续开发。
```

diagram-design 已进入全量 Skill 安装；只准备画图能力，可以说：

```text
$product-delivery 检查画图环境，安装缺少的 diagram-design。
先预览，已有兼容的复用，不覆盖本地修改。
检查自带校验、导出脚本和浏览器依赖，不接云端画图服务。
```

新项目首次出图会确认使用默认风格还是已有品牌。图稿通常交付可编辑 HTML / 内联 SVG；需要 PNG、SVG 或 PDF 时明确格式。缺少视觉检查环境会标“未视觉验证”，不会把脚本通过当成图已看过。

### 可点击原型怎么用

全量安装已包含 huashu-design；已有调用链、只需补装原型技能时，在仓库目录执行（默认保留已有同名内容）：

```sh
python skills/product-delivery/scripts/dependencies.py install --skill huashu-design --dest "$HOME/.codex/skills"
python skills/product-delivery/scripts/dependencies.py install --skill huashu-design --dest "$HOME/.codex/skills" --apply
```

第一条预览，第二条安装；其他宿主改为实际技能目录。安装器同时检查必需的 humanizer-zh，已有无收据版本会保留并提示核对。这里安装的是 Skill 与自带资源；Python、浏览器等运行依赖按任务检查，不安装 Figma 或修改 MCP。

```text
$product-design 做这个 App 的可交互原型，能切换页面、返回、打开弹层；先让我选设计方向，文件放在 [项目目录]。
$product-delivery 组合：按现有需求做网页交互原型，再检查关键路径，只做到原型验收。
$product-design 这次使用 Figma，在 [文件链接] 中做原型，不改默认工具。
$product-testing 只检查 [原型文件或链接] 的页面跳转、返回和弹层关闭，不修改。
```

- **不指定工具**：调用 huashu-design，交付可在浏览器中操作的 HTML 与必要资源、打开方式和检查结果；不是只给一张图片。App 原型不等于原生 App 工程。
- **先选方向**：保留上游的六个候选、三个设计方向及用户选择环节，不跳过直接定稿。继续已选方向或用户明确要求跳过时，按上游允许的例外处理。
- **指定 Figma**：“用 Figma”“使用 figema”“用菲格玛”都可表达本次切换；要求编辑指定 Figma 文件也走该路径。“不用 Figma”或引用中的关键词不触发。需有支持相应操作的 MCP 与文件权限；缺能力先说明，不假装已经接通或已创建原型。
- **只要方案**：明确“不编码、只做交互说明”时，不生成 HTML/JS，也不声称交付了可点击原型。实现原型代码仍须先满足 AOCI。
- **保留原技能机制**：读取 huashu-design 原始规则、形态引用、能力探测和已有偏好/经验；写入长期记忆须有明确授权，安装本身不代表开启自动学习、hook 或升级。

### 原型不是生成文件就结束

要求“做可交互原型”且没有另设停止点时，入口会按下面的规则衔接；不必逐个报出上游 Skill 名称：

| 顺序 | 调用链入口与能力 | 怎么判断完成 |
|---|---|---|
| ① 制作 | product-design → huashu-design；明确指定时用 Figma | 先确认设计方向，再交付可访问的原型、版本和交互清单 |
| ② 操作验证 | product-testing → 适用 webapp-testing + 浏览器/已有 Playwright | 真正操作主要任务、跳转、返回、取消和适用异常，逐项留证据；不只截图 |
| ③ 设计评审 | product-review → UX/产品技能及对应形态规范 | 对照同版本需求、原型和操作证据做 G2；无独立评审者标自审 |

点不动、跳错或状态异常，回设计修复并复测；业务规则有问题，回需求。关键证据缺失不放行。**生成完成、操作通过、设计评审通过分别记录**，均不代表真实产品已开发或验收。这里是 Agent 应执行的调用规则，不保证所有宿主都已实测自动衔接。

```text
$product-delivery 组合：按这份需求制作可交互原型 → 实际操作验证 → G2 设计评审。
使用默认工具，目录是 [项目目录]；允许修复本次原型问题并复测，只做到原型验收，不开发正式产品。
```

只要某一部分，也可以单独用 `$product-design`、`$product-testing` 或 `$product-review`。明确“只方案、只方向、只测试、只评审、不修改”时，以你的范围为准；返工建议不自动变成修改授权。

Figma 不是默认原型或画流程图的前提。图表、页面设计稿、可点击原型和真实产品分别验证；文档与评审报告默认 humanizer-zh，不必重复点名。维护者可查看[接入规则](skills/product-delivery/references/dependencies.md#ui-与原型接入)。

## 常见问题

**为什么只看到旧显示名 Product Delivery，没看到其他入口？** 可能仍安装旧版或只用了 `install-self`。新版用 `install-pack` 安装九个入口、`check-pack` 对照源码检查，再重载宿主。已有版本冲突先备份并明确更新，不能直接覆盖。

**需要每次走完整流程吗？** 不需要。指定入口或恢复进度即可，先补当前真正缺少的依据。

**能做哪些产品？** 不预设产品形态白名单。能否实现、构建和发布，要看实际技术、工具与环境；流程可分派不等于所有平台已经实测。

**只有一个人也能用吗？** 可以合并角色和文档，但自审要标为自审，不能写成独立评审或真实用户验收。

**已有 Skills 会重复安装吗？** 已验证版本复用；同名无收据或版本冲突保留，不自动替换。宿主插件里的技能需先通过宿主发现。

**没有 MCP 能用吗？** 可以做需求、设计、文档、只读评审和已有测试执行；涉及代码写入先接通必需的 AOCI。其他外部连接按任务需要准备。

**已经验证到哪一步？** 已有安装器测试、隔离安装和文档场景检查记录；这不代表已替你完成真实产品的全端测试、云部署或商店上架。具体证据在文末验证记录中。

## 项目与贡献

**项目发起与维护：[TDxhfeng](https://github.com/TDxhfeng)**。调用链的使用方式与编排规则由维护者维护；代码与文档使用 Codex 辅助完成。

欢迎通过 Issue 或 PR 提出具体问题，说明场景、预期、实际结果和验证方式。公开仓库不授予写入或合并权限；是否合并由维护者决定。

## 进阶与维护资料

日常安装与使用看上面的内容即可。排错、了解内部规则或参与维护时，再查以下资料：

| 你要了解什么 | 资料 |
|---|---|
| 安装失败、冲突、更新与恢复 | [安装指南](docs/installation.md) |
| 各 Skill 的来源、版本与适用边界 | [依赖清单](docs/skills-catalog.md) · [上游触发核对](docs/upstream-trigger-audit.md) · [依赖安装与工具接入](skills/product-delivery/references/dependencies.md) |
| AOCI 的锁定版本、工具契约、许可与初始化细节 | [AOCI 接入规则](skills/product-delivery/references/aoci.md) |
| 流程背后的路由和调用关系 | [横向架构图](docs/architecture.md) · [完整流程定义](docs/process.md) · [实现方案](docs/design.md) |
| Agent 如何执行各阶段与失败处理 | [阶段规则](skills/product-delivery/references/stages.md) · [单步与组合规则](skills/product-delivery/references/usage-modes.md) · [评审规则](skills/product-delivery/references/reviews.md) |
| 产品形态、分端设计、运营与运维规则 | [产品形态与设计](skills/product-delivery/references/platforms.md) · [运营与运维](skills/product-delivery/references/operations.md) |
| 九入口改造、安装验证与边界 | [独立入口实施记录](docs/entrypoints-plan.md) |
| 实际验证范围和维护历史 | [验证记录](docs/usage-aoci-validation.md) · [CI 结果](https://github.com/TDxhfeng/product-delivery-skills/actions) · [维护记录](docs/lifecycle-update.md) |
| 图表与原型的验证边界 | [当前架构验证](docs/architecture-validation.md) · [原依赖迁移记录](docs/diagram-design-migration.md) |
| 第三方来源和许可 | [来源与致谢](THIRD_PARTY_NOTICES.md) |

维护者可运行回归检查：

```sh
python -m unittest discover -s tests -v
```

本仓库自有的编排规则、安装辅助和文档采用 [MIT](LICENSE)。第三方依赖保留各自许可证，不因被本项目使用而改变归属。
