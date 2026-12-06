# Product Delivery

**把一个想法，推进成可交付、可运营的产品。**

Product Delivery 是面向 AI 编程助手的产品工作流 Skill。它帮助你梳理需求、设计产品、作出技术决策，完成开发、评审和验收，并继续处理上线后的运营、运维与迭代。

你不必一开始就确定做网页、App 还是桌面客户端。先判断产品需要什么，再安排本期实现和未来方向。已有项目也可以从当前问题继续，不用重新走一遍流程。

[安装](#安装) · [开始使用](#开始使用) · [使用列表](#八个工作入口) · [完整流程](docs/process.md) · [架构与调用图](docs/architecture.md)

## 它能帮你做什么

- **把想法说清楚**：找到要解决的问题，确定第一版范围、非目标和验收条件。
- **先设计产品，再设计各端体验**：梳理业务与用户任务，再按需要设计网页、手机、桌面或其他形态。
- **让决策有依据**：记录选型、风险和取舍，避免一开始就铺开所有平台或过度设计。
- **在该评审的时候评审**：需求之后就检查；产品设计、架构、代码和发布各有检查点。
- **把交付接到运营上**：上线后继续分析使用效果、处理反馈、维护服务，决定下一版做什么。
- **留得下进度，也接得上工作**：保留确认、版本、交付物和测试证据；有变化只重做受影响的部分。

这是一套由 Agent 执行的工作规则，不是自动开发并上架产品的承诺。关键决策仍由你确认，结果以实际验证为准。

## 安装

需要 Git、Python 3.10+，以及能读取 `SKILL.md`、操作文件和运行命令的 Agent。以下安装器默认不覆盖已有内容，不安装 SDK，也不替你授权外部账号。

### 方式一：发给 Codex，让它完成安装

复制下面整段，发送给 Codex。它会安装主 Skill 和注册表中的全部 Skill 依赖，包括专项依赖；已有且可复用的技能不重复安装。

```text
请帮我安装 Product Delivery：
https://github.com/TDxhfeng/product-delivery-skills

先阅读仓库的 README.md、docs/installation.md 和安装脚本，按“Codex 自动安装步骤”执行。
我授权你在当前 Codex 的实际技能目录安装 product-delivery，以及 registry.lock.json 中全部已登记的 Skill 依赖，包括 humanizer-zh 和专项技能，不限阶段或平台。
另按 skills/product-delivery/references/aoci.md 和 skills/product-delivery/integrations.lock.json 准备并校验编码必需的 AOCI-CODE 运行时；未给出产品项目目录及初始化授权时，只准备工具，不执行 init/scan 或修改 MCP。
先检查已有技能：兼容的直接复用；同名内容、版本冲突和本地修改保留，不删除、不覆盖，不为重复安装而伪造收据。
使用仓库安装器，先预览再安装；全部依赖选择 --stage all --platform all，实际写入需 --apply。若有可从其他位置复用的技能，只按 --skill 补装剩余缺项。
不要只给安装教程，请实际执行并核验。受网络、权限或环境限制时说明具体缺项，不把部分成功写成全部完成。
不修改全局 AGENTS.md，不安装无关 SDK 或 MCP，不搜集凭证，不登录账号、不购买服务。AOCI 的项目接入另按明确目录与授权执行。最后列出已安装、已复用、冲突和失败项，说明是否需要重载 Codex，并给出第一条使用示例。
```

这里的“全部 Skill 依赖”指注册表中的技能；AOCI 运行时按单独清单准备，项目接入不凭空完成。其他 SDK、MCP 与账号按具体产品需要另行准备。自动安装仍受 Codex 当前权限约束；缺少 Git/Python 或需人工授权时会停在对应步骤。

想先少装一点，可把指令中的“全部已登记的 Skill 依赖”改成“只安装 humanizer-zh，其他按当前阶段补齐”，并要求不要执行全量安装命令。

### 方式二：手动安装

以下先安装主 Skill 和 humanizer-zh，专业依赖后续按需补齐。

#### 1. 下载

```sh
git clone https://github.com/TDxhfeng/product-delivery-skills.git
cd product-delivery-skills
```

#### 2. 安装主技能与文档依赖

**Codex**（默认用户技能目录）：

```sh
python skills/product-delivery/scripts/dependencies.py install-self --dest "$HOME/.codex/skills" --apply
python skills/product-delivery/scripts/dependencies.py install --skill humanizer-zh --dest "$HOME/.codex/skills" --apply
```

**Claude Code**：

```sh
python skills/product-delivery/scripts/dependencies.py install-self --dest "$HOME/.claude/skills" --apply
python skills/product-delivery/scripts/dependencies.py install --skill humanizer-zh --dest "$HOME/.claude/skills" --apply
```

命令可用于 PowerShell、macOS 和 Linux 常见 shell。Windows 没有 `python` 时可尝试 `py -3`。自定义 `CODEX_HOME` 或其他宿主，请把 `--dest` 改成实际技能目录；这些目录是安装示例，不代表已完成所有宿主的加载验证。

不想运行主技能安装脚本？也可以把仓库里的 `skills/product-delivery` 整个目录复制到宿主的技能目录，保留 scripts、references、assets 和注册表，再安装 humanizer-zh。已有同名目录先检查，不直接覆盖。不要把整个仓库当成一个 Skill 复制进去。

#### 3. 确认生效

重新加载技能或开启新会话，让 Agent 检查：

```text
请确认能读取 product-delivery 和 humanizer-zh 的 SKILL.md。
只检查是否可用，不创建产品文件、不安装其他依赖。
```

能读到文件不等于宿主已发现技能，需要在宿主技能列表或实际调用中确认。安装状态说明：

- `verified`：锁定来源与文件一致，可复用。
- `existing-unverified`：已有同名内容，无本安装器收据；保留并检查，不强制重装。
- `conflict`：版本或内容不同；不会自动覆盖。

手动安装后，其他专业技能可以按当前任务补齐；方式一则明确选择全量准备。详细步骤、更新与故障处理见 [安装指南](docs/installation.md)。

## 开始使用

**日常只需要记住一个 Skill：`$product-delivery`。** 后面的“需求、产品设计、架构”等是工作入口，不是八个另外安装的技能。专业 Skills 由它按任务选择，你不必先背完名称。

在 Codex 对话框输入下面的示例，不是在终端运行。其他宿主使用自己的调用方式，或说“使用 product-delivery”。示例里的方括号替换为实际信息，也可以直接附上文件；已有材料不用重复填写。

### 三种用法：单步、组合、指定检查

| 模式 | 适合什么情况 | 可以直接复制 |
|---|---|---|
| 单步 | 只需要解决当前一个问题 | `$product-delivery 单步：只评审这份接口设计，不重新规划产品、不改代码。` |
| 组合 | 一次完成自己选定的几个环节 | `$product-delivery 组合：需求 → 需求评审 → 产品设计 → 设计评审。只做这些，前置不通过就停，不编码。` |
| 指定检查/测试 | 已有对象和预期，直接验证 | `$product-delivery 检查：只验证这个接口的重复提交、未授权访问和超时恢复，输出证据，不改业务代码。` |

也可以组合“代码评审 + 回归测试”或“架构评审 → 实施计划”。有依赖的步骤按顺序走，工作完成就停；不自动扩成全流程。检查发现问题默认只报告，只有明确授权修复才写代码。

可用检查名称：**环境检查、需求检查、设计检查、架构检查、代码检查、验收测试、发布检查**。也能直接提供自己的用例或已有测试命令。[模式与检查规则](skills/product-delivery/references/usage-modes.md)

### 不知道从哪里开始

```text
$product-delivery 我想做一个产品，思路是：[描述你的想法]。
先判断当前该做哪一步，列出已有信息、关键缺项和下一步，不直接编码或发布。
```

### 八个工作入口

| 你要做什么 | 输入的入口 | 主要交付 | 示例位置 |
|---|---|---|---|
| 整理想法、范围与需求 | `需求` | 问题依据、第一版范围、PRD、验收条件 | [需求示例](#1-需求先明确做什么) |
| 检查需求、设计、架构、代码或发布条件 | `评审` | 带证据的问题、结论与退回点 | [评审示例](#2-评审需求写完就开始) |
| 设计业务与各端使用体验 | `产品设计` / `设计` | 产品流程、分形态原型、异常状态 | [设计示例](#3-产品设计先产品后各端) |
| 决定技术方案与语言 | `架构` | 选型、ADR、接口、数据、风险验证 | [架构示例](#4-架构选择技术并验证风险) |
| 实现可运行功能 | `开发` | 计划、代码、测试、代码评审 | [开发示例](#5-开发一次完成一个可验收增量) |
| 验证功能和质量 | `测试` | 用例、实际结果、缺陷、未测项 | [测试示例](#6-测试按验收条件收集证据) |
| 准备上线或维护服务 | `发布` / `发布与运维` / `运维` | 发布/恢复方案、运行手册、故障记录 | [发布与运维示例](#7-发布与运维上线和运行分开操作) |
| 分析使用效果、安排下一版 | `运营` / `运营与迭代` / `迭代` | 数据分析、行动/实验、下一版范围 | [运营与迭代示例](#8-运营与迭代先看结果再决定做什么) |

下面按实际工作顺序演示。评审是贯穿流程的入口，放在需求后介绍；后续设计、架构、代码和发布仍要分别评审。

### 1. 需求：先明确做什么

**提供**：想法、目标用户、要解决的问题、时间/预算等已知约束。不知道的可以留空。

```text
$product-delivery 需求：我的想法是 [想法]，面向 [用户]，想解决 [问题]。
梳理第一版范围、非目标、必要的产品形态和验收条件，形成需求文档。
区分事实与待验证假设，完成需求评审；有阻塞项先列出来，不进入设计或编码。
```

**主要 Skills**：product-discovery、product-manager-toolkit、product-strategist。
**拿到什么**：范围、需求、验收条件和需求评审结论；通过后进入产品设计。

### 2. 评审：需求写完就开始

**提供**：待审文件或变更、对应需求、明确的版本。指出“只审不改”还是允许修复。

```text
$product-delivery 评审：检查 [需求文档] 的问题依据、业务规则、异常、权限和验收条件。
只给问题、证据、严重度和结论，不修改文件；不通过时指出该退回哪一步。
```

评审对象变了，使用的专业能力也随之改变：

| 时机 | 可复制的调用 | 主要 Skills |
|---|---|---|
| 需求完成后 G1 | `$product-delivery 评审：检查这份需求是否完整、可实现、可验收。` | product-manager-toolkit、product-discovery |
| 产品设计完成后 G2 | `$product-delivery 评审：对照需求检查原型、分端交互、异常状态与无障碍。` | ux-researcher-designer、适用设计技能 |
| 架构实施前 G3 | `$product-delivery 评审：对照需求检查技术方案、数据、安全、成本与恢复设计。` | senior-architect、senior-security、senior-devops |
| 每个开发增量 G4 | `$product-delivery 评审：固定本次代码变更范围，检查正确性、迁移风险和测试。` | requesting-code-review、receiving-code-review、适用工程技能 |
| 测试与验收 G5 | `$product-delivery 评审：检查测试证据是否对应候选版本，需求是否完成实际验收。` | 适用 senior-qa、verification-before-completion |
| 发布前 G6 | `$product-delivery 评审：核对发布、回滚、备份、监控和权限，只检查不部署。` | senior-devops、适用 mobile-release |
| 运行复盘 G7 | `$product-delivery 评审：对照目标复盘业务结果与运行问题，给下一步建议。` | product-analytics、product-strategist、senior-devops |

**拿到什么**：通过、有条件通过或不通过的结论及处理清单。自审会明确标注；评审通过不等于获得生产操作授权。

### 3. 产品设计：先产品，后各端

**提供**：通过评审的需求、本期形态与未来候选、已有原型或设计约束。

```text
$product-delivery 产品设计：根据 [需求文档] 设计业务流程、功能结构和对象状态。
再为本期的 [形态] 设计交互、原型和异常状态；[未来形态] 只记录启动条件。
完成产品设计评审，不直接进入开发。
```

**主要 Skills**：ux-researcher-designer、product-manager-toolkit；Web 按需用 frontend-design，Apple 体验按需用 apple-hig-expert。
**拿到什么**：产品设计、分形态体验和评审结论；不会拿同一张页面缩放代替各端设计。

### 4. 架构：选择技术并验证风险

**提供**：需求与设计、团队熟悉的技术、部署条件、性能/离线/安全等约束。

```text
$product-delivery 架构：基于 [需求与设计]，比较适合的语言、框架、存储和部署方案。
写明选型依据、接口、数据与恢复方案；先验证关键技术风险，再完成架构评审。
不要默认微服务或跨端方案，也不要为未来候选预建工程。
```

**主要 Skills**：senior-architect、senior-security、senior-devops；相关前后端能力按技术适用性补充。
**拿到什么**：架构、技术决策记录（ADR）、契约、风险证据与评审结论；关键风险未解决不进入对应开发。

### 5. 开发：一次完成一个可验收增量

**提供**：项目目录、已评审需求/设计/架构、本次范围。没有项目目录时先明确保存位置。

```text
$product-delivery 开发：在 [项目目录] 按已确认方案实现 [本次用户任务]。
先核对前置评审和 AOCI 上下文，再拆实施计划，完成失败测试、实现、联调和代码评审。
每个编码增量结束后维护受影响索引并核验；AOCI 未就绪不静默跳过。
只做本次范围，不部署；交付运行方式、实际测试结果和未完成项。
```

**主要 Skills**：writing-plans、test-driven-development、适用工程技能、代码评审技能、verification-before-completion；失败时用 systematic-debugging。
**拿到什么**：可运行增量、测试与评审记录。前端、后端、iOS、Android、HarmonyOS、桌面等的[细分调用见使用手册](docs/usage.md#按工作对象调用)，不是一律套用 Web 技能。

### 6. 测试：按验收条件收集证据

**提供**：候选版本、验收条件、测试环境与设备，明确可以使用的数据和账号范围。

```text
$product-delivery 测试：对 [候选版本] 执行 [需求文档] 的验收场景。
核对权限、异常、兼容与恢复，按实际风险补充性能和安全测试。
分别列通过、失败和未测项，记录命令与环境；缺设备不冒充真机通过。
```

**主要 Skills**：Web 用 webapp-testing；适用框架用 senior-qa；配合 senior-security、systematic-debugging、verification-before-completion。
**拿到什么**：测试证据、缺陷和验收状态；核心场景失败回开发，验收含糊回需求。

### 7. 发布与运维：上线和运行分开操作

**发布准备**：提供候选版本、测试结果、目标环境和恢复要求。

```text
$product-delivery 发布：为 [候选版本] 准备 [目标环境] 的发布方案。
核对测试、制品、迁移、备份、回滚、监控与运行责任，完成发布就绪评审。
目前只做检查和准备，不部署、不提交商店。
```

**运行排障**：提供故障现象、时间、影响范围与脱敏日志。

```text
$product-delivery 运维：分析 [故障现象]，先只读检查日志、指标和最近变更。
给出证据、假设、影响与处置选项，不重启、不回滚、不修改生产数据。
```

**主要 Skills**：senior-devops、systematic-debugging、senior-security、verification-before-completion；手机发布按需 mobile-release，可观测性/事故按需 observability-designer、incident-commander。
**拿到什么**：发布/恢复方案或故障分析。实际发布和处置须明确目标、版本、范围与授权。

### 8. 运营与迭代：先看结果，再决定做什么

**运营分析**：提供产品目标、统计周期、脱敏数据或用户反馈。

```text
$product-delivery 运营：根据 [数据或反馈] 分析用户在 [关键任务] 上遇到的问题。
先检查指标口径和数据质量，再给证据、假设和验证行动。
不直接发送用户消息、投放广告或调整价格。
```

**安排下一版**：提供复盘结论、候选需求、缺陷与资源约束。

```text
$product-delivery 迭代：根据 [复盘与反馈] 排出下一版范围和非目标。
分析哪些需求、设计、架构和测试需要重开，只处理受影响的部分，不重跑整个项目。
```

**主要 Skills**：product-analytics、product-strategist、product-manager-toolkit；实验、定位、定价、客户成功与客服专项按实际任务选择。
**拿到什么**：效果分析、行动/实验计划和下一版范围。证据不足先补研究，不直接加功能。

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
使用 humanizer-zh 核对文字，保留需求编号、验收条件、代码和数据；导出后打开检查。
缺少对应工具时先说明，不能只改扩展名冒充转换。
```

所有文档性输出统一使用 humanizer-zh；导出工具、SDK 和 MCP 是否可用要另行检查，不因为 Skill 已安装就默认存在。

### 到底有哪些 Skills？

本项目包含 **1 个主 Skill + 31 个已登记的专业 Skill 依赖**；其中 8 个是按任务选用的专项依赖。另有编码必需的 **AOCI-CODE CLI/MCP**，不冒充普通 Skill。安装齐全不等于每次调用全部能力。

- [完整 Skills 清单](docs/skills-catalog.md)：逐项说明名称、用途、安装筛选范围与使用时机。
- [逐环节使用手册](docs/usage.md)：20 个环节的调用例子，以及前后端、各类客户端、文档和运维的具体用法。
- [工具与 MCP 接入](skills/product-delivery/references/dependencies.md#可选-mcp)：有哪些连接、缺少时怎么处理。

如果只想点名使用某个专业能力，仍可以通过总入口说明，例如：`$product-delivery 架构：请用 senior-architect 检查这份数据同步方案，不改文件。` 这样能保留本项目的文档、评审和进度规则。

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

- [完整流程](docs/process.md)：每一步的输入、工作、交付、检查点与退回路径。
- [架构与调用图](docs/architecture.md)：入口如何选择 Skills、工具和 MCP，以及异常时怎么走。
- [阶段操作指南](skills/product-delivery/references/stages.md)：每个入口的步骤与调用示例。
- [产品形态与设计](skills/product-delivery/references/platforms.md)：何时做哪个端，哪些体验不能混用。
- [评审规则](skills/product-delivery/references/reviews.md) / [运营与运维](skills/product-delivery/references/operations.md)。

## 每个编码增量都使用 AOCI-CODE

不只开发入口：架构 PoC、修 bug、重构、测试脚本和运维修复，只要写代码，就先取得 AOCI 的有效项目上下文；代码与测试稳定后维护索引并核验。代码通过和索引对齐分别记录，不能互相代替。

AOCI-CODE 提供 CLI/MCP，没有普通 SKILL.md。先准备已校验的运行时，明确产品项目目录和授权后再初始化、连接并建设索引。未就绪时停止代码写入，仍可做只读分析；只运行已有测试无需为此改代码或初始化项目。接入说明与版本见 [AOCI 编码流程](skills/product-delivery/references/aoci.md)。

## 文档、工具与权限

所有文档性输出统一经过 **humanizer-zh**：保留事实、验收条件和完成状态，减少空话；代码、配置、数据与原始日志不润色。

默认使用本地文件、终端、Git 和项目工具。GitHub、Figma、Playwright、Sentry 等 MCP 按需连接，不是必装项；编码时的 AOCI MCP 是例外，必须先就绪。缺少服务可用已有 CLI 或脱敏材料替代；确实无法完成时说明缺项，不冒充已验证。

不会自动改全局规则、覆盖已有技能、购买服务、发布营销内容、修改生产数据或提交商店。专业依赖按固定版本安装，来源与许可保留，详见 [依赖指南](skills/product-delivery/references/dependencies.md)。

## 常见问题

**需要每次走完整流程吗？** 不需要。指定入口或恢复进度即可，先补当前真正缺少的依据。

**能做哪些产品？** 不预设产品形态白名单。能否实现、构建和发布，要看实际技术、工具与环境；流程可分派不等于所有平台已经实测。

**只有一个人也能用吗？** 可以合并角色和文档，但自审要标为自审，不能写成独立评审或真实用户验收。

**已有 Skills 会重复安装吗？** 已验证版本复用；同名无收据或版本冲突保留，不自动替换。宿主插件里的技能需先通过宿主发现。

**没有 MCP 能用吗？** 可以做需求、设计、文档、只读评审和已有测试执行；涉及代码写入先接通必需的 AOCI。其他外部连接按任务需要准备。

**已经验证到哪一步？** 安装器测试、隔离安装和文档场景检查见 [本轮验证](docs/usage-aoci-validation.md)。没有宣称已替你完成真实产品的全端测试、云部署或商店上架。

## 项目与贡献

**项目发起与维护：[TDxhfeng](https://github.com/TDxhfeng)**。产品方向、使用方式和流程设计由维护者推进；代码与文档使用 Codex 辅助完成。

欢迎通过 Issue 或 PR 提出具体问题，说明场景、预期、实际结果和验证方式。公开仓库不授予写入或合并权限；是否合并由维护者决定。

```sh
python -m unittest discover -s tests -v
```

[实现方案](docs/design.md) · [维护记录](docs/lifecycle-update.md) · [来源与致谢](THIRD_PARTY_NOTICES.md)

本项目原创内容采用 [MIT](LICENSE)。第三方依赖保留各自许可证，不因被本项目使用而改变归属。
