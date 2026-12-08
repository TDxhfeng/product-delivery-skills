---
name: product-release
description: Skills/MCP 调用链入口；准备产品发布、迁移、回滚和运行交接，或诊断已上线服务故障；明确区分准备、只读排障与获授权的生产操作，不默认部署、重启或改数据。
---

# 发布运维

这是独立的调用链阶段入口，负责发现和衔接现有专业 Skills、CLI 与 MCP，不另写一套专业方法；可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **7. 发布与运维 release / ops**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/reviews.md`、`references/operations.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：senior-devops、senior-security、systematic-debugging、verification-before-completion；按需 mobile-release、observability-designer、incident-commander。读取真实 SKILL.md 及本次必需引用，保留原生触发、主动检查与必要后续转交；缺依赖按核心 `references/dependencies.md` 处理。
- 发布就绪 G6、运行手册、交接或事故证据。请求先区分发布准备、实际发布与运维；生产动作须明确目标、版本与授权，脚本修改也走 AOCI。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 部署拓扑、故障与恢复流程图统一用 diagram-design，明确实际环境、恢复条件与授权；具体见核心 `references/dependencies.md` 的“图表与原型”。

## 调用示例

```text
$product-release 只检查这个版本的发布、迁移和回滚条件，不部署、不修改生产数据。
```
