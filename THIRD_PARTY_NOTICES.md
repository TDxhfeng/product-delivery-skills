# 第三方来源

本仓库编写自己的编排规则和安装工具，只保存第三方来源与版本信息，不重新发布第三方 Skill 正文。用户按需安装时，上游文件原样保留，并另外保存 `_upstream-license.txt`。

| 来源 | 本次选用范围 | 上游许可信息 |
|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 计划、TDD、调试、评审和验证 | 根目录 LICENSE：MIT；Jesse Vincent |
| [anthropics/skills](https://github.com/anthropics/skills) | frontend-design、webapp-testing | 各技能 LICENSE.txt：Apache-2.0；不推定同仓库其他技能采用相同许可 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 注册表列出的产品、工程、项目管理、运营与运维技能 | 根目录 LICENSE：MIT；Alireza Rezvani |
| [op7418/Humanizer-zh](https://github.com/op7418/Humanizer-zh) | humanizer-zh | 根目录 LICENSE：MIT；歸藏 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | vercel-react-native-skills | 所选 SKILL.md 声明 MIT；本次锁定归档没有独立 LICENSE，安装器另存该声明文件，不补造许可证原文 |

固定提交、路径与哈希见 [注册表](skills/product-delivery/registry.lock.json)。上游参考和署名随其原文件保留，不全局替换其中的 stop-slop 等来源名称。本项目的文档工作流只调用 humanizer-zh。

README 的组织参考了 Superpowers、Humanizer-zh 和 Vercel Agent Skills 的用途介绍、安装、示例、支持范围与许可分区，正文为本项目编写。外部官方工具与 MCP 文档仅链接引用，不打包其软件或条款。


本轮 README 另外参考了 Anthropic Skills 与 Claude Skills 的安装分区、首次使用示例和贡献说明。参考的是信息组织，不复制宣传语或不适用的安装机制；本仓库没有提供 plugin marketplace 或通用一键发布能力。

优先从高星候选中选依赖，但须满足适用范围、许可与安全要求。仓库星数快照（2026-12-06）：Superpowers 333,479；Anthropic Skills 204,894；Vercel Agent Skills 35,504；Claude Skills 30,959；Humanizer-zh 24,424。星数属于来源仓库，不代表单个 Skill 的质量，也不是全 GitHub 排名。固定版本与路径以注册表为准。
