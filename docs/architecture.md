# 架构、调用与失败去向

总入口管理工作上下文和决策，八个独立阶段 Skill 聚焦当前任务；专业 Skills 提供方法，工具执行动作，MCP 提供工具连接，其中 AOCI 是编码前置，其他连接按需选择。图中的箭头是 Agent 应遵循的路由规则，不是已经实现的自动调度 API。

[横向流程图](assets/architecture-horizontal.svg) · [Mermaid 源文件](assets/architecture.mmd) · [详细入口卡片](assets/architecture.svg) · [完整流程](process.md)

## 横向流程图

![Product Delivery 横向流程、评审与 AOCI 编码规则](assets/architecture-horizontal.svg)

每条流程从左向右读：A 规划与设计 → B 实现与交付 → C 上线后。D 是所有阶段写代码时都必须经过的 AOCI 路径，不是只有开发入口才使用的工具。各行通过“接 B / 接 C”续接，避免跨图长线遮住内容。

实线表示推进，虚线表示阻塞或返工。图内列出独立入口名、动作与判断，专业依赖和工具名称放在下表，跨阶段返工见“评审失败回哪里”。单步或组合可以从已有依据支持的节点开始；图上的顺序不要求每次完整执行。

GitHub 内嵌图会按页面宽度缩放；查看细节可打开上方横向 SVG 链接，再放大。原来的竖版入口卡片保留作详细查阅，不再作为默认流程图。

<details>
<summary>展开横向 Mermaid 图源预览</summary>

```mermaid
---
config:
  theme: base
  flowchart:
    htmlLabels: false
    nodeSpacing: 24
    rankSpacing: 32
    padding: 16
    wrappingWidth: 300
  themeVariables:
    fontFamily: 'Microsoft YaHei, Arial, sans-serif'
    fontSize: 18px
---
flowchart LR
  subgraph CODE["D · 跨阶段编码必经路径｜PoC、开发、测试代码、修复、迁移、CI 与运维脚本均适用"]
    direction LR
    AC["AOCI MCP 必需<br/>连接与索引就绪<br/>具备操作授权"] --> CTX["读取实时规则<br/>完整索引上下文<br/>核对实际源码"]
    CTX --> IMPL["本次增量<br/>实现与测试<br/>代码评审"]
    IMPL --> MAINT["文件稳定后<br/>维护受影响索引"]
    MAINT --> VERIFY["分别验证<br/>代码测试<br/>索引终态"]
    VERIFY --> DONE["交付增量与证据<br/>未对齐不算完成"]
    AC -. "未就绪" .-> STOP["停止代码写入<br/>可继续只读分析<br/>或运行已有测试"]
  end

  subgraph RUN["C · 上线后｜承接 B；运营与运维并行，不等于自动启动子 Agent"]
    direction LR
    DEP["发布与交接<br/>按批准预案执行"] --> O["运营<br/>product-operations<br/>数据与使用效果<br/>支持与行动"]
    DEP --> OPS["运维<br/>product-release<br/>监控、诊断、恢复"]
    DEP -. "发布失败：按预案止损" .-> OPS
    O --> G7{"G7<br/>运行与效果"}
    OPS --> G7
    G7 -- "证据充分" --> NEXT{"下一步"}
    NEXT --> KEEP["持续运营 / 运维<br/>补数据、消除风险"]
    NEXT --> ITER["迭代<br/>product-operations<br/>只重开受影响项<br/>返回 A / B / C"]
    NEXT --> EXIT["迁移 / 下线<br/>计划与授权<br/>验证与回退窗口"]
    G7 -. "证据或风险未清" .-> KEEP
  end

  subgraph BUILD["B · 实现与交付｜承接 A；每个编码增量都执行下方 D"]
    direction LR
    C["开发<br/>product-development<br/>计划与 TDD<br/>实现与联调"] --> G4{"G4<br/>代码评审"}
    G4 -- "通过" --> T["测试<br/>product-testing<br/>功能 / 原型路径<br/>实际验证证据"]
    T --> G5{"G5<br/>测试验收"}
    G5 -- "通过" --> L["发布准备<br/>product-release<br/>制品 / 部署拓扑<br/>恢复演练"]
    L --> G6{"G6<br/>就绪并获授权？"}
    G6 -- "是" --> TOC["接 C · 发布与交接"]
    G4 -. "列返工项" .-> C
    G5 -. "补证据" .-> T
    G6 -. "否，不发布" .-> L
  end

  subgraph PLAN["A · 规划与设计｜从左向右；评审通过才进入下一项"]
    direction LR
    N["需求<br/>product-requirements<br/>PRD 与范围<br/>流程 / 状态图"] --> G1{"G1<br/>需求评审"}
    G1 -- "通过" --> P["产品设计<br/>product-design<br/>业务与分端体验<br/>线框 / 原型"]
    P --> G2{"G2<br/>设计评审"}
    G2 -- "通过" --> A["架构<br/>product-architecture<br/>选型与契约<br/>架构 / 时序图"]
    A --> G3{"G3<br/>架构评审"}
    G3 -- "通过" --> TOB["接 B · 开发"]
    G1 -. "未通过" .-> N
    G2 -. "体验问题" .-> P
    G3 -. "方案不足" .-> A
  end

  subgraph ENTRY["入口｜1 个总入口 + 8 个独立阶段 Skill；按任务选择，不必从需求重新开始"]
    direction LR
    U["用户目标<br/>或已有材料"] --> R["总入口<br/>product-delivery<br/>范围、版本与授权"]
    R --> E["检查资料与能力<br/>技能、工具和连接"]
    E --> D{"是否就绪？"}
    D -- "是" --> ROUTE["读取独立 Skill<br/>可直达任一阶段"]
    ROUTE -. "只评审" .-> RV["分阶段评审<br/>product-review<br/>图稿 / 对象基线<br/>按对象选择 G1–G7"]
    D -- "否" --> WAIT["列缺项，保留结果<br/>补齐后重新检查"]
  end

  classDef stage fill:#eaf1ff,stroke:#5573b8,color:#152642,stroke-width:1.5px
  classDef gate fill:#fff3d6,stroke:#a97513,color:#41300e,stroke-width:1.5px
  classDef shared fill:#e4f5ee,stroke:#358468,color:#123b2d,stroke-width:1.5px
  classDef hold fill:#fff0ed,stroke:#ba6c59,color:#602b21
  class N,P,A,C,T,L,O,OPS,ITER,EXIT stage
  class D,G1,G2,G3,G4,G5,G6,G7,NEXT gate
  class U,R,E,ROUTE,RV,TOB,TOC,DEP,KEEP,AC,CTX,IMPL,MAINT,VERIFY,DONE shared
  class WAIT,STOP hold
  style ENTRY fill:#f7f9fc,stroke:#c8d2df
  style PLAN fill:#f7f9fc,stroke:#c8d2df
  style BUILD fill:#f7f9fc,stroke:#c8d2df
  style RUN fill:#f7f9fc,stroke:#c8d2df
  style CODE fill:#f0f8f4,stroke:#9bc4ad
```

</details>

## 每个入口调用什么

所有文档性输出都经过 humanizer-zh，代码、配置、数据和原始日志不润色。下表是能力映射，不是要求每次调用全部 Skills；按任务和技术适用范围选择。专业技能的来源与安装条件见 [完整清单](skills-catalog.md)。

| 入口 | 主要 Skills | 专项 / 按需 | 工具与 MCP |
|---|---|---|---|
| 总入口 | product-delivery、humanizer-zh | 按当前对象选择专业技能 | 文件、Git、依赖检查；先核对当前宿主实际能力 |
| 需求 requirements | product-discovery、product-manager-toolkit、product-strategist | experiment-designer、marketing-strategy-pmm、pricing-strategy | 资料、表格；可选 GitHub / 项目连接 |
| 产品设计 design | ux-researcher-designer、product-manager-toolkit | Web：frontend-design；Apple：apple-hig-expert | 原型、设备；可选 Figma |
| 架构 architecture | senior-architect、senior-security、senior-devops | 适用 senior-backend / senior-frontend；observability-designer | 官方资料、编译与基准；可选 GitHub / 只读云连接；写 PoC 必须 AOCI MCP |
| 开发 develop | writing-plans、test-driven-development、systematic-debugging | 按技术选 senior-backend / senior-frontend / vercel-react-native-skills；专项 senior-pm | Git、SDK、运行时；AOCI MCP 必需；可选 GitHub / Figma / Flutter |
| 评审 review | 按对象选产品、UX、架构、安全、QA 或 DevOps 技能 | 代码：requesting-code-review、receiving-code-review；适用 mobile-release | 文档版本、diff、证据；可选 GitHub PR；获准写修复代码时必须 AOCI MCP |
| 测试 test | webapp-testing、适用 senior-qa、senior-security、verification-before-completion | systematic-debugging | 测试框架、设备；可选 Playwright / Sentry；新增或修改测试代码必须 AOCI MCP |
| 发布 / 运维 release / ops | senior-devops、senior-security、verification-before-completion | mobile-release、systematic-debugging、observability-designer、incident-commander | CI/CD、签名、分发、日志、备份；可选 GitHub / Sentry / 云连接；写脚本必须 AOCI MCP |
| 运营 / 迭代 operate / iterate | product-analytics、product-strategist、product-manager-toolkit | experiment-designer、marketing-strategy-pmm、pricing-strategy、customer-success-manager、support-ops | BI、脱敏工单；可选已有分析 / CRM 连接；迭代按影响回到对应节点 |

AOCI CLI 用于安装、初始化与校验，不能替代宿主通过 MCP 读取上下文和维护索引。AOCI 未就绪就停止代码写入；纯需求、设计文档、只读评审和运行已有测试不用为此初始化 AOCI。其他 MCP 按需使用，但依赖真实设备或环境的结果不能拿本地材料冒充。

## 评审失败回哪里

评审入口贯穿 G1–G7，不是开发后的单独一道工序。先固定对象和版本，再给证据、严重度、结论及复核点；没有独立审查者就标自审。下表的“回到”只表示返工方向，不自动授权修改、合并或发布；代码修复仍需授权和就绪的 AOCI。

| 检查点 | 不符合的情况 | 回到哪里 |
|---|---|---|
| G1 需求 | 问题依据、范围、规则或验收条件不足 | A · 需求，补齐后重审 G1 |
| G2 设计 | 体验问题 / 需求变化 | 分别回 A · 产品设计 / 需求，重审受影响项 |
| G3 架构 | 方案或 PoC 不足 / 约束不成立 / 交互需调整 | 分别回 A · 架构 / 需求 / 产品设计 |
| G4 代码 | 实现或测试问题 / 架构变更 | 列 B · 开发返工项；方案变化先回 A · 架构并重开 G3 |
| G5 测试验收 | 证据或环境缺失 / 功能缺陷 / 验收含糊 | 分别回 B · 测试 / 开发 / A · 需求 |
| G6 发布 | 准备或授权不足 / 测试不足 / 功能或安全阻塞 | 分别留在 B · 发布准备 / 回测试 / 列开发返工；均不发布 |
| 发布与交接 | 发布失败 | C · 运维，按批准预案止损、恢复并验证业务 |
| G7 复盘 | 数据不足 / 运行风险未清 | 分别回 C · 运营 / 运维，补证据后复盘 |
| 迭代决策 | 需求、体验、架构、实现、验证、运营或运行发生变化 | 只回到对应节点，重开受影响的评审和验证，不重跑无关工作 |
| 迁移 / 下线 | 停止或替换产品 | 迭代入口规划，发布与运维入口实施；通知、迁移、数据处理、撤权与停费按授权执行，保留验证与回退窗口 |

## 三种工作模式

单步只处理一个选定对象；组合按输入依赖执行用户选择的节点，到停止点即停；指定检查直接使用给定对象、用例或预期，不重跑产品规划。组合前置不通过只阻塞受影响的下游，检查不默认修复。

任何入口开始代码写入前都经过 AOCI 就绪检查，结束时维护和核验索引；它不是图中只有“开发”节点才调用的装饰步骤。[模式规则](../skills/product-delivery/references/usage-modes.md) · [AOCI 接入](../skills/product-delivery/references/aoci.md)

## 独立入口与依赖参数

九个入口分别由宿主发现，例如 `$product-architecture`；阶段入口直接读取共同规则，不递归调用总入口。终端脚本的 `--stage` 只筛选安装依赖，不执行该阶段。不能把两者混为一个“自动开发命令”。

| 独立 Skill / 辅助操作 | 依赖选择参数 | 工作规则与预期交付 |
|---|---|---|
| `$product-delivery`：描述目标 | 根据当前任务确定 | 识别阶段、读依据、确认范围、继续最小可执行工作 |
| `$product-requirements`（需求） | requirements | 研究/规划/PRD，完成 G1 |
| `$product-design`（产品设计 / 设计） | design | 共同业务设计 + 本期分形态体验，完成 G2 |
| `$product-architecture`（架构） | architecture | 选型、ADR、契约、数据、风险与 PoC，完成 G3 |
| `$product-development`（开发） | develop | 计划、环境、纵向增量和测试，逐增量 G4 |
| `$product-review`（评审） | review | 按对象选专业能力，输出带基线的 G1–G7 结论 |
| `$product-testing`（测试） | test | 真实测试、缺陷、业务验收，完成 G5 |
| `$product-release`（发布 / 发布与运维） | release | 发布准备 G6、授权执行、验证和交接 |
| `$product-release`（运维） | ops（release 别名） | 运行维护或事故处理；不默认部署 |
| `$product-operations`（运营 / 运营与迭代） | operate（iterate 别名） | 数据、使用效果、支持与实验；不默认开发下一版 |
| `$product-operations`（迭代） | iterate | G7 后排下一版，分析受影响范围 |
| 检查环境 | check + 当前 stage | 只读检查技能、工具与连接，不自动安装 |
| 继续 | 读取已保存状态后选 stage | 核对文件/版本/证据，不盲信旧总结 |
| 导出文档 | 不新增 stage | 已确认内容 → humanizer-zh → 可用导出工具 → 打开检查 |

完整 Skills 列表、适用条件和工具见 [逐阶段指南](../skills/product-delivery/references/stages.md)。图为便于阅读列关键组合；默认安装候选与专项选择以 [注册表](../skills/product-delivery/registry.lock.json) 为准，Agent 仍应按实际任务减少调用。

## 不符合条件时怎么办

| 情况 | 下一步 | 禁止的替代做法 |
|---|---|---|
| 资料不足 | 一次说明当前关键缺项，继续不依赖缺项的工作 | 编需求、研究数据或授权 |
| humanizer-zh 缺失 | 按授权补装或请用户提供规则；阻塞提示可直接报告 | 静默换其他文风技能，声称已处理 |
| AOCI 运行时/MCP/有效索引缺失 | 停止代码写入，按明确项目和授权补接入；可继续纯读分析或已有测试执行 | 把 CLI 自检当宿主已读取，或只装 Skill 就声称编码环境就绪 |
| 普通 Skill 缺失 | 先找现有兼容能力，再预览固定来源，按授权安装 | 因高星直接执行任意上游脚本 |
| 同名/版本冲突 | 保留现有内容，报告来源和差异 | 自动删除、覆盖或伪造收据 |
| MCP 缺失/未登录 | 用已有 CLI 或脱敏材料；无法替代的操作等待授权 | 搜索凭证、假称已连接 |
| SDK/设备不足 | 继续可完成的设计/代码检查，设备相关结果标未测 | 用 Android 结果证明 HarmonyOS 或用模拟器证明真机 |
| G1/G2/G3 不通过 | 按问题回需求/设计/架构，变更后复核 | 先开发再说，或把用户确认当评审 |
| G4 不通过 | 列实现/测试返工项；已授权且 AOCI 就绪才修复，方案变化重开 G3 | 只改评审文字、直接合并 |
| G5 不通过 | 报告环境/证据缺口和缺陷；获准后补证据或按 AOCI 流程修复，必要时澄清验收条件 | 用旧版本报告给新版本放行 |
| G6 不通过/无授权 | 留在发布准备，不执行生产动作 | 自动部署或商店提交 |
| 发布失败/运行事故 | 按已批准预案止损，验证恢复；必要时请求决策 | 无限制重试、未经授权改数据 |
| 业务结果不理想 | 查数据质量和原因，研究/实验后决定迭代或停止 | 编指标或直接加功能 |
| 不适用的环节 | 记录理由并裁剪；保留相关核心验收和风险检查 | 全部项目强套重流程 |

“有条件通过”只适用于已接受的非阻塞遗留，不能绕过关键验收、安全或不可恢复发布风险。详细约束见 [评审规则](../skills/product-delivery/references/reviews.md)。

## 图如何维护

横向图源为 `assets/architecture.mmd`，本页嵌入的 Mermaid 与它保持一致。预渲染结果为 `assets/architecture-horizontal.svg`，节点保留独立入口名、短标题与动作，专业技能和跨阶段失败条件写在表格中。不要把长英文技能名重新塞进节点。

用 Mermaid CLI 12.2.0 生成横向图：

```sh
npx --yes --package @mermaid-js/mermaid-cli@12.2.0 mmdc -i docs/assets/architecture.mmd -o docs/assets/architecture-horizontal.svg -b white -c docs/assets/mermaid-config.json
```

命令需要 Node/npm 与渲染器浏览器环境，仅用于文档构建。生成后检查主流程从左向右、文字不裁切、箭头与标签不重叠，并核对本页嵌入图源。

原有详细入口卡片 `assets/architecture.svg` 仍由 `scripts/render_architecture.py` 生成，作为补充资料保留；卡片中的入口名随九入口版本同步，生成逻辑不变。普通用户安装 Skill 不需要运行图表构建命令。图表不证明模型行为或实际平台测试通过。

## 图表与原型能力

图稿能力：需求 → 流程/状态图；设计 → 线框/原型；架构 → C4/ER/时序图；评审 → 图文与基线一致性；测试 → 实走原型；发布 → 拓扑/恢复图。Mermaid Diagrams、drawio、UI/UX Pro Max 和 Visual Explainer 按任务选择，不串行全调。Figma/draw.io MCP 需实际接通；缺权限改用本地材料，未渲染/未验证分别标注。详情见 [图表与原型](../skills/product-delivery/references/dependencies.md#图表与原型)。
