# 完整触发架构图

这张图描述现有 Skills / MCP 的调用链：总入口、八个阶段编排入口、上游能力、MCP 条件、评审返工和触发调试。阶段例句只是候选索引，原技能的状态触发、主动检查和后续机制继续保留。不必从第一步开始：已有材料可以直接进入对应阶段，也可以只做评审、指定测试或文档导出。

[打开完整 SVG，放大查看](assets/product-delivery-architecture.svg) · [可编辑 HTML 图源](assets/product-delivery-architecture.html)

总图看全局；[各阶段详细调用链](stage-call-chains.md)用 8 张独立横向小图展开每一步的内部调用、工具条件、交接和返工。两者引用同一套现有规则。

每个节点按 [上游优先规则](../skills/product-delivery/references/reuse.md) 选依据：原生流程与适用案例/方法优先，缺口再查本包已验证案例，最后才有据推断；关键缺项暂停。此顺序适用于直接阶段调用，不只用于总入口。

开发与评审中的分支、PR/MR 交接由 [代码托管交付子链](../skills/product-delivery/references/repository-handoff.md) 处理：不限定公网 GitHub；专用连接不可用但网页可达时，优先 Playwright MCP 无头回退。它将真实远端证据或阻塞原因交还当前阶段，不新增第十个入口。

![Skills / MCP 完整调用链](assets/product-delivery-architecture.svg)

## 怎么读

1. **顶部**：先识别动作、对象、否定范围与授权，再读取真正的入口和专业 Skill。
2. **中间从左向右**：每个阶段列出触发话语、工作内容、按需 Skills、工具/MCP、交付物和检查点。通过且在授权范围内才继续；失败按问题退回。
3. **评审横贯全程**：需求后就评审，之后还有设计、架构、代码、验收、发布与复盘检查。只评审不会自动修改。
4. **下部跨阶段规则**：文档默认 humanizer-zh；图表用 diagram-design；网页 UI 用 ui-ux-pro-max；可交互原型默认 huashu-design，明确要求时切换 Figma；每次代码写入都先检查 AOCI。
5. **原型子流程**：product-design 制作 → product-testing 实际操作 → product-review 做 G2；失败按问题退回，未测不能放行。
6. **底部调试闭环**：区分发现、选路、读取、工具连接和执行失败，补齐或修正后重放原请求，保留证据。

图幅为 4040 × 3560，使用已确认的 Diagram Design 默认配色。为了在一张图里保留全部触发条件，采用大幅横向布局；GitHub 缩略图可点击放大。HTML 和 SVG 是同一张图的源文件与导出件，不是两套流程。

## 规则在哪里

原技能触发、主动检查、传递依赖与插件机制见[上游核对记录](upstream-trigger-audit.md)；阶段例句不代替原规则。

- [意图路由、MCP 条件和触发调试](../skills/product-delivery/references/usage-modes.md#按意图选择入口和依赖)：总入口和独立阶段都读取。
- [共同规则](../skills/product-delivery/references/common.md)：范围、授权、文档与编码约束。
- [AOCI 流程](../skills/product-delivery/references/aoci.md)：按实际 MCP schema 读取上下文、维护和验证索引。
- [固定依赖清单](../skills/product-delivery/registry.lock.json)：来源与安装选择；安装某阶段依赖不代表执行该阶段。
- [验证记录](architecture-validation.md)：图稿校验、路由测试、实际加载尝试与未测项。

这是一套 Agent 应遵守的规则，不是后台关键词监听器，也不是可直接执行的工作流引擎。图中可选 MCP 需要实际连接和权限；“选中入口”“读过 Skill”“调用过 MCP”“任务验收通过”分别取证。

## 维护这张图

只修改 `assets/product-delivery-architecture.html`，再从实际安装的 diagram-design 目录执行：

```sh
python scripts/self_check.py <图源.html>
python scripts/verify_geometry.py <图源.html>
python scripts/export_png.py <图源.html> <临时预览.png> 1
python scripts/export_svg.py <图源.html> <交付.svg>
```

打开预览，检查文字、连线、通过与失败方向。SVG 由图源导出，不手工修改。旧 Mermaid 图、入口长卡片、两张分拆图及旧生成器已移除；历史验证记录仍保留当时路径和结果，不作为当前维护命令。
