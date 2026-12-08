---
name: product-delivery
description: Skills/MCP 调用链入口；产品协作总入口，用于从零立项、不确定下一步、接续进度或组合多个产品阶段；按目标选择独立的需求、设计、架构、开发、评审、测试、发布运维及运营迭代技能，管理范围和交接，不默认执行全流程。
---

# 产品交付 Skills 调用链 · 总入口

本包是现有 Skills、CLI 和 MCP 的调用链工具，包含一个总入口和八个阶段编排入口；不替代上游专业技能。每个目录都有自己的 SKILL.md、名称与描述，可由宿主分别发现。总入口负责选路、组合与续接，阶段入口负责执行当前工作；不是后台调度服务，也不存在通用的“调用 Skill API”。

## 开始前

先读取 [共同规则](references/common.md)，所有入口都适用 humanizer-zh、AOCI、范围、授权与证据要求。缺少共同规则说明安装不完整，停止对应任务并按 [安装指南](references/dependencies.md) 补齐，不能改用旧规则继续。

## 选择独立入口

| 任务 | Skill | 依赖筛选参数 |
|---|---|---|
| 需求规划 | `$product-requirements` | requirements |
| 产品设计 | `$product-design` | design |
| 技术架构 | `$product-architecture` | architecture |
| 开发实现 | `$product-development` | develop |
| 分阶段评审 | `$product-review` | review |
| 测试验收 | `$product-testing` | test |
| 发布运维 | `$product-release` | release |
| 运营迭代 | `$product-operations` | iterate |

终端安装器的 `--stage` 只用于选择第三方依赖，不是宿主 Skill 名。旧写法 `$product-delivery 需求：……` 仍可作为自然语言路由，但新示例优先使用独立入口。

## 路由和组合

先读 [意图路由与触发调试](references/usage-modes.md#按意图选择入口和依赖)。按动作、对象和否定范围选择入口；“不要画图”“只评审”“只运行已有测试”不能被关键词误触发为画图、修改或编码。Skills 必须实际读取，MCP 必须实际发现，不把路由计划写成已调用。

1. 核对项目规则、已有材料、版本、本次范围与停止点。全流程新项目逐步明确第一版与产品形态；单步只补当前必需依据，不强制重新规划。
2. 找到所选阶段的实际 SKILL.md。标准安装在本目录的同级目录；宿主另有安装布局时以实际发现位置为准。缺阶段就报告缺项，不虚构调用成功。
3. 读取该阶段并执行；已经进入阶段后，不再递归调用本总入口。阶段默认只做当前工作，只有用户选择的组合才继续下一节点。
4. 多步组合按依赖顺序交接文件、版本、结论和未决问题。阻塞只停止受影响的下游，不自动并行 Agent、修复、合并或发布。
5. 继续项目时核对真实文件与测试，不重做仍有效的结果。交付当前成果、未完成项与下一步。

辅助操作仍由总入口处理：检查环境只读、不安装；继续复核进度；导出文档只转换已确认内容，并检查实际导出文件。

## 示例

```text
$product-delivery 组合：先用 $product-requirements 整理需求，再用 $product-review 做需求评审，
通过后用 $product-design 做产品设计。只做到设计，不编码；前置不通过就停。
```

```text
$product-delivery 继续：读取项目的进度、版本和交付物，判断下一项工作，调用对应独立入口。
```
