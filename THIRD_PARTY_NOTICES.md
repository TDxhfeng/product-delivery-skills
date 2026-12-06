# 第三方来源

本仓库编写自己的编排规则和安装工具，只保存第三方来源与版本信息，不重新发布第三方 Skill 正文。用户按需安装时，上游文件原样保留，并另外保存 `_upstream-license.txt`。

| 来源 | 本次选用范围 | 上游许可信息 |
|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 计划、TDD、调试、评审和验证 | 根目录 LICENSE：MIT；Jesse Vincent |
| [anthropics/skills](https://github.com/anthropics/skills) | frontend-design、webapp-testing | 各技能 LICENSE.txt：Apache-2.0；不推定同仓库其他技能采用相同许可 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 注册表列出的产品和工程技能 | 根目录 LICENSE：MIT；Alireza Rezvani |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) | humanizer-zh | 根目录 LICENSE：MIT；歸藏 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | vercel-react-native-skills | 所选 SKILL.md 声明 MIT；本次锁定归档没有独立 LICENSE，安装器另存该声明文件，不补造许可证原文 |

固定提交、路径与哈希见 [注册表](skills/product-delivery/registry.lock.json)。上游参考和署名随其原文件保留，不全局替换其中的 stop-slop 等来源名称。本项目的文档工作流只调用 humanizer-zh。

README 的组织参考了 Superpowers、Humanizer-zh 和 Vercel Agent Skills 的用途介绍、安装、示例、支持范围与许可分区，正文为本项目编写。外部官方工具与 MCP 文档仅链接引用，不打包其软件或条款。
