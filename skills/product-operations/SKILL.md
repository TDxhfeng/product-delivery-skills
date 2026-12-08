---
name: product-operations
description: Skills/MCP 调用链入口；分析产品使用数据、用户反馈和支持问题，设计验证行动、复盘及下一版范围；用于产品运营、迭代或退出规划，不把运营等同于服务器运维。
---

# 运营迭代

这是独立的调用链阶段入口，负责发现和衔接现有专业 Skills、CLI 与 MCP，不另写一套专业方法；可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **8. 运营与迭代 iterate / operate**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/operations.md`、`references/reviews.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：product-analytics、product-strategist、product-manager-toolkit；按需实验、定位、定价与支持专项。读取真实 SKILL.md 及本次必需引用，保留原生触发、主动检查与必要后续转交；缺依赖按核心 `references/dependencies.md` 处理。
- 运营分析、行动/实验、G7、下一版或退出计划。先区分分析、运营行动与迭代；不自动发消息、投放、调价或停服。技术故障处置交给 product-release。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 需要运营复盘图时，核对数据口径后调用 diagram-design；不为出图编指标，也不调用网页 UI 技能。具体见核心 `references/dependencies.md` 的“图表与原型”。

## 调用示例

```text
$product-operations 分析这份使用数据和反馈，给下一版建议，不发送用户消息、不写代码。
```
