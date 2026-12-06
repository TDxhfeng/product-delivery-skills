# 架构、调用与失败去向

总入口管理工作上下文和决策，八个入口聚焦当前任务；专业 Skills 提供方法，工具执行动作，MCP 提供工具连接，其中 AOCI 是编码前置，其他连接按需选择。图中的箭头是 Agent 应遵循的路由规则，不是已经实现的自动调度 API。

[查看可缩放全图](assets/architecture.svg) · [Mermaid 源文件](assets/architecture.mmd) · [完整流程](process.md)

## 总图

![Product Delivery 完整工作架构与失败路由](assets/architecture.svg)

SVG 可放大查看。每张入口卡都包含工作、Skills、工具/MCP、交付以及通过/退回路径；编号用于追踪流程，不是新增命令。

## 逐条连线版本

<details>
<summary>展开 Mermaid 连线图（包含直接入口与返回箭头）</summary>


图内实线表示正常推进或退回，虚线表示直接路由或共用规则。每个节点只选择当前需要的能力，列出多个名称不等于全部安装或调用。AOCI CLI/MCP 与有效索引是代码写入的前置，其他 MCP 可选；确实依赖外部环境的操作不能用本地材料冒充完成。

```mermaid
flowchart TB
  U["用户目标 / 继续项目 / 指定入口"] --> R["Product Delivery 总入口<br/>读取项目规则、进度、版本和授权<br/>单步 / 组合 / 指定检查：只处理所选范围<br/>确定当前意图、本期形态与风险"]
  R --> I{"输入够用？"}
  I -- "缺关键资料" --> Q["一次列出当前缺项<br/>保留已知结论，继续不受阻工作"]
  Q -- "补齐后" --> I
  I -- "够用" --> E["环境与能力发现<br/>Skills / 本地工具 / 可选 MCP 分开检查"]
  E --> D{"所需能力可用？<br/>编码必须就绪 AOCI CLI / MCP / 索引"}
  D -- "缺 Skill" --> DS["查固定注册表、版本与许可<br/>预览 → 按已有授权安装缺项<br/>已有同名保留，冲突不覆盖"]
  DS -- "核验文件后" --> E
  D -- "缺工具或连接" --> DT["检查官方 SDK / 宿主插件 / 最小权限<br/>可用本地或 CLI 替代则继续<br/>不可替代：只阻塞相关步骤"]
  DT -- "用户授权或环境补齐" --> E
  D -- "可用" --> ROUTE{"按意图路由<br/>可直接进入当前阶段"}

  subgraph FLOW["产品生命周期：评审不通过回到对应工作"]
    N["需求 requirements<br/>发现 → 验证 → 定位 → 范围 → PRD<br/>product-discovery / product-manager-toolkit / product-strategist<br/>专项：experiment-designer / marketing-strategy-pmm / pricing-strategy<br/>工具：资料、表格；MCP 可选：GitHub / 项目连接"]
    G1{"G1 需求评审"}
    P["产品设计 design<br/>共同业务设计 → 本期各形态体验 → 原型验证<br/>ux-researcher-designer / product-manager-toolkit<br/>Web：frontend-design；Apple：apple-hig-expert<br/>工具：原型、设备；MCP 可选：Figma"]
    G2{"G2 设计评审"}
    A["架构 architecture<br/>语言与框架 → 契约 / 数据 → 风险 PoC → ADR<br/>senior-architect / senior-security / senior-devops<br/>适用：senior-backend / senior-frontend；专项：observability-designer<br/>工具：官方资料、编译 / 基准；MCP 可选：GitHub / 只读云连接"]
    G3{"G3 架构评审"}
    C["开发 develop<br/>AOCI 上下文 → 任务 / 环境 / CI → TDD → 实现 → 联调<br/>结束维护受影响索引并核验<br/>writing-plans / test-driven-development / systematic-debugging<br/>按技术：senior-backend / senior-frontend / vercel-react-native-skills<br/>专项：senior-pm；工具：Git、SDK；MCP 可选：GitHub / Figma / Flutter"]
    G4{"G4 代码评审"}
    T["测试 test<br/>单元 / 契约 / 集成 / 系统 / 风险测试 → 业务验收<br/>webapp-testing / 适用 senior-qa / senior-security<br/>systematic-debugging / verification-before-completion<br/>工具：测试框架、设备；MCP 可选：Playwright / Sentry"]
    G5{"G5 测试与验收"}
    L["发布准备 release<br/>制品 → 预生产 → 迁移 / 恢复演练 → 运行交接计划<br/>senior-devops / 适用 mobile-release / senior-security<br/>verification-before-completion<br/>工具：CI/CD、签名、分发；MCP 可选：GitHub / 云连接"]
    G6{"G6 发布就绪<br/>且已获发布授权？"}
    DEP["发布与交接<br/>按批交付 → 业务与技术验证 → 移交责任"]
    O["运营 operate → iterate<br/>数据质量 → 使用 / 留存 / 支持 → 实验与行动<br/>product-analytics / product-strategist / product-manager-toolkit<br/>专项：experiment-designer / marketing-strategy-pmm / pricing-strategy<br/>customer-success-manager / support-ops<br/>工具：BI、脱敏工单；MCP 可选：已有分析 / CRM 连接"]
    OPS["运维 ops → release<br/>监控 / 告警 → 只读诊断 → 授权处置 → 恢复验证<br/>senior-devops / systematic-debugging / senior-security<br/>专项：observability-designer / incident-commander<br/>工具：日志、监控、备份；MCP 可选：Sentry / 云连接"]
    G7{"G7 运行与效果复盘"}
    NEXT{"下一步"}
    ITER["迭代 iterate<br/>统一优先级，分析变更影响<br/>只重开受影响的需求 / 设计 / 架构及后续验证"]
    EXIT["迁移 / 下线<br/>迭代入口规划，发布与运维入口实施<br/>通知、迁移、数据、撤权、停费均按授权<br/>保留验证与回退窗口"]
    N --> G1
    G1 -- "通过" --> P
    G1 -- "不通过：补证据 / 范围 / 规则" --> N
    P --> G2
    G2 -- "通过" --> A
    G2 -- "体验问题" --> P
    G2 -- "需求变化" --> N
    A --> G3
    G3 -- "通过" --> C
    G3 -- "方案或 PoC 不足" --> A
    G3 -- "约束不成立" --> N
    G3 -- "交互方案需调整" --> P
    C --> G4
    G4 -- "通过" --> T
    G4 -- "实现问题：列返工项" --> C
    G4 -- "架构变更" --> A
    T --> G5
    G5 -- "通过" --> L
    G5 -- "证据 / 环境缺失" --> T
    G5 -- "功能缺陷：返工待授权" --> C
    G5 -- "验收条件含糊" --> N
    L --> G6
    G6 -- "准备或授权不足" --> L
    G6 -- "测试证据不足" --> T
    G6 -- "功能或安全阻塞：返工待授权" --> C
    G6 -- "通过并授权" --> DEP
    DEP -- "达到观察条件" --> O
    DEP -- "运行责任移交" --> OPS
    DEP -- "失败：按预案止损 / 恢复" --> OPS
    O --> G7
    OPS --> G7
    G7 -- "数据不足" --> O
    G7 -- "运行风险未清" --> OPS
    G7 -- "证据充分" --> NEXT
    NEXT -- "持续运营" --> O
    NEXT -- "维护运行" --> OPS
    NEXT -- "改变产品" --> ITER
    ITER -- "需求变化" --> N
    ITER -- "只影响体验" --> P
    ITER -- "技术方案变化" --> A
    ITER -- "范围内缺陷" --> C
    ITER -- "仅补验证" --> T
    ITER -- "只改运营" --> O
    ITER -- "只改运行" --> OPS
    NEXT -- "停止 / 替换" --> EXIT
  end

  ROUTE --> N
  ROUTE -. "已有有效依据时直达" .-> P
  ROUTE -.-> A
  ROUTE -.-> C
  ROUTE -.-> T
  ROUTE -.-> L
  ROUTE -. "已有依据的迭代" .-> ITER
  ROUTE -. "运营模式" .-> O
  ROUTE -. "运维模式" .-> OPS
  ROUTE -. "评审入口" .-> REVIEW
  REVIEW["review：按对象选择评审<br/>需求：产品技能；设计：UX；架构：架构 / 安全<br/>代码：requesting-code-review + receiving-code-review<br/>测试：QA；发布：DevOps / mobile-release<br/>固定基线 → 证据与分级 → 列返工与复核点<br/>修复须有授权且 AOCI 就绪<br/>MCP 可选：GitHub PR；自审不得标独立审查"]
  REVIEW -. "贯穿，不是开发后才开始" .-> G1
  REVIEW -.-> G2
  REVIEW -.-> G3
  REVIEW -.-> G4
  REVIEW -.-> G5
  REVIEW -.-> G6
  REVIEW -.-> G7

  RULE["所有节点共用交付规则<br/>每个编码增量：AOCI 上下文 → 实现 → 索引维护与核验<br/>AOCI 未就绪停止代码写入；纯读检查可单独执行<br/>检查发现问题只列返工，修复另需授权<br/>专业内容 → humanizer-zh → 事实 / 状态核对 → 文档交付<br/>原始日志、代码、配置和数据不润色<br/>记录版本、证据、责任与下一步；变更只重开受影响项"]
  R -. "全程适用" .-> RULE
  RULE -. "保存进度供继续入口读取" .-> R
  classDef stage fill:#e8f0ff,stroke:#476bba,color:#142542
  classDef gate fill:#fff3d6,stroke:#a97513,color:#41300e
  classDef shared fill:#e4f5ee,stroke:#358468,color:#123b2d
  class N,P,A,C,T,L,O,OPS,ITER,EXIT stage
  class I,D,ROUTE,G1,G2,G3,G4,G5,G6,G7,NEXT gate
  class R,E,REVIEW,RULE,DEP shared
```

</details>

## 三种工作模式

单步只处理一个选定对象；组合按输入依赖执行用户选择的节点，到停止点即停；指定检查直接使用给定对象、用例或预期，不重跑产品规划。组合前置不通过只阻塞受影响的下游，检查不默认修复。

任何入口开始代码写入前都经过 AOCI 就绪检查，结束时维护和核验索引；它不是图中只有“开发”节点才调用的装饰步骤。[模式规则](../skills/product-delivery/references/usage-modes.md) · [AOCI 接入](../skills/product-delivery/references/aoci.md)

## 入口与参数

对话入口如 `$product-delivery 架构：……` 由宿主 Agent 理解；终端脚本的 `--stage` 只筛选安装依赖，不执行该阶段。不能把两者混为一个“自动开发命令”。

| 对话入口 | 依赖选择参数 | 工作规则与预期交付 |
|---|---|---|
| 总入口：描述目标 | 根据当前任务确定 | 识别阶段、读依据、确认范围、继续最小可执行工作 |
| 需求 | requirements | 研究/规划/PRD，完成 G1 |
| 产品设计 / 设计 | design | 共同业务设计 + 本期分形态体验，完成 G2 |
| 架构 | architecture | 选型、ADR、契约、数据、风险与 PoC，完成 G3 |
| 开发 | develop | 计划、环境、纵向增量和测试，逐增量 G4 |
| 评审 | review | 按对象选专业能力，输出带基线的 G1–G7 结论 |
| 测试 | test | 真实测试、缺陷、业务验收，完成 G5 |
| 发布 / 发布与运维 | release | 发布准备 G6、授权执行、验证和交接 |
| 运维 | ops（release 别名） | 运行维护或事故处理；不默认部署 |
| 运营 / 运营与迭代 | operate（iterate 别名） | 数据、使用效果、支持与实验；不默认开发下一版 |
| 迭代 | iterate | G7 后排下一版，分析受影响范围 |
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

可缩放 SVG 的排版源在 `scripts/render_architecture.py`，逐条连线源在 `assets/architecture.mmd`。修改入口或规则时同步阶段指南、两份图源和嵌入的 Mermaid。SVG 使用标准 SVG 文本，不含脚本、外部资源或 HTML 标签。

生成首页展示的完整架构图：

```sh
python docs/scripts/render_architecture.py
```

脚本只用 Python 标准库，写入本仓库 `docs/assets/architecture.svg`。连线图由 GitHub 在 Markdown 中渲染；维护者也可用 Mermaid CLI 12.2.0 单独核验，不覆盖排版图：

```sh
npx --yes --package @mermaid-js/mermaid-cli@12.2.0 mmdc -i docs/assets/architecture.mmd -o architecture-flow.svg -b white -c docs/assets/mermaid-config.json
```

Mermaid 命令需要 Node/npm 与渲染器浏览器环境，仅用于文档构建。普通用户安装 Skill 不需要运行这些命令。图表不证明模型行为或实际平台测试通过。
