# 依赖、工具与 MCP

## 先发现，再安装

1. 查宿主技能列表、插件和项目规则；已经能用的兼容技能不重复安装。
2. 读取实际 SKILL.md，并确认来源和所需能力。不同来源的同名技能不能自动视为等价。
3. 根据当前阶段和平台读取 `registry.lock.json`。星数只作选型参考，不作安全证明。
4. 将来源、版本、目标目录和范围告诉用户；已有明确安装授权时继续，否则先获得授权。
5. 运行安装预览，再带 `--apply` 写入。遵守宿主权限；失败时说明原因，不换工具绕过限制。
6. 安装后读取文件、核对哈希，再检查所需工具能否执行；安装不等于功能已验证。

注册表是经过选择的固定版本集合，不是任意 URL 执行器。更新上游时必须重新核对路径、许可、版本和归档哈希，不因高星就直接执行脚本。

## 命令

以下命令从本仓库根目录执行，Python 3.10+，不需要 pip 依赖。PowerShell 与常见 Unix shell 都可以使用 `$HOME`；Windows 没有 `python` 命令时可用 `py -3`。其他目录执行时使用脚本绝对路径。

```sh
# 只检查：有缺项或来源未验证时退出码为 1，不修改文件
python skills/product-delivery/scripts/dependencies.py check --stage design --platform ios --dest "$HOME/.codex/skills"

# 预览：不联网、不写入
python skills/product-delivery/scripts/dependencies.py install --stage design --platform ios --dest "$HOME/.codex/skills"

# 确认范围后安装缺项；已验证的相同版本直接复用
python skills/product-delivery/scripts/dependencies.py install --stage design --platform ios --dest "$HOME/.codex/skills" --apply

# 指定单个专业技能，仍会包含 humanizer-zh
python skills/product-delivery/scripts/dependencies.py install --skill mobile-release --dest "$HOME/.codex/skills" --apply
```

参数 `--stage`：requirements、design、architecture、develop、review、test、release、iterate、all。另有 ops → release（运维）、operate → iterate（运营）别名，只控制依赖选择，不自动部署或执行运营动作。默认 requirements。

参数 `--platform` 是开放的依赖标签，默认 common（通用候选）。可用逗号组合，例如 `web,desktop`；已登记标签有 web、ios、android、react-native、flutter、backend。未登记标签会提示没有专属依赖，再选通用候选，不把它当产品形态禁用。显式 all 才纳入所有已登记平台候选。

带 `optional: true` 的专项技能不随单个阶段自动选择；用 `--skill 名称`（可重复）明确选用。`--stage all` 包含专项，但仍按平台标签筛选；只有 `--stage all --platform all` 才选完整注册表。所有选择都包含 humanizer-zh。按名称选技能时，不再用阶段/平台限制该名称。

例如故障指挥只在需要时安装：

```sh
python skills/product-delivery/scripts/dependencies.py install --skill incident-commander --dest "$HOME/.codex/skills"
```

以上仍是预览，加 `--apply` 才写入。注册表是候选集合，不要求一次全部安装。

安装器不自动运行第三方脚本，也不负责安装 Node、浏览器、Xcode、Android SDK、DevEco、Flutter 或数据库。

## 按对象准备评审

`--stage review` 只选通用/代码评审基础集合，不是全领域评审包。Agent 先确定对象，再按名称选相应能力；已有兼容技能直接复用。以下命令仍为预览，明确允许安装后再加 `--apply`：

```sh
# 需求评审
python skills/product-delivery/scripts/dependencies.py install --skill product-manager-toolkit --skill product-discovery --dest "$HOME/.codex/skills"

# 产品设计评审；专属形态能力按需要追加 --skill
python skills/product-delivery/scripts/dependencies.py install --skill ux-researcher-designer --skill product-manager-toolkit --dest "$HOME/.codex/skills"

# 架构评审
python skills/product-delivery/scripts/dependencies.py install --skill senior-architect --skill senior-security --skill senior-devops --dest "$HOME/.codex/skills"
```

代码评审用 review 基础集合，并按实际语言/框架补充；测试与发布评审按 test/release 候选再明确选择。专项技能与其他阶段的补充角色同样按名称加入，不应把默认筛选结果误当完整任务清单。

## 已有技能与冲突

| 状态 | 含义 | 下一步 |
|---|---|---|
| missing | 目标目录没有此技能 | 按授权安装 |
| verified | 收据来源、锁定版本和完整文件哈希一致 | 复用 |
| existing-unverified | 有同名目录，没有本工具收据 | 保留，读取并检查来源；可经用户确认复用，不强求重装 |
| conflict | 版本或内容不同，或收据异常 | 保留，报告差异，不自动覆盖 |

收据放在每个新安装技能目录的 `.product-delivery-receipt.json`，与技能文件一起提交，记录来源和文件 SHA256，不保存认证信息。本工具只检查 `--dest`，插件缓存里的技能需由宿主发现。没有收据不能证明版本，但也不能据此删除用户的文件。

收据用于追踪安装和发现本地改动，不是第三方数字签名。若注册表或收据本身不可信，应从可信版本重新核对来源归档，不能仅靠本地收据作安全结论。

需要升级或卸载时，先确认精确路径和收据，把选定技能目录移到技能根目录之外备份，再进行新安装；本工具不提供强制覆盖。恢复时保留新版本备份，再把旧目录放回。不要批量删除整个 skills 目录。

## 编码必需接入：AOCI-CODE

AOCI-CODE 是 CLI/MCP，当前上游没有 SKILL.md，不由本文件的 Skill 安装器复制。接入版本和校验信息在 [integrations.lock.json](../integrations.lock.json)，安装及每个编码增量的规则在 [AOCI 指南](aoci.md)。

工具可先准备；项目初始化必须有明确目录和授权。缺少运行时、真实 MCP 工具或有效索引时停止代码写入，不把成功复制 35 个 Skill 写成“编码环境全部就绪”。上游 FSL-1.1-MIT 与本项目 MIT 分开。

## 可选 MCP

优先使用宿主自带连接。以下为接入资料，不代表已替用户安装、授权或调用。不同客户端配置格式不同，不能把一份配置覆盖到所有客户端。

| MCP | 使用阶段 | 接入方式与缺项处理 |
|---|---|---|
| [GitHub 官方 MCP](https://github.com/github/github-mcp-server) | 需求、开发、评审、测试、发布、迭代 | 宿主插件或远程端点 `https://api.githubcopilot.com/mcp/`；按客户端支持的认证流程授权最小仓库范围。没有连接可用 Git/已登录 GitHub CLI。不得从文件中搜集凭证 |
| [Figma 官方 MCP](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) | 设计、架构、开发、评审 | 宿主插件或 `https://mcp.figma.com/mcp`；用户登录，确认可读/可写范围。无权限时使用导出材料或本地原型，不承诺能写画布 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | 网页设计验证、测试 | 有 Node/npm 后注册 stdio 命令 `npx -y @playwright/mcp@0.0.86`；这是 2026-12-06 查询到的版本，升级需复核。浏览器单独检查；无 MCP 时用项目 Playwright 测试或宿主浏览器工具 |
| [Dart/Flutter 官方工具](https://docs.flutter.dev/ai/get-started) | Flutter 架构、开发、测试 | 先安装兼容 SDK，再按官方指南接入当前宿主的插件/MCP；能力随 SDK 与插件版本变化。不适用原生安卓、iOS 或鸿蒙项目 |
| [Sentry MCP](https://mcp.sentry.dev/) | 测试后的问题分析、迭代 | 按官方远程接入与 OAuth 流程连接；默认查询脱敏问题和版本。不需要它时不安装，可使用用户导出的脱敏日志 |

通用接入步骤：发现宿主支持的连接方式 → 列出服务和权限 → 经用户同意注册 → 用户完成认证 → 列出工具 → 进行一次最小只读检查。没有此宿主的接入能力时给用户步骤，不自行修改全局配置。

不自动启用公开数据库、任意 Shell MCP 或可访问整机文件的服务器。浏览器服务只访问当前任务允许的网站与测试环境，不能用真实付款或通知验证功能。

## 工具缺失

- Git/Python：检查命令与版本；从官方发布或系统包管理器安装。无安装权限时停在可完成的文档工作。
- Node、包管理器、语言运行时：遵守项目版本声明和锁文件，避免全局升级。
- 浏览器测试：检查被测应用身份、HTTP 与日志，再运行测试；端口可用不是应用就绪。
- 产品形态工具链：按 [平台指南](platforms.md) 安装对应 SDK，许可证、签名、账号和设备授权交给用户。
- Word/PDF/表格/幻灯片：复用宿主工具；没有就先交付 Markdown，不把 Markdown 改扩展名冒充 Office 文件。

本包依赖的是能力，不是某个收费服务。没有 Figma、Sentry 或 GitHub MCP 也能完成大量本地工作。

## 图表与原型

这些是已有入口的功能，不另造“画图阶段”。根据交付格式选一个主工具，不为一张图依次调用所有技能。

| 任务 / 入口 | 优先能力 | 交付 |
|---|---|---|
| 需求：业务流程、角色泳道、状态变化 | mermaid-diagrams；要拖动编辑时用 drawio | `.mmd` 或 `.drawio`，附预览与需求编号 |
| 产品设计：用户旅程、信息架构、线框与高保真原型 | ux-researcher-designer + ui-ux-pro-max；Figma MCP 按需 | 分形态画面、交互说明、可编辑源、异常状态 |
| 架构：系统边界、C4、时序、ER、部署拓扑 | senior-architect + mermaid-diagrams；复杂编辑用 drawio | 拆分视图、源文件、预览及 ADR 对照 |
| 评审：图文一致性、原型任务路径 | 相应专业技能；visual-explainer 仅在需要可视化报告时 | 按基线的问题清单；默认不修改原图 |
| 测试：原型交互验证 | 宿主浏览器 / 已有 Playwright；原生端用对应设备 | 实际路径、断点、截图、未测项；不当成产品验收 |
| 发布运维：拓扑与故障处置图 | senior-devops + mermaid-diagrams / drawio | 环境、故障分支、恢复与责任边界 |

### 选择、安装与边界

- **Mermaid Diagrams**：版本管理中的默认图源。流程图通常从左到右；大图拆成总览与细图，不靠无限加宽。需要预览时使用项目已有渲染器，本仓库文档使用 Mermaid CLI 12.2.0。
- **drawio**：官方 Skill 生成可编辑图文件；官方 MCP 用于支持它的宿主内画图。两者是不同安装对象，复制 Skill 不会连接 MCP。优先保留 `.drawio` 和原始 `.mmd`，不执行上游示例中删除源文件的步骤。
- **UI/UX Pro Max**：提供界面与交互设计参考，不是画布或原型运行时；产品研究仍由 UX/产品技能负责，不能把它的网页建议硬套到其他形态。
- **Visual Explainer**：需要可浏览的架构讲解、方案对比、图形化评审时选用；需 Node 和浏览器，运行固定版本自带 renderer 前检查依赖；自动截图检查还需 playwright-core 与兼容浏览器，缺失时必须另行打开检查或标未验证。普通表格仍可写 Markdown，不因上游默认规则强制变成 HTML。保留 `.src.html`、输出及必要资源；断网需求另验，不把含 CDN 的文件称为离线成品。

以上四项在注册表中是专项候选。单阶段安装不会全部带上；Agent 根据本次图稿任务用 `--skill` 补缺，全量安装包含它们：

```sh
python skills/product-delivery/scripts/dependencies.py install --skill mermaid-diagrams --skill drawio --skill ui-ux-pro-max --skill visual-explainer --dest "$HOME/.codex/skills"
# 看完预览、已有授权后，在同一命令末尾加 --apply
```

已有兼容技能直接复用；安装器不自动覆盖、执行第三方脚本或安装浏览器。原型代码、HTML/JS 实现或新增渲染脚本仍属于代码写入，先满足 AOCI；仅编辑 Mermaid、draw.io 图数据和设计画布不视为业务编码。

### MCP 接入与原型

优先发现宿主的官方插件。没有可用连接时，按宿主支持的远程 MCP 设置添加以下端点，不覆盖整个配置文件：

| 服务 | 官方端点 | 验证方式 |
|---|---|---|
| draw.io | `https://mcp.draw.io/mcp` | 发现实际工具；通常读取 get_drawio_reference，再按图形需要 search_shapes / create_diagram。先用无业务信息的小图验证，不以服务首页 HTTP 200 代替 MCP 可用 |
| Figma | `https://mcp.figma.com/mcp` | 用户登录并给定有权限的文件；读取设计/截图验证连接。需要新建或修改时检查实际写工具和目标权限，再在明确允许的页面操作 |

Figma 官方支持读取设计与写入画布，具体可用项以连接后的工具列表为准；`generate_diagram` 面向 FigJam，不能代替页面原型。画面已生成不等于连线、返回、错误状态等交互已完成：逐项核对需求，实际走通任务，缺能力时保留设计说明并标未验证。依据：[官方工具说明](https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/)。

远程服务会收到提交的图或设计内容，先确认数据范围，禁止上传凭证、客户隐私及未获准材料。源代码提交锁不等于锁住云端服务版本。不要为“自动接入”安装来历不明的 Figma 写入桥，也不要编造 MCP 工具名。

没有 MCP 时仍能产出本地图源或静态线框；不能把静态图称为可点击原型。用户允许实现交互且 AOCI 就绪后，可做本地原型，再用浏览器检查。原生交互与设备能力必须用对应环境验证，网页模拟不代替 iOS、Android、HarmonyOS 或桌面运行证据。

### 出图与返工

固定本次对象、版本、交付格式 → 读取相应 Skill → 发现工具/权限 → 生成可编辑源 → 实际渲染并打开 → 检查标注、箭头、裁切和需求对应 → 交付源、预览与未测项。

- 渲染失败：留在本阶段修复语法/资源，不交付损坏预览；没有渲染环境则只交图源并注明未渲染。
- 图与事实不一致：回需求或架构修正依据，不只调颜色；评审结论只覆盖被检查的版本。
- 原型路径不通：回产品设计；若原因是业务规则不清，则回需求确认。
- 缺权限/不允许上传：停在本地方案，不反复请求或更换服务绕过。
- 原型通过：仅表示该范围设计验证通过，不自动开发、发布或证明生产可用。
