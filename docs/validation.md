# 验证记录（历史记录）

> 历史记录：以下保留当时的单入口实现与验证。当前已改为九个独立入口，见 [独立入口实施记录](entrypoints-plan.md)。

> 此文记录初始版本的验证，不代表后续改动已通过。当前修订见 [本轮验证](lifecycle-validation.md)。

日期：2026-12-06。发布前本地验证环境：Windows、Python 3.10。测试使用独立临时目录，没有覆盖使用者已有技能，也没有运行第三方业务脚本。

本次验证版本的 SHA256：

| 文件 | SHA256 |
|---|---|
| dependencies.py | `fc69fe42108d647ef58aca29d8b0e6cb7ba1edfe174be31fb2529500c3f3926c` |
| test_dependencies.py | `b6fcc2792f00e88f95a69e5172bd4d7382d71c3eccb9c6309e8a4e56a8ac46a5` |
| registry.lock.json | `485093806d8e28ab87cf89221c6971c1d32bd93095555abeb399fc3656ed9d76` |

## 安装器自动化测试

命令：

```sh
python -m unittest discover -s tests -v
```

结果：25 项测试，24 项通过、1 项跳过，退出码 0。

跳过项为本地收据符号链接测试：当前 Windows 主机不允许创建该符号链接。归档中的符号链接拒绝测试实际通过。Linux/macOS 的相应用例由仓库 CI 执行，需以实际运行结果为准。

测试覆盖首次与重复安装、中文路径、已有技能保护、内容与版本冲突、下载失败、归档哈希、路径逃逸、Windows 大小写碰撞、所选内容中的链接、无关子树链接、缺入口、名称不符、收据形状与提交失败、源目录重叠、CLI 预览和退出码。

## 真实下载与全量安装

在 Git 忽略的隔离目录执行：

```sh
python skills/product-delivery/scripts/dependencies.py install --stage all --platform all --dest .local/smoke-v2 --apply
python skills/product-delivery/scripts/dependencies.py install --stage all --platform all --dest .local/smoke-v2 --apply
python skills/product-delivery/scripts/dependencies.py check --stage all --platform all --dest .local/smoke-v2
```

- 第一次：23 个依赖均返回 `installed`，退出码 0。
- 第二次：23 个依赖均返回 `verified`，退出码 0；复用原目录。
- 独立检查：23 个依赖均返回 `verified`，退出码 0。
- 安装后共 217 个文件，包含上游文件、许可副本和来源收据；不提交这些副本到公开仓库。

固定来源共 5 个，均核对完整提交号和下载归档 SHA256。Vercel 所选技能只有 front matter 中的 MIT 声明，没有独立 LICENSE，已在第三方说明中保留这一差异。

## 主技能与静态检查

- `install-self --dest .local/self-smoke --apply`：第一次 `installed`，第二次 `verified`，退出码均为 0。
- Codex skill-creator 的 `quick_validate.py`：`Skill is valid!`。它只验证格式，不代表行为或产品交付成功。
- 源代码、注册表和文档使用 UTF-8；本机已有同名旧版主技能未覆盖。
- 从公开 GitHub 地址重新 clone 后，执行主技能安装与重复安装，分别返回 `installed` 和 `verified`，退出码均为 0。
- 仓库内 Markdown 文件链接检查通过；待公开文件的个人路径和常见密钥模式扫描通过。模式扫描不能证明不存在任何形式的敏感内容，发布前同时人工检查了文件清单。

## 公开仓库核对

已匿名读取仓库及 README、完整方案、SKILL.md、注册表和安装器，内容与本地发布文件一致。注册表按仓库 `.gitattributes` 统一 LF 换行，以上 SHA256 对应统一后的公开文件。

仓库为 public，默认分支 main；协作者列表只包含所有者 TDxhfeng，待接受邀请为 0，自动合并关闭。没有授予其他用户写入权限；账号已有授权应用的权限不属于本次协作者列表审计范围。

## 独立审查与修复

独立审查者未参与实现，并运行了修复前测试与隔离场景：

1. 只做 Android 需求：选择 humanizer-zh 和三个产品技能，不装 SDK，预览不创建目录。
2. Windows 上要求 iOS 真机验收：流程明确需要可用构建环境与真实设备证据，没有时只能标未验证。此项是路由推演，不是真机测试。
3. 已有无收据 humanizer-zh：实际安装拒绝覆盖，原文件哈希和修改时间不变，没有下载。

审查指出收据读取、提交顺序、源码内自安装和缓存路径的问题。实现者补充失败测试后修复，并运行最终全套测试。收据现在与技能目录一起提交；无效 JSON 结构报告冲突；链接收据不受信任；源内安装被拒绝。未进行第二次独立审查，不将实现者复验写成独立复审。

真实安装还发现上游仓库的非选中目录含合法符号链接。修复后只拒绝要安装内容里的链接，不解包无关子树；全量安装复测通过。

## 文档检查与边界

按 humanizer-zh 核对文档，保留命令、路径、数据、原始状态与许可信息。文档润色没有量化自评分，也不作为功能验证证据。

尚未完成：

- 不同宿主实际加载并跑完整产品流程。
- iOS、Android、HarmonyOS 真机、签名与商店发布。
- Flutter/React Native 真实产品构建及完整测试。
- 所列 MCP 的账号授权和实际服务调用。
- 整个产品从需求到生产上线的端到端验收。

CI 工作流覆盖 Windows、Linux 和 macOS 的安装器单元测试，不能替代上述平台和产品验证。公开 CI 结果请查看仓库 Actions。
