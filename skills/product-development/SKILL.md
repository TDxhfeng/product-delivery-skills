---
name: product-development
description: Skills/MCP 调用链入口；按已确认需求、设计与架构实现可验收的产品增量，完成测试、代码评审和 AOCI 索引维护；用于功能开发、重构及获准修复，不默认部署。
---

# 开发实现

这是独立的调用链阶段入口，负责发现和衔接现有专业 Skills、CLI 与 MCP，不另写一套专业方法；可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **4. 开发 develop**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/aoci.md`、`references/reviews.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 用户要求提交分支、推送或 PR/MR 时，调度核心 `references/repository-handoff.md` 的代码托管交付子链；按授权分别处理 Git 传输和托管操作。GitHub/GitLab 专用连接不可用但网页可达时，优先 Playwright MCP 无头网页回退，回读分支、SHA、diff 与草稿请求。只开发或只本地提交不自动推送。

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：writing-plans、test-driven-development、适用工程技能、systematic-debugging、代码评审技能、verification-before-completion。读取真实 SKILL.md 及本次必需引用，保留原生触发、主动检查与必要后续转交；缺依赖按核心 `references/dependencies.md` 处理。
- 计划、实际代码、测试、G4、索引状态与运行方式。写脚手架、CI、测试和业务代码之前都须 AOCI 就绪；测试通过不替代索引对齐。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 接设计图时核对图源版本、页面状态和交互说明；Figma MCP 能力以实际发现为准。图稿与实现不一致先澄清，不把截图当完整规格；具体见核心 `references/dependencies.md` 的“图表与原型”。

## 调用示例

```text
$product-development 只实现这一项已确认任务，先检查 AOCI，完成测试、代码评审和索引核验，不部署。
```
