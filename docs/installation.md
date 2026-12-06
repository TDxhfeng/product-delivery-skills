# 安装、检查与更新

## 选择安装方式

本仓库使用普通 Skill 目录和 Python 标准库安装器，不要求购买服务或先安装全部工具。本包有一个总入口和八个独立阶段 Skill，每个都有自己的 SKILL.md 和 UI 描述。核心共同规则由阶段入口读取，默认整包安装以避免缺项。

| 方式 | 适合谁 | 注意 |
|---|---|---|
| 把 README 安装指令发给 Codex | 希望由 Agent 安装九个入口与全部已登记依赖 | 先发现、预览，再补缺；已有内容不覆盖，仍受宿主权限限制 |
| README 的 clone + install-pack | 希望检查来源和复制结果 | 推荐，Python 3.10+；九个入口比较文件树，第三方依赖另有来源收据 |
| 按 entrypoints.json 复制九个目录 | 宿主允许手工管理技能 | 九个目录保持同级，不遗漏核心 references/scripts/registry；不覆盖同名内容 |
| 宿主自己的 Skill 安装功能 | 已有受信任安装器 | 逐个选择 entrypoints.json 对应目录，并保留核心；是否支持多目录以工具能力为准 |

没有为本仓库发布插件市场包，因此不提供虚构的 `/plugin install` 命令。第三方通用安装器可能支持该目录，但未验证的命令不列作推荐路线。

## Codex 自动安装步骤

用户可复制 [README 的安装指令](../README.md#方式一发给-codex让它完成安装)。以下供执行安装的 Agent 使用；只负责安装，不启动具体产品开发。

1. **确认环境和目录**：检查 Git、Python 3.10+ 与当前 Codex 的技能发现方式。优先使用已配置的实际技能目录；自定义 `CODEX_HOME` 时使用其 `skills` 子目录，否则默认 `$HOME/.codex/skills`。缺少必要工具或权限时说明，不绕过限制。
2. **取得并检查源码**：从本项目 GitHub 地址克隆到不冲突的目录，记录当前提交；已有检出先核对远端和工作区，不覆盖修改、不强制重置。读取 README、本指南、安装脚本和注册表，确认来源、固定版本、哈希及安装范围。不要盲目执行仓库之外的下载或安装指令。
3. **先发现已有技能**：同时检查宿主技能列表、插件和目标目录。已验证的同版本复用；其他位置的兼容技能读取实际规则并核对来源后复用。无收据不等于没有安装，也不能伪造收据或把兼容性检查写成锁定版本校验通过。无法确认或存在冲突的保留并报告，继续安装不受影响的缺项。
4. **预览并安装九个入口**：从克隆目录运行 `install-pack --dest <实际技能目录>`，确认范围后加 `--apply`。先预检全部来源与目标。已有相同文件树复用；任一冲突则在写入前停止整包，报告冲突，不在旧核心上混装新入口。源码/目标目录必须分离。
5. **预览并安装全部 Skill 依赖**：目标是 `registry.lock.json` 的完整集合，而非默认 requirements/common。没有跨目录复用项时，使用下面的全量命令；有跨目录复用项时，先预览完整集合，再把真正缺少的名称组成重复的 `--skill <名称>` 参数安装，避免重复复制。当前安装器始终附带 humanizer-zh，不能通过 `--skill` 排除。如果它只在其他位置可用、目标目录又没有可复用版本，停止会造成重复安装的批次并报告限制，不擅自复制第二份。
6. **核验并交付**：先运行 `check-pack`，再运行相应依赖 `check`，核对九个入口文件树、各依赖来源和实际 SKILL.md。分别报告已安装、已复用、冲突、失败与待授权项；`check` 的非零退出不能直接忽略。脚本看不到的插件技能单独记录位置和检查依据，不冒称脚本已验证。重载后的宿主发现需要实际检查，当前会话无法刷新时明确告诉用户下一步。

下面从仓库根目录执行，以 Codex 默认目录为例；使用自定义目录时统一替换 `--dest`。不需要再次执行已核验完成的步骤。

```sh
# 先预览：不联网、不写入
python skills/product-delivery/scripts/dependencies.py install-pack --dest "$HOME/.codex/skills"
python skills/product-delivery/scripts/dependencies.py install --stage all --platform all --dest "$HOME/.codex/skills"

# 用户已授权安装后写入；同名冲突仍会保留
python skills/product-delivery/scripts/dependencies.py install-pack --dest "$HOME/.codex/skills" --apply
python skills/product-delivery/scripts/dependencies.py install --stage all --platform all --dest "$HOME/.codex/skills" --apply

# 核验九个入口及完整依赖集合
python skills/product-delivery/scripts/dependencies.py check-pack --dest "$HOME/.codex/skills"
python skills/product-delivery/scripts/dependencies.py check --stage all --platform all --dest "$HOME/.codex/skills"
```

全量选择包含专项技能，不需要逐个平台重复执行。某项失败时保留已成功的安装，修复原因后复用结果，只补缺项；无法完成就报告实际状态，不承诺“发送一次就必然全部成功”。SDK、MCP、浏览器、数据库、签名与服务账号不属于 Skill 复制。完整安装请求另需按下一节准备 AOCI 编码运行时；不得把 Skill 的 check 通过当 AOCI 项目接入完成。

完成后给用户这一条开始使用的示例：

```text
$product-delivery 我想做一个产品，思路是：……
先梳理用户问题、第一版范围与产品形态，只做需求和规划，不编码、不发布。
```

### 安装范围与验证边界

`install-pack` 安装 `entrypoints.json` 中的九个入口，`check-pack` 对照克隆源码核验；两个命令不接受阶段/专业技能筛选。旧 `install-self` 保留兼容，只安装总入口，不能用它声称装齐九个入口。第三方专业依赖仍用 `install` / `check`，与整包入口安装分开。

整包会在写入前检查所有来源、名称、共享核心和同名冲突；复制途中发生磁盘等错误时仍可能留下已安装项，报告部分结果并重试缺项，不声称跨目录原子事务。文件复制、宿主发现和实际执行是三个不同结果。隔离验证与本机同步记录见 [独立入口记录](entrypoints-plan.md)。

## 编码工具 AOCI 的准备与项目接入

AOCI-CODE 是 CLI/MCP，不在 35 个 Skill 的复制清单中。按 [AOCI 指南](../skills/product-delivery/references/aoci.md) 与 [接入锁文件](../skills/product-delivery/integrations.lock.json) 分开处理：

1. 复用或下载匹配系统/架构的锁定版本，按官方流程核对校验和与二进制身份，报告实际验证级别。
2. 没有产品项目目录或初始化授权时，只准备稳定路径的工具，报告“运行时已准备、项目待接入”，不初始化当前无关仓库。
3. 明确目标项目后，说明 init 可能写项目 AGENTS.md 托管块、索引和 MCP 配置；保留既有内容，初始化仅作用于该项目，不修改全局规则。已有 Baseline 不重建。
4. 发现实际 MCP 工具并完成首次索引建设；如果需要刷新宿主或人工批准，明确停止点。init、scan、MCP 连接和语义索引建设是不同结果。
5. 编码前检查有效索引上下文；每个增量结束维护并核验。只读分析或运行已有测试可独立执行，新增测试和修复属于编码。

当前锁定 v0.2.0-rc12，采用 FSL-1.1-MIT；不把它说成普通 MIT Skill。不得为“一键完成”绕过版本校验、授权或伪造索引状态。

## 从零安装

从 [README](../README.md#安装) 复制当前宿主的命令。Windows PowerShell 与常见 Unix shell 都可用 `$HOME`；自定义目录需传实际路径。

安装后应有以下同级目录；每个入口都有 `SKILL.md` 与 `agents/openai.yaml`：

```text
<宿主技能目录>/
├── product-delivery/       # 总入口，共同规则、安装器与依赖清单
├── product-requirements/   # 需求规划
├── product-design/         # 产品设计
├── product-architecture/   # 技术架构
├── product-development/    # 开发实现
├── product-review/         # 分阶段评审
├── product-testing/        # 测试验收
├── product-release/        # 发布运维
├── product-operations/     # 运营迭代
└── humanizer-zh/           # 必需的文档依赖
```

重新加载后让宿主确认能发现九个名称与中文职责，并能从阶段入口读取共享核心。阶段入口不是完全脱离核心的单文件包；缺核心或只有旧版核心时停止并补齐。AOCI 运行时和产品项目配置不包含在以上 Skill 目录复制里。

## 当前阶段缺什么

以下从克隆的仓库根目录运行；主技能安装后也可用其脚本绝对路径执行。示例以 Codex 默认目录为例，其他宿主改 `--dest`。

```sh
# 只检查；缺项、来源不明或冲突时退出 1
python skills/product-delivery/scripts/dependencies.py check --stage design --platform web,desktop --dest "$HOME/.codex/skills"

# 预览，不联网、不写入
python skills/product-delivery/scripts/dependencies.py install --stage design --platform web,desktop --dest "$HOME/.codex/skills"

# 明确允许后，仅安装缺项
python skills/product-delivery/scripts/dependencies.py install --stage design --platform web,desktop --dest "$HOME/.codex/skills" --apply

# 专项技能按名称选；仍包含必需的 humanizer-zh
python skills/product-delivery/scripts/dependencies.py install --skill observability-designer --dest "$HOME/.codex/skills" --apply
```

default 为 requirements + common。未登记的 desktop 等标签只提示缺少专属依赖，仍选通用能力；不代表桌面产品不能做。专项依赖不随单阶段默认安装。

已经在宿主插件、项目目录或其他位置安装的技能，Agent 应先发现并审查，能复用就不再运行安装器补装。脚本只检查 `--dest`，不能搜遍所有宿主安装位置。

## 工具和 MCP 怎么处理

Skill、工具链、外部连接分别检查：

1. Skill：读取实际文件，确认范围和来源。
2. 工具：检查 Git/Python、项目运行时、SDK、编译/测试工具的实际版本。按项目声明和官方安装方式准备。
3. MCP：编码时 AOCI 是前置，其他连接按任务选择。优先使用已连接插件；查看真实工具列表，再用最小权限做只读检查。账号授权由用户完成。

缺少可选 MCP 时先用本地文件、已授权 CLI 或脱敏导出。AOCI 缺失时可以分析或运行已有测试，但不能绕过编码前置去写代码。没有设备、签名、账号或必要权限时，停止受影响的构建/发布，不影响其余可执行工作。官方入口与替代路径见 [工具与 MCP](../skills/product-delivery/references/dependencies.md#可选-mcp)。

## 更新与恢复

先保存工作区变更，再在克隆目录更新源码。不要把 `git pull` 当成已经更新宿主内的安装副本。

安装器没有强制覆盖/升级模式。旧主技能或依赖若与新版本冲突：检查差异与来源 → 备份旧目录到技能根目录之外 → 用户确认后移走旧目录 → 安装新版本 → 核对宿主加载与项目验证。未经确认不清理用户修改。

恢复时将新目录移出技能根目录，并把保存的旧目录放回原位置；重载宿主后确认版本。没有旧备份时，可从已知 Git 提交取得原文件，但不保证恢复未提交的个人修改。不要对不确定的路径递归删除。

## 常见故障

| 现象 | 原因/检查 | 下一步 |
|---|---|---|
| 找不到 python | 未安装或命令不在 PATH | 查官方安装/系统包管理；Windows 可试 py -3 |
| Agent 找不到技能 | 目录不对、遗漏 SKILL.md、未重载 | 检查实际宿主目录和技能发现；不反复复制 |
| existing-unverified | 同名技能无本安装器收据 | 保留，核对来源/能力后复用；不要伪造收据 |
| conflict | 版本、内容、额外文件或收据不一致 | 查看差异，按更新流程处理，不覆盖 |
| 下载或 SHA256 失败 | 网络问题或归档不匹配 | 停止该项，核对固定来源；不关闭哈希验证 |
| check 退出 1 | 至少一项未验证可用 | 看逐项状态，不等于脚本崩溃 |
| SDK/账号/设备缺失 | Skill 安装不包含这些环境 | 补当前需要的项，其他工作继续；不冒称验证 |

当前整包测试范围见 [独立入口记录](entrypoints-plan.md)；此前依赖安装测试保留在 [历史验证](lifecycle-validation.md)。多宿主安装路径示例不等于所有宿主实际加载测试均已通过。

## 图表与原型能力

图表专项依赖已进入全量 Skill 安装；按需可用 --skill mermaid-diagrams、--skill drawio、--skill ui-ux-pro-max、--skill visual-explainer。此安装器只复制技能及许可，不注册 draw.io/Figma MCP，也不登录服务。已有兼容安装保留复用；具体预览命令、官方端点和验证步骤见 [图表与原型](../skills/product-delivery/references/dependencies.md#图表与原型)。
