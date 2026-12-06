---
name: product-architecture
description: 比较产品的语言、框架、数据、接口与部署方案，记录技术决策并验证关键风险；用于新方案或已有系统架构调整，方案评审前不直接开发。
---

# 技术架构

这是独立阶段入口，可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **3. 架构 architecture**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/platforms.md`、`references/reviews.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：senior-architect、senior-security、senior-devops；适用工程技能。读取真实 SKILL.md 后使用，每次只选必要组合；缺依赖按核心 `references/dependencies.md` 处理。
- ADR、接口与数据契约、风险证据和 G3。只给方案时不写 PoC；获准做 PoC 也必须先就绪 AOCI，不能先写代码后补上下文。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 架构图、C4、ER、时序和部署视图按核心 `references/dependencies.md` 的“图表与原型”调用 mermaid-diagrams / drawio；需要可视化讲解才加 visual-explainer。保留源文件，渲染后核对架构事实与信任边界。

## 调用示例

```text
$product-architecture 比较这个产品适合的语言与部署方案，给选型依据和风险验证计划。
```
