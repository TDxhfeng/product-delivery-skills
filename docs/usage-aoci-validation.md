# 使用模式与 AOCI 接入验证（历史记录）

> 历史记录：以下保留当时的单入口实现与验证。当前已改为九个独立入口，见 [独立入口实施记录](entrypoints-plan.md)。

日期：2026-12-06。基线提交：`43c8782a8f829ef5a1613e40f93683d0f07d4251`。原文件和 SHA256 保留于本地忽略目录；没有修改使用者的全局 Skill/MCP 配置或真实产品索引。

## 本轮变化

- README 增加标准入口表、逐入口输入/示例/交付和实际 Skills；使用手册提供 20 环节及各类工作对象的例子。
- 单步、组合、指定检查/测试成为明确模式。组合只执行选定范围，前置不通过停止受影响下游；检查不默认修复。
- AOCI-CODE 是每个编码增量的工具前置，任何入口发生代码写入都适用。它不计入 31 个 Skill 依赖；锁定接入信息独立保存。
- 图、运行规则、安装指令、使用清单和许可说明同步。

这是 Agent 指令层的工作流，不是新增了一个自动调度服务、测试引擎或不可绕过的系统钩子。没有伪造八个宿主原生命令，也没有宣称所有宿主实际行为测试完成。

## 实际检查

| 对象 | 命令/方法 | 实际结果与边界 |
|---|---|---|
| 回归测试 | `python -m unittest discover -s tests -v` | 35 项：34 通过、1 跳过，退出 0；跳过项需要本机创建符号链接 |
| 主技能格式 | skill-creator `quick_validate.py skills/product-delivery` | Skill is valid，退出 0 |
| 主技能复制 | 安装器 `install-self`，独立新目录 | 安装成功；检查新增规则、接入锁与文件树，不替换当前用户安装 |
| 既有依赖核验 | `check --stage all --platform all`，前次隔离目录 | 31 个 Skill 均 verified，退出 0；没有把 AOCI 当作 SKILL.md 复制 |
| 清单与链接 | 对照 registry.lock.json、检查 Markdown 文件/锚点 | 31 项对应完整，8 项标为专项；没有缺失的本地链接 |
| 架构图 | Python 标准库生成 SVG；Mermaid CLI 12.2.0 解析连线图 | 生成成功，图源一致；本地截图核对文字与布局 |
| 隔离 AOCI | 下列真实 CLI 与 stdio MCP 检查 | 证明工具与协议基本可用，不证明语义索引已经建设或宿主已加载 |

安装器逻辑和测试文件本轮没有改动；没有为文案改动编造 RED/GREEN。图生成器仅修改图中说明数据，由原有重复生成/安全文本测试和实际渲染检查覆盖。

## AOCI 版本与供应链边界

来源为 [aoci-spec/aoci-code v0.2.0-rc12](https://github.com/aoci-spec/aoci-code/releases/tag/v0.2.0-rc12)，发布提交 `83ac6f7ac0f7e53eeaad4dc07c6899ce2de83625`。

- 核对上游目录：没有 `SKILL.md`；许可为 FSL-1.1-MIT，不标为 MIT。
- 下载并核对 Windows amd64 包、SHA256SUMS 与 Release Manifest 的公开资产摘要；所用归档与 SHA256SUMS 一致。
- Windows 归档 SHA256：`fb6f5f912ad3715a7851df646ce37010c6bc03801c0f8139ff862c81ed24b95b`。
- `aoci --version` 返回 `0.2.0-rc12` 及以上提交；`capabilities` 报告九个 MCP 工具。
- 接入锁列出六个 OS/CPU 包，哈希与上游校验清单对照；**只运行了 Windows amd64**，未运行其他五个平台包。
- 完成的是基础归档/身份校验；未完成 Cosign 发布者签名和完整 provenance/SBOM 验证。不把下载到签名文件或 API 摘要相符写成签名认证通过。

本仓库不提交下载的二进制或第三方正文，不对许可做超出来源文本的法律结论。

## 隔离 CLI / MCP 实录摘要

在独立、可丢弃的 Git fixture 中，以明确绝对路径运行；未对真实项目 init。

| 输入 | 退出/结果 |
|---|---|
| `aoci --version` | 0，版本与发布提交一致 |
| `aoci capabilities` | 0，九个 MCP 工具 |
| `aoci --repo <fixture> init --locale zh-CN --agent codex` | 0，只写 fixture 内配置/索引骨架 |
| `aoci --repo <fixture> scan --json` | 0，建立该 fixture 的基线 |
| stdio MCP initialize、tools/list | 返回九个真实工具及 schema |
| stdio MCP tools/call：aoci_rules | 返回实时规则；没有工具错误 |
| `aoci --repo <fixture> verify --json` | **1**；结构有效，但 `governance_aligned=false` |
| `aoci --repo <fixture> check --json` | **1**；`ok=false`、存在 `code_missing` |

两个非零结果是预期的未就绪状态：只完成初始化/扫描，还没有由宿主 Agent 阅读源码并建设语义索引。没有调用或伪造索引完成、有效认知收据或终态对齐证明。通过手工 stdio 客户端发现工具，也不等于当前 Codex 会话已经加载了 AOCI 插件。

## 独立审查与四个使用场景

独立审查者运行了 35 项测试并核对上游与原始记录，指出两处问题：开发步骤可能先写脚手架/CI 后才检查 AOCI；评审失败后的文字可能被误读为自动修复。已把 AOCI 检查前移到首个写入之前，并将评审/测试默认行为改为只列返工项；实际修复需已有授权及就绪的 AOCI。文字、连线图与 SVG 同步，完整测试再次通过。未进行第二次独立审查。

| 请求 | 应执行的范围 | 应停止的范围 |
|---|---|---|
| 只有接口文档，只审权限 | 分析角色/对象/操作边界，缺模型时标不可判定 | 不补全套 PRD、不改文件，不声称验证了运行时权限 |
| 需求 → G1 → 设计，G1 不通过 | 交需求、问题依据与返工点 | 设计未执行，不带阻塞继续 |
| 只有现成用例，AOCI 未接入 | 核对版本/环境/副作用后执行指定用例并记录证据 | 不初始化 AOCI、不修业务或测试代码 |
| 修复测试失败，AOCI 未连接/漂移 | 可复跑与只读定位；按明确目标/授权处理连接或漂移 | AOCI 就绪前不写代码，不 force 重扫；测试和索引未分别验证不称完成 |

这些是规则走查，不是全新宿主的端到端行为实验。

## 核心文件 SHA256

| 文件 | SHA256 |
|---|---|
| `skills/product-delivery/SKILL.md` | `21c264ab8a9a28336f74705d53455ca0c9ee7dd2c85ae966c3339014362447f3` |
| `skills/product-delivery/references/usage-modes.md` | `3dfb4e3b2e8fcaf50fe41ed872f25d8be5cf752376e88d70c011ade4063cdaeb` |
| `skills/product-delivery/references/aoci.md` | `1055961138a00f1436393c9beac294ce744bbb2e015f73bf878f964319050452` |
| `skills/product-delivery/integrations.lock.json` | `abceeafdf777ba83f7611f9352a986c9e41194771d5f4c6fdc5bb2222cefe0c9` |
| `docs/scripts/render_architecture.py` | `6e8b9211d9a9da6da32804ac3c0326a02c2701a7c78a98717e12d44b82c62299` |
| `docs/assets/architecture.svg` | `ef72e9fd0abfcf952b56e82933afa8ad4c29023ee9efb0a0a5260b995760f9d2` |

## 恢复与未验证项

源码可在额外检出目录对照基线提交，保持本次交付不被重置；已有技能未被覆盖，安装更新/恢复遵循 [安装指南](installation.md#更新与恢复)。隔离 AOCI 的工程和记录仅在本地忽略目录，不向用户真实项目复制机器绑定配置。

尚未验证真实产品的首次语义索引建设、宿主认知读取/确认、代码变更到索引维护的完整链路、其他 AOCI 平台、数据库接入和产品端到端测试。最终远端提交与 CI 以交付说明和 [Actions](https://github.com/TDxhfeng/product-delivery-skills/actions) 为准。
