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

工具可先准备；项目初始化必须有明确目录和授权。缺少运行时、真实 MCP 工具或有效索引时停止代码写入，不把成功复制 31 个 Skill 写成“编码环境全部就绪”。上游 FSL-1.1-MIT 与本项目 MIT 分开。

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
