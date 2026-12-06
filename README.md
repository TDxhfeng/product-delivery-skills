# Product Delivery

**把一个想法，推进成可交付、可运营的产品。**

Product Delivery 是面向 AI 编程助手的产品工作流 Skill。它帮助你梳理需求、设计产品、作出技术决策，完成开发、评审和验收，并继续处理上线后的运营、运维与迭代。

你不必一开始就确定做网页、App 还是桌面客户端。先判断产品需要什么，再安排本期实现和未来方向。已有项目也可以从当前问题继续，不用重新走一遍流程。

[安装](#安装) · [开始使用](#开始使用) · [八个工作入口](#八个工作入口) · [完整流程](docs/process.md) · [架构与调用图](docs/architecture.md)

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
先检查已有技能：兼容的直接复用；同名内容、版本冲突和本地修改保留，不删除、不覆盖，不为重复安装而伪造收据。
使用仓库安装器，先预览再安装；全部依赖选择 --stage all --platform all，实际写入需 --apply。若有可从其他位置复用的技能，只按 --skill 补装剩余缺项。
不要只给安装教程，请实际执行并核验。受网络、权限或环境限制时说明具体缺项，不把部分成功写成全部完成。
不修改全局 AGENTS.md，不安装 SDK 或 MCP，不搜集凭证，不登录账号、不购买服务。最后列出已安装、已复用、冲突和失败项，说明是否需要重载 Codex，并给出第一条使用示例。
```

这里的“全部依赖”指注册表中的 **Skill 依赖**，不是所有开发工具和外部服务。SDK、MCP 与账号按具体产品需要另行准备。自动安装仍受 Codex 当前权限约束；缺少 Git/Python 或需人工授权时会停在对应步骤。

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

### 从一个想法开始

在 Codex 中输入：

```text
$product-delivery 我想做一个产品，思路是：……
先帮我判断用户问题、第一版范围，以及需要什么产品形态。
目前只做需求和规划，不开始编码。缺少的依赖先列出来。
```

它会先整理已知信息和关键缺口，给出范围与验证计划，再进入需求评审。不会默认同时做所有端，也不会凭一句“做产品”就发布到生产。

在其他宿主中使用其原生 Skill 调用方式，或直接说“使用 product-delivery”。下面的“需求”“架构”等是对话入口，不是终端命令。

### 接着做已有项目

```text
$product-delivery 继续：读取这个项目的规则、现有文档和进度。
核对当前版本与测试结果，从尚未完成的工作继续，不重做已确认的部分。
```

### 只做当前这一步

```text
$product-delivery 评审：检查这份需求有没有遗漏业务规则、异常和验收条件。
只给问题和修改建议，不改文件。
```

每次工作会留下当前结论、交付物、验证结果、未完成项和下一步。文档可以合并，不为了走流程生成一堆空模板。

## 八个工作入口

| 入口 | 处理的问题 | 可以这样说 |
|---|---|---|
| 需求 | 做什么、为什么做、第一版做到哪 | `需求：整理第一版范围和可检查的验收条件` |
| 产品设计 | 产品怎样工作，各种形态如何使用 | `产品设计：先画业务流程，再分别设计本期网页和客户端` |
| 架构 | 技术方案、语言、接口、数据与风险 | `架构：比较候选方案，先验证风险，再决定选型` |
| 开发 | 把确认的方案做成可运行增量 | `开发：完成第一个完整用户任务，包含测试和代码评审` |
| 评审 | 当前工作是否具备进入下一步的条件 | `评审：检查架构是否满足需求，不直接改代码` |
| 测试 | 是否满足需求，有哪些真实证据 | `测试：执行验收场景，分开列已测、失败和未测` |
| 发布与运维 | 怎样交付，怎样稳定运行和恢复 | `发布：先检查，不部署` / `运维：只读排查这次故障` |
| 运营与迭代 | 用户是否得到价值，接下来做什么 | `运营：分析首次任务完成率` / `迭代：安排下一版` |

“设计、发布、迭代”简称仍可使用。也支持“检查环境”“继续”“导出文档”等辅助操作。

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

## 文档、工具与权限

所有文档性输出统一经过 **humanizer-zh**：保留事实、验收条件和完成状态，减少空话；代码、配置、数据与原始日志不润色。

默认使用本地文件、终端、Git 和项目工具。GitHub、Figma、Playwright、Sentry 等 MCP 按需连接，不是必装项。缺少服务可用已有 CLI 或脱敏材料替代；确实无法完成时说明缺项，不冒充已验证。

不会自动改全局规则、覆盖已有技能、购买服务、发布营销内容、修改生产数据或提交商店。专业依赖按固定版本安装，来源与许可保留，详见 [依赖指南](skills/product-delivery/references/dependencies.md)。

## 常见问题

**需要每次走完整流程吗？** 不需要。指定入口或恢复进度即可，先补当前真正缺少的依据。

**能做哪些产品？** 不预设产品形态白名单。能否实现、构建和发布，要看实际技术、工具与环境；流程可分派不等于所有平台已经实测。

**只有一个人也能用吗？** 可以合并角色和文档，但自审要标为自审，不能写成独立评审或真实用户验收。

**已有 Skills 会重复安装吗？** 已验证版本复用；同名无收据或版本冲突保留，不自动替换。宿主插件里的技能需先通过宿主发现。

**没有 MCP 能用吗？** 能完成许多本地工作；账号授权或真实外部操作无法凭空替代。

**已经验证到哪一步？** 安装器测试、隔离安装和文档场景检查见 [本轮验证](docs/lifecycle-validation.md)。没有宣称已替你完成真实产品的全端测试、云部署或商店上架。

## 项目与贡献

**项目发起与维护：[TDxhfeng](https://github.com/TDxhfeng)**。产品方向、使用方式和流程设计由维护者推进；代码与文档使用 Codex 辅助完成。

欢迎通过 Issue 或 PR 提出具体问题，说明场景、预期、实际结果和验证方式。公开仓库不授予写入或合并权限；是否合并由维护者决定。

```sh
python -m unittest discover -s tests -v
```

[实现方案](docs/design.md) · [维护记录](docs/lifecycle-update.md) · [来源与致谢](THIRD_PARTY_NOTICES.md)

本项目原创内容采用 [MIT](LICENSE)。第三方依赖保留各自许可证，不因被本项目使用而改变归属。
