"""用标准库生成可缩放的产品工作架构图，不依赖浏览器或网络。"""

from html import escape
from pathlib import Path
import re
import unicodedata


CARDS = [
    ('01', '需求 · $product-requirements', [
        ('工作', '机会 → 验证 → 定位 → 范围与形态路线图 → PRD'),
        ('Skills', 'product-discovery · product-manager-toolkit · product-strategist'),
        ('专项', 'experiment-designer · marketing-strategy-pmm · pricing-strategy · senior-pm'),
        ('工具 / MCP', '资料与表格；Mermaid / drawio 流程图；可选 GitHub / draw.io MCP'),
        ('交付', '简报、证据、范围、需求与验收条件'),
        ('通过', 'G1 需求评审通过 → 02 产品设计'),
        ('未通过', '证据不足回研究；范围或规则不清回需求；可停止立项')]),
    ('02', '产品设计 · $product-design', [
        ('工作', '共同业务设计 → 本期各形态体验 → 原型与可用性验证'),
        ('Skills', 'ux-researcher-designer · product-manager-toolkit；按需 ui-ux-pro-max'),
        ('按形态', 'Web: frontend-design；Apple: apple-hig-expert；其他查对应规范'),
        ('工具 / MCP', '图源渲染 / draw.io 编辑器；可选 Figma MCP；浏览器 / 设备验证'),
        ('交付', '产品逻辑、分形态交互、异常状态、设计规范与验证'),
        ('通过', 'G2 产品设计评审通过 → 03 架构'),
        ('未通过', '体验问题回设计；业务或需求变化 → 01，重开 G1')]),
    ('03', '架构 · $product-architecture', [
        ('工作', '语言 / 框架 → 边界 / 契约 / 数据 → 风险 PoC → ADR'),
        ('Skills', 'senior-architect · senior-security · senior-devops'),
        ('按需', 'senior-backend / senior-frontend；专项 observability-designer'),
        ('工具 / MCP', 'Mermaid / drawio 架构图；按需 Visual Explainer；可选 draw.io MCP'),
        ('交付', '选型、契约、数据、安全、成本、部署和恢复设计'),
        ('通过', 'G3 架构评审通过 → 04 开发准备与实现'),
        ('未通过', '方案或证据不足回 PoC；交互变化 → 02；约束变化 → 01')]),
    ('04', '开发 · $product-development', [
        ('工作', 'AOCI 上下文 → 任务 / 环境 / CI → TDD → 实现 → 联调 → G4'),
        ('Skills', 'writing-plans · test-driven-development · systematic-debugging'),
        ('按需', 'senior-backend / senior-frontend / vercel-react-native-skills；专项 senior-pm'),
        ('工具 / MCP', 'Git、SDK、运行时、测试框架；可选 GitHub / Figma / Flutter'),
        ('交付', '可运行增量、测试、迁移与索引维护；verification-before-completion 核验'),
        ('通过', 'G4 代码评审通过 → 06 系统测试；逐增量评审'),
        ('未通过', '修代码并回归；技术方案改变 → 03，重开 G3')]),
    ('05', '评审 · $product-review', [
        ('工作', '固定基线 → 检查证据 → 问题分级 → 列返工与复核点'),
        ('按对象', '需求: 产品技能；设计: UX；架构: senior-architect / senior-security'),
        ('代码', 'requesting-code-review · receiving-code-review + 适用工程技能'),
        ('测试 / 发布', '适用 senior-qa；senior-devops / mobile-release'),
        ('工具 / MCP', '图源、原型、版本、diff 与证据；按需 Visual Explainer / Figma'),
        ('通过', 'G1–G7 各有依据；按对象用 --skill 选专家，不仅装 review 基础集合'),
        ('未通过', '默认只报告；获修复授权且 AOCI 就绪才写代码。关键阻塞不放行，自审不标独立审查')]),
    ('06', '测试 · $product-testing', [
        ('工作', '单元 / 契约 / 集成 / 系统 / 风险测试 → 业务验收'),
        ('Skills', 'webapp-testing · 适用 senior-qa · senior-security'),
        ('核验', 'systematic-debugging · verification-before-completion'),
        ('工具 / MCP', '对应端测试框架、模拟器 / 真机；可选 Playwright / Sentry'),
        ('交付', '用例、缺陷、版本 / 环境 / 命令 / 输出、未测项与实际验收'),
        ('通过', 'G5 测试与业务验收通过 → 07 发布准备'),
        ('未通过', '缺环境补环境；功能问题 → 04；验收含糊 → 01')]),
    ('07', '发布运维 · $product-release', [
        ('发布', '制品 / 迁移 / 恢复演练 → G6 + 授权 → 分批交付 → 验证交接'),
        ('运维', '监控 / 告警 → 只读诊断 → 授权处置 → 业务恢复验证'),
        ('Skills', 'senior-devops · systematic-debugging · senior-security · verification-before-completion'),
        ('按需', 'mobile-release；专项 observability-designer / incident-commander'),
        ('工具 / MCP', 'Mermaid / drawio 拓扑与恢复图；CI/CD、监控；可选 GitHub / Sentry'),
        ('通过', '发布达观察条件 → 08；运维持续运行，G7 复盘'),
        ('未通过', '准备/授权不足停在发布准备；证据不足 → 06；功能/安全问题 → 04；事故按预案止损')]),
    ('08', '运营迭代 · $product-operations', [
        ('工作', '数据质量 → 用户使用 / 支持 → 实验 → G7 → 路线图'),
        ('Skills', 'product-analytics · product-strategist · product-manager-toolkit'),
        ('专项', 'experiment-designer · marketing-strategy-pmm · pricing-strategy · customer-success-manager · support-ops'),
        ('工具 / MCP', '脱敏数据、只读 BI / 工单；可选已有分析 / CRM 连接'),
        ('交付', '真实效果、支持/实验记录、负责人、下一版或退出计划'),
        ('继续', '运营和运维并行；迭代按影响去 01 / 02 / 03 / 04 / 06 / 07 / 08'),
        ('未通过 / 退出', '数据不足先采集/研究；停止时由本入口规划，07 按授权迁移/下线')]),
]


def wrap(text, width=78):
    """按中英文显示宽度断行，避免长技能名遮挡。"""
    lines, line, size = [], '', 0
    for token in re.findall(r'[A-Za-z0-9_./-]+|.', text):
        weight = sum(2 if unicodedata.east_asian_width(char) in ('W', 'F') else 1 for char in token)
        if line and size + weight > width:
            lines.append(line.rstrip())
            line, size = '', 0
            token = token.lstrip()
            weight = sum(2 if unicodedata.east_asian_width(char) in ('W', 'F') else 1 for char in token)
        line += token
        size += weight
    return lines + ([line.rstrip()] if line else [])


def render():
    """生成分层架构 SVG，并把每个入口的通过与退回路径放在同卡内。"""
    parts = []
    def rect(x, y, width, height, fill, stroke='#ccd5e3'):
        """绘制带边框的圆角面板。"""
        parts.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="16" fill="{fill}" stroke="{stroke}"/>')
    def text(x, y, value, size=24, color='#25334a', weight='400'):
        """输出转义后的文字，不嵌入 HTML 或外部资源。"""
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(value)}</text>')
    text(60, 82, 'Product Delivery', 48, '#172d53', '700')
    text(60, 132, '从想法到交付，再到持续运营｜入口、专业能力、评审与退回路径', 30)
    for x, title, lines in [
        (60, 'A  用户意图', ['总入口 $product-delivery：选路 / 组合 / 继续', '读取规则、进度、版本与授权', '不足：列当前缺项，不编资料']),
        (800, 'B  能力发现', ['Skills、工具链、MCP 分开检查', '已有兼容能力复用；缺项先预览', '安装需授权，版本冲突不覆盖']),
        (1540, 'C  任务路由', ['八个独立 Skill：单步 / 组合 / 指定检查', '各自有名称与描述，读取共同规则后执行', '可直达阶段；不递归调度总入口'])]:
        rect(x, 170, 680, 175, '#edf4ff')
        text(x+24, 210, title, 28, '#234f91', '700')
        for i, line in enumerate(lines): text(x+24, 250+i*32, line)
    text(755, 265, '→', 36); text(1495, 265, '→', 36)
    rect(60, 375, 2160, 115, '#e9f5ef')
    text(84, 417, '全程规则：专业内容 → humanizer-zh → 事实与完成状态核对 → 文档交付', 28, '#1b634c', '700')
    text(84, 460, '编码：AOCI 上下文 → 实现与测试 → 索引维护与核验；未就绪停止写入。原始代码与数据不润色。')
    text(60, 550, '主流程：01 需求 → G1 → 02 产品设计 → G2 → 03 架构 → G3 → 04 开发 → G4 → 06 测试', 27, '#234f91', '700')
    text(60, 593, '                → G5 → 07 发布准备 → G6 + 授权 → 发布交接 → 07 运维 ∥ 08 运营 → G7 → 迭代 / 退出', 27, '#234f91', '700')
    text(60, 636, '05 评审贯穿全程；每个编码增量必须使用 AOCI。其他 MCP 及“专项 / 按需”能力按当前任务选择。', 24)
    y = 680
    for offset in range(0, len(CARDS), 2):
        pair = CARDS[offset:offset+2]
        row_height = max(105 + sum(39+len(wrap(content))*31 for _,content in fields) for _,_,fields in pair)
        for col, (number, title, fields) in enumerate(pair):
            x=60+col*1100
            rect(x, y, 1060, row_height, '#ffffff')
            rect(x, y, 1060, 68, '#e8eef9', '#e8eef9')
            text(x+24, y+45, number+'  '+title, 31, '#193c70', '700')
            line_y=y+107
            for label, content in fields:
                color='#a54230' if label.startswith('未通过') else '#24715b' if label in ('通过','继续') else '#40577a'
                text(x+24, line_y, label, 22, color, '700')
                line_y += 31
                for line in wrap(content):
                    text(x+24,line_y,line,24)
                    line_y+=31
                line_y+=8
        y += row_height+32
    rect(60,y,2160,245,'#fff6e7','#e4cc99')
    text(84,y+45,'缺项与失败处理：只阻塞受影响的工作，不靠伪造结果推进',29,'#835d22','700')
    for i,line in enumerate([
        '缺 Skill：发现现有能力 → 核对注册表/许可 → 预览 → 按授权补装 → 校验；同名冲突保留，专项按 --skill 选择。',
        '缺工具 / MCP：已有 CLI 或脱敏材料可替代则继续；不能替代的 SDK、设备、账号或权限明确等待，不绕过授权。',
        '评审失败：按卡内去向列返工项；获授权且 AOCI 就绪才修复。关键阻塞不放行，自审不能写成独立评审。',
        '上线失败：按批准预案止损并验证业务恢复；外部沟通、调价、生产变更、商店提交和数据删除均需明确授权。',
        '退出产品：08 做决定与规划 → 07 迁移演练 / 分批退出 / 核验 / 撤权停费；保留数据处理规则与回退窗口。']):
        text(84,y+87+i*33,line,23)
    height=y+330
    text(60,height-35,'图是 Agent 的工作路由，不是自动执行引擎；安装成功不等于产品验收，流程适用不等于所有平台已实测。',23,'#627187')
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="2280" height="{height}" viewBox="0 0 2280 {height}" role="img" aria-labelledby="title"><title id="title">Product Delivery 完整工作架构与失败路由</title><rect width="100%" height="100%" fill="#f5f7fb"/><g font-family="Microsoft YaHei, Noto Sans CJK SC, Arial, sans-serif">'+''.join(parts)+'</g></svg>\n'
    target=Path(__file__).resolve().parents[1]/'assets/architecture.svg'
    target.write_bytes(svg.encode('utf-8'))
    print(f'{target.name}: 2280 x {height}; {len(CARDS)} entries')


if __name__ == '__main__':
    render()
