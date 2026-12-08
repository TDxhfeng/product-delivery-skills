# 依赖、工具与 MCP

## 先发现，再安装

1. 查宿主技能列表、插件和项目规则；已经能用的兼容技能不重复安装。
2. 读取实际 SKILL.md，并确认来源和所需能力。不同来源的同名技能不能自动视为等价。
3. 根据当前阶段和平台读取 `registry.lock.json`。星数只作选型参考，不作安全证明。
4. 将来源、版本、目标目录和范围告诉用户；已有明确安装授权时继续，否则先获得授权。
5. 运行安装预览，再带 `--apply` 写入。遵守宿主权限；失败时说明原因，不换工具绕过限制。
6. 安装后读取文件、核对哈希，再检查所需工具能否执行；安装不等于功能已验证。

注册表是经过选择的固定版本集合，不是任意 URL 执行器。更新上游时必须重新核对路径、许可、版本和归档哈希，不因高星就直接执行脚本。

## 原技能与插件机制的保留

安装器复制已选 Skill 的完整目录，不重写其 name、description、触发词、正文、脚本或引用；已有兼容版本和用户修改按下方冲突规则保留。34 项是直接依赖，不是上游所有传递依赖的闭包。

上游流程若转交未登记技能，先发现现有安装，再核验固定来源、许可和所需资源并按授权补齐；没有明确来源时报告缺项，不把名称当下载地址。跨目录资源也要检查，不能只复制 SKILL.md 就假称完整可用。

插件级 hooks、宿主技能发现配置与 Skill 目录分开核验。例如 Superpowers 的 `hooks/hooks.json` 在仓库根级，当前按目录安装不会自动注册它的 SessionStart hook。已有官方插件接入保持不动；需要补接时使用对应宿主的上游官方安装方式，检查重复加载和版本冲突，获得涉及配置变更的授权后才执行。本包不删除原 hook，也不承诺安装目录等于运行时已启用。

设计规范、profile、运行记录等继续使用上游已定义的路径与覆盖规则，先读后改。不能在“升级依赖”时清掉项目积累；数据持久化与模型自动学习是两回事。

执行前按 [方法、案例与推断规则](reuse.md) 查本次相关的原生案例、模板、脚本和经验；先判断适用性，不只装目录或读简介。资源缺失、权限不足与确实未覆盖分别报告；依赖不完整不能作为绕过上游直接推断的理由。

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

工具可先准备；项目初始化必须有明确目录和授权。缺少运行时、真实 MCP 工具或有效索引时停止代码写入，不把成功复制 34 个 Skill 写成“编码环境全部就绪”。上游 FSL-1.1-MIT 与本项目 MIT 分开。

## 可选 MCP

优先使用宿主自带连接。以下为接入资料，不代表已替用户安装、授权或调用。不同客户端配置格式不同，不能把一份配置覆盖到所有客户端。

| MCP | 使用阶段 | 接入方式与缺项处理 |
|---|---|---|
| [GitHub 官方 MCP](https://github.com/github/github-mcp-server) / 已批准的 GitLab 托管连接 | 需求、开发、评审、测试、发布、迭代 | 核对真实实例、账号与权限，不把公网 GitHub 端点套到内网。已有授权 CLI 可复用；专用 MCP 不可用而网页可达时，按代码托管交付子链回退浏览器。不得从文件中搜集凭证 |
| [Figma 官方 MCP](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) | 设计、架构、开发、评审 | 宿主插件或 `https://mcp.figma.com/mcp`；用户登录，确认可读/可写范围。无权限时使用导出材料或本地原型，不承诺能写画布 |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | 网页设计验证、测试、GitHub/GitLab 代码托管网页回退 | 固定版本 `@playwright/mcp@0.0.86`，Node >=20；2026-12-08 核对 npm 元数据。托管子链优先 `--headless`；浏览器、内网访问、登录与写权限单独检查。注册方法见下节；不把 CLI Skill 安装当 MCP 已连接 |
| [Dart/Flutter 官方工具](https://docs.flutter.dev/ai/get-started) | Flutter 架构、开发、测试 | 先安装兼容 SDK，再按官方指南接入当前宿主的插件/MCP；能力随 SDK 与插件版本变化。不适用原生安卓、iOS 或鸿蒙项目 |
| [Sentry MCP](https://mcp.sentry.dev/) | 测试后的问题分析、迭代 | 按官方远程接入与 OAuth 流程连接；默认查询脱敏问题和版本。不需要它时不安装，可使用用户导出的脱敏日志 |

通用接入步骤：发现宿主支持的连接方式 → 列出服务和权限 → 经用户同意注册 → 用户完成认证 → 列出工具 → 进行一次最小只读检查。没有此宿主的接入能力时给用户步骤，不自行修改全局配置。

不自动启用公开数据库、任意 Shell MCP 或可访问整机文件的服务器。浏览器服务只访问当前任务允许的网站与测试环境，不能用真实付款或通知验证功能。

### 代码托管浏览器回退的准备

先读 [代码托管交付子链](repository-handoff.md)，明确本次仓库与所需动作。下面是接入步骤，不会随 `install-pack` 自动执行：

1. 发现宿主已有 Playwright MCP 或要求使用的专用浏览器工具；兼容连接直接复用。只有缺连接且确需网页回退时，才按明确安装/配置授权准备，不重复注册或覆盖已有会话。
2. 核对 Node/npm 与浏览器环境。固定 MCP 包的 Node 要求为 >=20；版本和包完整性信息见 `integrations.lock.json`。缺依赖按官方方式或公司批准的镜像安装，浏览器组件另行检查，不全局升级无关工具。
3. 对支持 `mcpServers` 配置格式的宿主，以下仅是待注册片段；其他宿主按真实格式转换。只在用户确认的配置范围内注册，优先本机 stdio，不开放公网监听。

   ```json
   {
     "mcpServers": {
       "playwright": {
         "command": "npx",
         "args": ["-y", "@playwright/mcp@0.0.86", "--headless"]
       }
     }
   }
   ```

4. 注册后重新发现服务与工具，读取实时 schema，先用目标仓库做一次获准的只读导航和快照。工具列表可能随版本变化，不凭配置文件声称连接成功。网页可读后另核对账号的分支/提交/请求权限，再处理写入。
5. 浏览器进程必须处于能访问目标内网的环境；远程 MCP、容器和用户桌面不共享网络或登录状态。企业代理、证书、VPN、登录与 MFA 交由已批准方式处理；无头不能完成时暂停，按宿主接管能力请用户协助，不复制凭证或绕过验证。

`playwright` Skill 常用的是 Playwright CLI；`@playwright/test` 是测试框架；这里注册的是 **`@playwright/mcp` 服务**。三者分别核验。原生 `--headless` 和会话配置见 [Playwright MCP 官方说明](https://github.com/microsoft/playwright-mcp)；固定版本要求见 [npm 元数据](https://registry.npmjs.org/@playwright/mcp/0.0.86)。

## 工具缺失

- Git/Python：检查命令与版本；从官方发布或系统包管理器安装。无安装权限时停在可完成的文档工作。
- Node、包管理器、语言运行时：遵守项目版本声明和锁文件，避免全局升级。
- 浏览器测试：检查被测应用身份、HTTP 与日志，再运行测试；端口可用不是应用就绪。
- 产品形态工具链：按 [平台指南](platforms.md) 安装对应 SDK，许可证、签名、账号和设备授权交给用户。
- Word/PDF/表格/幻灯片：复用宿主工具；没有就先交付 Markdown，不把 Markdown 改扩展名冒充 Office 文件。

本包依赖的是能力，不是某个收费服务。没有 Figma、Sentry 或 GitHub MCP 也能完成大量本地工作。

## 图表与原型

**图表绘制、网页 UI、交互原型是三件事，不能互相替代。** 本包的图表绘制统一调用 diagram-design，不再回退到已移除的旧画图 Skill 或 draw.io MCP。UI/UX Pro Max 保留，但在本包中只服务网页前端设计与 UI 评审，不用于画架构图、流程图。这里限定的是本包分工，不代表上游 Skill 只支持 Web。

| 工作 / 入口 | 使用能力 | 交付与边界 |
|---|---|---|
| 需求：业务流程、泳道、状态图 | 产品技能确定事实，diagram-design 画图 | 可编辑 HTML / 内联 SVG 与预览；标需求编号 |
| 产品设计：用户旅程、信息架构 | UX/产品技能 + diagram-design | 关系与流程图；不是页面设计稿 |
| 产品设计：网页 UI | ux-researcher-designer + ui-ux-pro-max；需要实现时用 frontend-design | 网页布局、视觉与交互；不套到其他形态或技术图表 |
| 产品设计：页面及交互原型 | 默认 huashu-design，UX/产品技能提供依据；明确选择时用 Figma MCP | 本地可交互 HTML 或指定画布；记录实际点击路径，静态画面不冒充可点击原型 |
| 架构：系统、时序、数据、部署视图 | senior-architect + diagram-design | 总览与细图、版本、ADR 对照 |
| 评审：图稿与基线一致性 | 对应专业技能；改画图时才调用 diagram-design | 缺失关系、错误箭头、异常路径及可读性；默认不修改 |
| 测试：原型交互 | 宿主浏览器 / 已有 Playwright；设备行为用对应环境 | 实际路径、截图与未测项；不当产品验收 |
| 发布运维 / 运营复盘 | 对应专业技能 + diagram-design | 部署恢复图或有依据的数据图，不编环境和指标 |

### 安装与调用

diagram-design 是有真实 SKILL.md 的技能，不是 MCP，也不需要再接一个画图服务。固定来源、提交、许可与 SHA256 在 registry.lock.json；全量安装包含它，单项图稿按名称选用：

```sh
python skills/product-delivery/scripts/dependencies.py install --skill diagram-design --dest "$HOME/.codex/skills"
# 已有明确安装授权时，再在同一命令后加 --apply
python skills/product-delivery/scripts/dependencies.py check --skill diagram-design --dest "$HOME/.codex/skills"
```

已安装且兼容的技能直接复用；不覆盖本地改动。安装器复制完整技能目录和许可，不会执行其脚本或安装浏览器。安装后按实际目录读取 SKILL.md、对应图类型及必要参考文件，不假造命令或工具。

### 统一画图流程

1. 固定本次对象、事实基线、受众、图的用途和格式。先判断是否需要图，不为清单强造图。
2. 按 diagram-design 的项目风格规则执行：首次使用确认默认风格或已有品牌，不擅自修改全局样式。本仓库维护者已选择默认风格；不能把这一选择强套到所有使用者的项目。
3. 选图类型与必要语义模式。主流程默认横向；大图拆成总览与细图，把长说明留在表格，不缩小文字来塞下全部内容。
4. 生成本地 HTML / 内联 SVG，保留编辑源。已有 Mermaid、draw.io 等文件仅作为导入材料，按新技能提取事实后重绘；不执行旧技能，也不照搬旧渲染布局。记录合并、拆分和省略的内容。
5. 从实际技能目录运行 `python scripts/self_check.py <图稿.html>` 与 `python scripts/verify_geometry.py <图稿.html>`。处理报告后重新检查，不把语法通过等同于语义正确。
6. 按技能规则生成临时预览并实际查看；检查文字、连线、留白、裁切和 100% 可读性。导出 PNG 需要 Python Playwright 与浏览器；缺项则明确“未视觉验证”，不伪造截图。优先复用已有环境，需要安装时说明范围，不全局升级工具。
7. 用户需要 SVG/PNG/PDF 时，读取该版本 `references/export.md`，调用自带导出脚本并重新打开结果；只索要 HTML 时不额外交一堆格式。默认样式可能使用远程字体，要求离线时采用技能支持的 system 字体方式并断网检查。

纯静态图表的 HTML/CSS/SVG 是文档图源，不以它为由初始化产品代码索引。业务代码、可点击原型的 HTML/JS、新增或修改可执行渲染/测试脚本仍属于编码，必须遵守 AOCI。图的说明文字仍默认 humanizer-zh；代码、图数据及事实字段不做文风改写。

不因上游默认动作自动打开外部分享、上传数据、修改其他项目或提交问题；即使环境变量开启自动反馈，也须另有用户授权。需要外部字体或其他网络资源时说明用途，不上传客户内容或凭证。

### UI 与原型接入

UI/UX Pro Max 在本包的依赖筛选限定 `design/review + web`，只在当前任务涉及网页 UI 时读它。手机、桌面等体验按对应规范与 UX 规则处理，不冒充网页设计。

**可交互原型默认调用 [huashu-design](https://github.com/alchaincyf/huashu-design)**，不依赖 Figma 账号。它是上游 Skill 与配套脚本，不是 MCP；本链只选择和衔接，不复制其设计方法，也不修改其原始触发词。

1. **选择提供方**：要求“可点击原型、交互原型、App 原型、演示页面交互”且未指定工具时，读取 huashu-design。明确说“用 Figma / 使用 figema / 用菲格玛”，或要求编辑指定 Figma 原型文件时，选择本次 Figma 路径。“不用 Figma”、材料里的引文、询问是否支持都不是切换指令。只评审现有原型时不重做；只要方案或“不编码”时不生成 HTML/JS。
2. **保留上游起手与积累**：从实际 Skill 根目录读取 SKILL.md、当前形态引用和 `references/evolution.md`；执行适用的偏好/经验读取、外观账本读取与能力探测，记录缺项。不把原型默认路由扩大成所有图表、UI、文档都交给 huashu-design。已有本机状态不重置、不复制进公开仓库；长期记忆写入须有用户明确授权并符合宿主规则，安装不等于开启自动学习、hook 或自动升级。
3. **保留三方向确认**：按上游规则从六个候选形成三个不同方向，打磨展示后等待用户选择；不因用户给了风格词就跳过。只有上游允许的情况才跳过，例如用户本次明确要求跳过，或继续已选定方向；记录依据。安装技能、机械导出和只检查已有原型不强制重建设计。
4. **实现与交付**：写原型代码前先满足 AOCI。按本期形态读取上游 App/Web 等引用；交付 HTML、所需资源、打开方式和明确的交互范围。App 原型按原生规则默认展示多个可操作主界面，不等同于原生 iOS、Android 或鸿蒙工程。网络资源、素材许可和缺失依赖如实说明，不把静态截图当可点击交付。
5. **检查后再交付**：使用上游适用自检与截图流程，再用浏览器实际检查本次约定的导航、返回、弹层、输入/切换和异常状态；保存对象版本、动作、结果及未测项。失败回设计；业务规则不清回需求；环境不足则标为待验证。演示数据可用，但不得声称后端、支付、登录或设备能力已实现。
6. **显式 Figma 路径**：先发现宿主连接，核对目标文件权限以及实际读取、写入和原型连线工具。连接存在不等于支持创建可点击原型。缺能力时报告，不能静默换回 huashu-design，需用户同意；不自动安装、登录或修改 MCP。此选择只作用于本次任务，除非用户明确要求修改默认。

缺 huashu-design 时按锁定来源补装；不为凑齐交付静默切换 Figma。Python、浏览器与导出依赖按上游脚本的真实需要安装，不因复制 Skill 就称运行环境已齐全。图表、页面设计稿、可交互原型与真实产品测试分别报告完成状态；远程画布不在默认图表路径上。

### 原型交付闭环：制作 → 操作验证 → 设计评审

用户要求“做可交互原型”“原型做到可验收”，且没有另设停止点时，`product-design` 默认编排下面三个节点；`product-delivery` 可选择同一组合。这里是 Agent 读取并执行的调用规则，不是新增一个后台工作流引擎，也不新增第十个入口。

| 节点与入口 | 调用的上游能力和工具 | 必须交给下一节点的内容 | 放行与退回 |
|---|---|---|---|
| 1. 制作 · product-design | 默认 huashu-design；明确指定则走 Figma。UX/产品技能核对任务和规则，代码写入先经过 AOCI | 需求/范围基线、已选方向、原型文件或访问链接及版本、打开方式、交互清单、演示数据与未实现边界 | 保留原生方向确认与自检；产物可访问才转操作验证。缺权限、工具或用户选择则停在该项 |
| 2. 操作验证 · product-testing | HTML 原型按适用条件读 webapp-testing，用宿主浏览器或已有 Playwright 实际操作；Figma 必须进入可播放的原型视图，编辑画布截图不能替代操作 | 每条用例的前置、动作、预期、实际、通过/失败/未测，截图/日志等证据；记录浏览器或设备和同一原型版本 | 核心路径通过且无阻塞才转 G2。点不动、跳错、状态丢失回设计；业务预期不明回需求；工具不可用标未测，不放行 |
| 3. G2 设计评审 · product-review | 按原生条件调用 UX、产品和对应形态规范；网页 UI 可用 ui-ux-pro-max。读取同版本的原型与操作证据，检查需求覆盖、异常、可用性和无障碍 | 问题、证据、严重度、返工去向，以及通过/有条件通过/不通过；没有实际验证则标待资料；没有独立评审者标自审 | 关键证据缺失不得通过。体验问题回设计，业务变化回需求/G1；非阻塞项须记录接受者与期限。G2 通过后停在原型交付，不自动开发/部署 |

执行顺序和边界：

- 当前入口先读取下一入口的 SKILL.md 及本次必需引用，再传递上表材料；不要求用户重新喊技能名，也不回调总入口造成循环。直接使用三个入口中的任一个仍只执行用户指定范围。
- 按**产物**检查验证依赖，不只按最终产品平台：即使目标是 iOS、Android 或鸿蒙，huashu-design 产出 HTML 时也适用 webapp-testing。若阶段/平台安装筛选没有装它，用 `install --skill webapp-testing` 按真实技能目录预览、核验并在授权后补齐；不把 `--stage design` 安装成功写成整个验证环境已就绪。浏览器能力另行发现，不要求必装 Playwright MCP。
- 原型交互清单至少覆盖本次核心任务的进入、主要动作、完成/取消、返回，以及适用的输入校验、空/加载/错误状态。标出“不适用”的理由；不强加登录、支付等产品未要求的功能。
- 新增或修改可执行测试脚本仍需要 AOCI。仅用已有浏览器工具操作原型或运行已有测试不因此初始化索引；宿主要求使用专用浏览器工具时，保留上游的检查思路，按宿主允许的工具执行并说明适配。
- 三种结果分开：**生成完成**只说明文件已产出；**操作通过**只说明所测路径在所测版本可用；**G2 通过**才说明约定设计范围具备交接条件。三者都不等于真实产品验收 G5。
- 返工不是修改授权。原型制作范围已包含修复时，可在该范围内修复、重测失败用例及受影响路径，再重开 G2；只测试/只评审时只报告问题。资料或权限不变时不无限循环重试。
- 用户明确“只做方案”“只给设计方向”“只运行已有测试”“只评审”“不要修改”时，停在约定节点并列出未执行节点。跳过验证不等于验证通过，也不能给未测原型出通过结论。
- 沿用已有项目进度，只记录一个闭环条目：`需求版本 → 原型版本 → 操作用例/证据 → G2 结论 → 下一步/阻塞`。原型版本变动后，旧证据只作为历史，重测受影响范围。

### 失败回退

- 缺 diagram-design：按固定来源补装；受阻则列缺项，继续可完成的事实整理，不换回旧画图 Skill。
- 图稿检查失败：在本阶段修复结构或资源；缺渲染环境则交图源并标未渲染。
- 图与事实矛盾：回需求或架构修正，不只换颜色；变更后复核版本。
- 原型任务走不通：回产品设计；业务规则不清回需求。
- 缺账号/权限或禁止上传：停在本地方案，不绕过限制。
- 图稿或原型通过：只说明相应范围已检查，不自动开发、部署或证明生产可用。
