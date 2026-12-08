---
name: product-design
description: Skills/MCP 调用链入口；根据产品需求设计业务流程、功能结构与分形态体验，整理原型和设计评审；用于产品、Web、手机或桌面体验设计，不默认实现代码。
---

# 产品设计

这是独立的调用链阶段入口，负责发现和衔接现有专业 Skills、CLI 与 MCP，不另写一套专业方法；可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **2. 产品设计 design**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/platforms.md`、`references/reviews.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：ux-researcher-designer、product-manager-toolkit；按需 frontend-design、apple-hig-expert。读取真实 SKILL.md 及本次必需引用，保留原生触发、主动检查与必要后续转交；缺依赖按核心 `references/dependencies.md` 处理。
- 产品流程、对象状态、本期分形态体验、异常与 G2。先区分产品设计和各端体验；不预建未来候选，也不拿页面缩放代替分端设计。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 区分三个对象：流程/旅程/信息架构图用 diagram-design；网页 UI 用 ui-ux-pro-max，涉及实现再用 frontend-design；页面与交互原型用 UX/产品技能和按需 Figma MCP。其他形态按对应规范，不用图表技能替代 UI 设计。具体见核心 `references/dependencies.md` 的“图表与原型”。

## 调用示例

```text
$product-design 按这份需求设计本期产品流程和原型，完成设计评审，不写代码。
```
