# 安装、检查与更新

## 选择安装方式

本仓库使用普通 Skill 目录和 Python 标准库安装器，不要求购买服务或先安装全部工具。主技能只有一个，八个阶段不是八个独立安装包。

| 方式 | 适合谁 | 注意 |
|---|---|---|
| README 的 clone + install-self | 希望检查来源和复制结果 | 推荐，Python 3.10+；主技能比较文件树，第三方依赖另有来源收据 |
| 手工复制 skills/product-delivery | 宿主允许手工管理技能 | 整个目录复制，不遗漏 references/scripts/registry；不覆盖同名内容 |
| 宿主自己的 Skill 安装功能 | 已有受信任安装器 | 指向本仓库的 skills/product-delivery；是否支持子目录以工具能力为准 |

没有为本仓库发布插件市场包，因此不提供虚构的 `/plugin install` 命令。第三方通用安装器可能支持该目录，但未验证的命令不列作推荐路线。

## 从零安装

从 [README](../README.md#安装) 复制当前宿主的命令。Windows PowerShell 与常见 Unix shell 都可用 `$HOME`；自定义目录需传实际路径。

安装后应有：

```text
<宿主技能目录>/
├── product-delivery/
│   ├── SKILL.md
│   ├── references/
│   ├── assets/progress.md
│   ├── scripts/dependencies.py
│   └── registry.lock.json
└── humanizer-zh/
    └── SKILL.md
```

先重新加载，再让 Agent 确认能发现和读取这两个技能。没有加载成功时不要急着安装专业依赖。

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
3. MCP：优先使用已连接插件；查看真实工具列表，再用最小权限做只读检查。账号授权由用户完成。

没有 MCP 时先用本地文件、已授权 CLI 或脱敏导出。没有设备、签名、账号或必要权限时，停止受影响的构建/发布，不影响其余可执行工作。官方入口与替代路径见 [工具与 MCP](../skills/product-delivery/references/dependencies.md#可选-mcp)。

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

现有测试范围见 [验证记录](lifecycle-validation.md)。多宿主安装路径示例不等于所有宿主实际加载测试均已通过。
