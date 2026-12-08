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


## 使用方式参考与 AOCI 接入

- [TDxhfeng/ASu-skills](https://github.com/TDxhfeng/ASu-skills/tree/5d6592acadcd77385a884c1de042986486cfe2bc)：参考按当前问题选择入口、独立调用和组合交接的组织方式；不复制其求职技能、CLI 或插件代码。本项目仍保持自己的一个主入口和八个阶段入口。
- [aoci-spec/aoci-code v0.2.0-rc12](https://github.com/aoci-spec/aoci-code/releases/tag/v0.2.0-rc12)：作为编码必需的 CLI/MCP 工具接入，不是普通 Skill。该版本采用 [FSL-1.1-MIT](https://github.com/aoci-spec/aoci-code/blob/v0.2.0-rc12/LICENSE)，不是本项目 MIT 许可。仓库只保存原创接入规则与版本/校验元数据，不分发其代码、文档正文或二进制。实际使用与再分发需遵守上游许可；未宣称得到上游背书。

## 图表与原型依赖

- [huashu-design](https://github.com/alchaincyf/huashu-design)：MIT；花叔 / alchaincyf。作为可交互原型的默认上游 Skill，保留原生触发、引用、脚本、三方向确认及授权范围内的经验复用。本仓库不重新发布其正文或素材；具体素材使用仍核对其来源与许可。
- [diagram-design](https://github.com/cathrynlavery/diagram-design)：MIT；作者 Cathryn Lavery。用于图表绘制，安装时保留原文件和许可。
- [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)：MIT。本包仅用于网页 UI 设计，不作为画图工具。
- Figma 是可选 UI/原型画布，其服务条款与本项目 MIT 分开。

本仓库锁定来源、提交与 SHA256，不复制发布第三方 Skill 正文。旧画图依赖已退出当前注册表；历史验证记录中的名称保留作事实记录，不构成安装或调用要求。
