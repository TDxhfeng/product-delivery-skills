---
name: product-review
description: Skills/MCP 调用链入口；独立评审产品需求、设计、架构、代码、测试证据或发布条件，输出带版本的问题和结论；默认只审不改，可单独使用，不自动重跑项目流程。
---

# 分阶段评审

这是独立的调用链阶段入口，负责发现和衔接现有专业 Skills、CLI 与 MCP，不另写一套专业方法；可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **5. 评审 review**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/reviews.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：按对象选择产品、UX、架构、安全或 QA 技能；代码用 requesting-code-review、receiving-code-review。读取真实 SKILL.md 及本次必需引用，保留原生触发、主动检查与必要后续转交；缺依赖按核心 `references/dependencies.md` 处理。
- G1–G7 中当前对象的结论、问题证据、严重度和返工点。没有独立评审者标自审；报告返工方向不等于授权修改、合并或发布。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 评审图稿时核对原始基线、需求覆盖、关系与异常路径；获准重绘才调用 diagram-design。网页 UI 评审可选 ui-ux-pro-max，两类任务不混用。交互原型还需实际证据，规则见核心 `references/dependencies.md` 的“图表与原型”。

## 调用示例

```text
$product-review 只评审这份接口的权限模型，输出证据和风险，不改文件。
```
