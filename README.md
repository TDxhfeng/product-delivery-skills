# Product Delivery Skills

一个总入口，八个阶段，组合已有 Skills 完成从需求到迭代的产品工作。

覆盖手机端和网页。所有文档统一使用 **humanizer-zh**；代码、配置、数据和测试原始证据不做文字润色。

这是一套由 Agent 执行的工作流程，不是自动生成并上架产品的平台。它会检查缺少的技能和工具，保留已有安装，并明确哪些结果还没有验证。

## 快速开始

需要 Git、Python 3.10+，以及能读取 `SKILL.md`、操作文件和运行命令的 Agent。

```sh
git clone https://github.com/TDxhfeng/product-delivery-skills.git
cd product-delivery-skills

# 安装主技能，不覆盖已有同名目录
python skills/product-delivery/scripts/dependencies.py install-self --dest "$HOME/.codex/skills" --apply

# 安装必需的文档技能
python skills/product-delivery/scripts/dependencies.py install --skill humanizer-zh --dest "$HOME/.codex/skills" --apply
```

以上命令可用于 PowerShell 和常见 Unix shell。使用自定义 `CODEX_HOME` 时，将 `--dest` 改成其 skills 目录；Claude Code 则改成 `$HOME/.claude/skills`。其他宿主使用其支持的技能目录。目录复制与宿主实际加载是两件事，安装后需确认宿主能发现技能。

如果已有同名技能，脚本会保留并报告，不会自动替换。下一条消息或重新加载技能后，尝试：

```text
$product-delivery 我想从零做一个产品，手机端优先，兼顾网页。
先梳理需求，不开始编码。缺少的技能先列出来。
```

`$product-delivery` 是 Codex 示例。在其他宿主中可以直接说“使用 product-delivery”，或使用该宿主的调用方式。

## 八个入口

| 入口 | 做什么 | 示例 |
|---|---|---|
| 需求 | 验证问题，确定 MVP、非目标与验收条件 | `需求：把这个想法拆成第一版范围` |
| 设计 | 用户流程、交互、视觉与异常状态 | `设计：先做手机主流程，网页只做后台` |
| 架构 | 平台与语言选择、接口、数据和技术风险 | `架构：比较原生与跨端，给出选型依据` |
| 开发 | 拆任务、写代码、运行配套测试 | `开发：按已确认计划完成第一个增量` |
| 评审 | 审查需求、设计、架构或代码 | `评审：检查全部变更，先不改文件` |
| 测试 | 按需求和平台收集验收证据 | `测试：区分网页、模拟器和真机结果` |
| 发布 | 部署、分发、商店准备与恢复方案 | `发布：只做发布前检查，不提交商店` |
| 迭代 | 分析反馈、故障与下一版优先级 | `迭代：根据这份反馈安排下一版` |

完整调用示例：`$product-delivery 架构：评估手机与网页的实现方案。`

不必手动走完八步。可以指定一个阶段，也可以让总入口根据项目进度继续。需求、设计和架构都可以提前评审，不是写完代码才检查。

辅助操作：

```text
$product-delivery 检查环境：目标是 Android 和网页，只检查，不安装。
$product-delivery 继续：读取项目进度，从上次未完成的任务接着做。
$product-delivery 导出文档：把确认过的需求导出 PDF，不改需求内容。
```

## 需要哪些 Skills？

主技能负责组合，不一次性装整个技能库。专业依赖按阶段选择；每个入口的 Skills、工具与 MCP 明细见 [阶段指南](skills/product-delivery/references/stages.md)。

首批候选按仓库星数列出，查询日期为 **2026-12-06**。星数属于整个仓库，不属于某个技能，也不代表安全或质量保证；这不是全 GitHub 排行榜。

| 来源 | Stars 快照 | 用途 |
|---|---:|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 333,479 | 计划、TDD、调试、评审与验证 |
| [anthropics/skills](https://github.com/anthropics/skills) | 204,894 | 网页设计与浏览器测试 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 35,504 | React Native / Expo 开发建议 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 30,959 | 产品、架构、前后端、QA、DevOps、手机设计与发布 |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) | 24,424 | 所有文档输出的表达与事实保护 |

来源、技能路径、完整提交号、许可证及归档 SHA256 保存在 [registry.lock.json](skills/product-delivery/registry.lock.json)。本仓库不打包上游技能正文。

### 缺少的怎么装？

先查看某阶段缺什么，再安装。以下以 iOS 设计为例：

```sh
# 预览，不联网、不写入
python skills/product-delivery/scripts/dependencies.py install --stage design --platform ios --dest "$HOME/.codex/skills"

# 安装缺项；相同且已校验的版本直接复用
python skills/product-delivery/scripts/dependencies.py install --stage design --platform ios --dest "$HOME/.codex/skills" --apply
```

也可以告诉 Agent：“允许安装当前阶段缺少的已登记技能，不覆盖已有内容。”它仍须遵守宿主权限。更多参数、已有安装复用和恢复方式见 [依赖指南](skills/product-delivery/references/dependencies.md)。

## 手机端和网页支持到哪一步？

- Web 与后端：按实际框架选择开发、测试和部署工具。
- React Native / Expo：有专属技能，仍需对应平台构建与设备验证。
- iOS：包含设计、原生开发流程与发布检查；构建和签名需要相应环境。
- Android：包含原生开发、设备测试与发布流程。
- Flutter：组合通用流程与官方 SDK、Agent 插件和可选 MCP。
- HarmonyOS：单独检查 ArkTS/ArkUI、DevEco、SDK、设备与签名，不把 Android 包算作鸿蒙验证。

**支持流程分派，不等于所有平台已做端到端验证。** 首版没有完成真实产品的手机真机、商店上架或多宿主全流程测试。详见 [平台指南](skills/product-delivery/references/platforms.md) 和 [验证记录](docs/validation.md)。

## 工具与 MCP

本地文件、终端、Git、编译器和测试工具是基础。GitHub、Figma、Playwright、Dart/Flutter、Sentry MCP 按需接入，不强制安装。账号授权由用户完成，不能把安装 Skill 当成已安装 SDK 或已连接账号。

每个 MCP 的用途、官方入口和缺失时的替代方式见 [接入说明](skills/product-delivery/references/dependencies.md#可选-mcp)。不绑定 wolai，不自动上传项目材料。

## 安全与协作边界

- 不改全局 AGENTS.md，不依赖个人路径或个人记忆。
- 不覆盖已有技能，不执行上游安装脚本；第三方脚本使用前另行审查。
- 不自动购买服务、修改生产数据、提交商店或公开产品材料。
- 不把自审写成独立评审，不把“已生成”写成“已测试”。
- 所有文档执行 humanizer-zh，但不靠自评分或字数下降证明质量。

## 常见问题

**会安装很多技能吗？** 不会。快速开始只装主技能和 humanizer-zh，专业技能按阶段补齐。

**已有同名技能怎么办？** 保留。`existing-unverified` 表示安装器没有来源收据，Agent 可以检查后复用；不会因为缺收据就删掉重装。

**必须有所有 MCP 吗？** 不需要。缺少外部连接时优先用本地或已授权 CLI；确实做不了的步骤才阻塞。

**能一条命令自动开发并上架吗？** 不能这样保证。关键决策、测试、账号和发布授权仍需要真实依据。

**公开仓库后别人能直接改吗？** 公开不赋予写权限。可以 Fork 和提 PR，是否合并由维护者决定。

## 开发与贡献

```sh
python -m unittest discover -s tests -v
```

详细方案放在 [docs/design.md](docs/design.md)，实施与验证步骤见 [docs/implementation-plan.md](docs/implementation-plan.md)。欢迎提交小范围 PR，说明解决的问题、实际测试和未验证部分；不要提交密钥、个人项目材料或未经核实的“已支持”结论。

## 来源与许可

本仓库原创内容采用 [MIT](LICENSE)。第三方依赖保留原许可证，不因被组合而改用本仓库许可证。来源、许可差异及 README 结构参考见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
