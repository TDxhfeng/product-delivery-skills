---
name: product-testing
description: Skills/MCP 调用链入口；按给定版本、用例与验收条件执行产品测试，记录通过、失败和未测项；支持指定回归或验收，不自动修复；新增测试代码必须先就绪 AOCI。
---

# 测试验收

这是独立的调用链阶段入口，负责发现和衔接现有专业 Skills、CLI 与 MCP，不另写一套专业方法；可单独使用，也可由 product-delivery 总入口选择。不要求用户先调用总入口，不因阶段完成自动执行下一阶段。

## 共同规则与阶段依据

1. 先读取 [共同规则](../product-delivery/references/common.md)。它与本 Skill 一起安装在同级 product-delivery 目录；宿主布局不同则通过技能发现定位真实核心目录。缺文件或只有旧版核心时停止并报告安装缺项，不能绕过规则。
2. 读取核心 `references/stages.md` 中 **6. 测试 test**，按当前任务选取必要步骤；单步/组合/指定检查范围遵守核心 `references/usage-modes.md`。不要返回总入口造成循环，也不要加载全部阶段来重跑项目。
3. 按需读取核心 `references/reviews.md`、`references/platforms.md`。相对路径从核心实际目录解析；不能猜宿主工具、SDK、账号或 MCP 已可用。
4. 所有文档性输出先读 humanizer-zh，专业内容完成后精简表达并核对事实。任何代码写入都先执行核心 `references/aoci.md`：AOCI MCP 与有效索引未就绪不写，结束后维护并验证索引。纯读工作和已有测试可独立执行。

## 本阶段执行

- 只补本次对象、版本、范围、预期及必要上游依据；已确认的信息不重问。
- 主要专业能力：webapp-testing、适用 senior-qa、senior-security、systematic-debugging、verification-before-completion。读取真实 SKILL.md 及本次必需引用，保留原生触发、主动检查与必要后续转交；缺依赖按核心 `references/dependencies.md` 处理。
- 真实测试记录、缺陷和 G5 或待验收项。运行已有测试不需为此初始化 AOCI；新增/修改测试代码需授权并走 AOCI。测试环境、数据与命令副作用先核对。
- 完成后报告交付、依据、未测/阻塞项与建议下一步；只有本次已授权组合才继续。用户只要评审或方案时不自行实现。

- 原型检查执行核心 `references/dependencies.md` 的“原型交付闭环”：接收需求、原型版本、打开方式与交互清单，实际走通核心任务、返回、取消及适用异常路径，逐条记录动作、预期、实际和证据。HTML 原型可按 webapp-testing 方法验证；Figma 要检查可播放原型，不是只看画布。
- 此时交付的是 **G2 的操作证据，不是 G5 产品验收**。在已授权原型组合中，通过后读取 product-review 并交接；失败则报告退回设计或需求，纯测试不自动修复。单独“只测试”到结果即停；缺浏览器/权限标未测，截图或页面能打开不算交互通过。

## 调用示例

```text
$product-testing 只运行已有的权限回归测试，逐项报告结果与证据，不自动修复。
```
