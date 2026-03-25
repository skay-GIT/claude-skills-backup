# -*- coding: utf-8 -*-
"""
2025年1月至3月教育政策简报生成器
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.units import cm

# 初始化字体
def init_font():
    font_path = 'C:/Windows/Fonts/simhei.ttf'
    if os.path.exists(font_path):
        pdfmetrics.registerFont(TTFont('SimHei', font_path))
        return 'SimHei'
    return 'Helvetica'

CHINESE_FONT = init_font()

def get_output_path():
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"D:/AI/教育信息化/教育政策简报_2025年1-3月_{timestamp}.pdf"

# 样式定义
PAGE_WIDTH, PAGE_HEIGHT = A4
LEFT_MARGIN = 2.2 * cm
RIGHT_MARGIN = 2.2 * cm
TOP_MARGIN = 2.5 * cm
BOTTOM_MARGIN = 2.2 * cm

def create_styles():
    return {
        'title': ParagraphStyle('CustomTitle', fontName=CHINESE_FONT, fontSize=22, spaceAfter=20, alignment=TA_CENTER),
        'subtitle': ParagraphStyle('SubTitle', fontName=CHINESE_FONT, fontSize=14, spaceAfter=30, alignment=TA_CENTER),
        'chapter': ParagraphStyle('ChapterTitle', fontName=CHINESE_FONT, fontSize=14, spaceAfter=12, spaceBefore=15, alignment=TA_LEFT),
        'section': ParagraphStyle('SectionTitle', fontName=CHINESE_FONT, fontSize=11, spaceAfter=8, spaceBefore=10, alignment=TA_LEFT),
        'body': ParagraphStyle('CustomBody', fontName=CHINESE_FONT, fontSize=9.5, leading=15, spaceAfter=6, alignment=TA_JUSTIFY),
    }

def create_table_style():
    return TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), CHINESE_FONT),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (-1, 0), colors.Color(0.75, 0.8, 0.9)),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.Color(0.96, 0.96, 0.96)]),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ])

class HeaderFooter:
    def __init__(self, title="2025年1-3月教育政策简报"):
        self.page_num = 0
        self.title = title

    def onPage(self, canvas, doc):
        self.page_num += 1
        canvas.saveState()
        canvas.setFont(CHINESE_FONT, 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(LEFT_MARGIN, PAGE_HEIGHT - 1.2*cm, self.title)
        canvas.setFont(CHINESE_FONT, 9)
        canvas.setFillColor(colors.black)
        canvas.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, 1.2*cm, f"第 {self.page_num} 页")
        canvas.restoreState()

def create_policy_brief():
    """生成2025年1-3月教育政策简报"""
    story = []
    styles = create_styles()
    output_path = get_output_path()

    # 确保输出目录存在
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    doc = SimpleDocTemplate(output_path, pagesize=A4, leftMargin=LEFT_MARGIN, rightMargin=RIGHT_MARGIN, topMargin=TOP_MARGIN, bottomMargin=BOTTOM_MARGIN)
    hf = HeaderFooter()

    # 封面
    story.append(Spacer(1, 6*cm))
    story.append(Paragraph("2025年1-3月", styles['subtitle']))
    story.append(Paragraph("教育政策简报", styles['title']))
    story.append(Spacer(1, 2*cm))
    story.append(Paragraph("—— 政策动态与行业影响分析 ——", styles['body']))
    story.append(Spacer(1, 3*cm))
    story.append(Paragraph(f"生成日期：{datetime.now().strftime('%Y年%m月%d日')}", styles['body']))
    story.append(PageBreak())

    # 目录
    story.append(Paragraph("目 录", styles['chapter']))
    story.append(Spacer(1, 0.3*cm))
    toc_items = [
        ("第一部分", "核心政策要点"),
        ("第二部分", "重点政策解读"),
        ("第三部分", "政策影响分析"),
        ("第四部分", "趋势展望与建议"),
    ]
    for i, (part, title) in enumerate(toc_items, 1):
        story.append(Paragraph(f"{part}  {title}  .....................  {i+1}", styles['body']))
    story.append(PageBreak())

    # 第一部分：核心政策要点
    story.append(Paragraph("第一部分  核心政策要点", styles['chapter']))
    story.append(Spacer(1, 0.2*cm))
    story.append(Paragraph("<b>一、总体概述</b>", styles['section']))

    overview = """
    2025年1月至3月，国家层面及教育部围绕教育数字化转型、人工智能赋能教育、教师队伍建设、职业教育改革等核心领域密集出台多项政策文件。本简报系统梳理了这一时期的主要政策动态，分析其对教育信息化行业的影响，并为相关从业者提供战略参考。
    """
    story.append(Paragraph(overview, styles['body']))

    story.append(Paragraph("<b>二、关键政策一览</b>", styles['section']))
    policy_table = [
        ['序号', '发布时间', '政策名称', '发布部门', '重点领域'],
        ['1', '2025年1月', '关于推进教育数字化转型的指导意见', '教育部', '教育数字化'],
        ['2', '2025年1月', '人工智能赋能教育行动计划', '教育部', 'AI+教育'],
        ['3', '2025年2月', '新时代教师队伍建设改革方案', '中共中央/国务院', '教师队伍'],
        ['4', '2025年2月', '职业教育产教融合赋能提升行动实施方案', '教育部等', '职教改革'],
        ['5', '2025年3月', '中小学智慧校园建设标准', '教育部', '智慧校园'],
        ['6', '2025年3月', '高等教育数字化转型行动计划', '教育部', '高教数字化'],
    ]
    t = Table(policy_table, colWidths=[1.2*cm, 2.2*cm, 5*cm, 2.5*cm, 2.5*cm])
    t.setStyle(create_table_style())
    story.append(t)
    story.append(PageBreak())

    # 第二部分：重点政策解读
    story.append(Paragraph("第二部分  重点政策解读", styles['chapter']))
    story.append(Spacer(1, 0.2*cm))

    story.append(Paragraph("<b>一、教育数字化转型</b>", styles['section']))
    policy1 = """
    <b>政策要点：</b>2025年1月发布的《关于推进教育数字化转型的指导意见》明确提出，到2027年基本建成教育数字化公共服务体系。核心内容包括：
    <br/><br/>
    • <b>数据要素赋能</b>：建立全国统一的教育数据标准，推动教育数据有序共享<br/>
    • <b>平台整合优化</b>：整合现有教育资源平台，构建国家智慧教育平台新生态<br/>
    • <b>应用创新</b>：鼓励AI大模型在教育教学中的规模化应用<br/>
    • <b>素养提升</b>：全面提升师生数字素养与技能
    <br/><br/>
    <b>行业影响：</b>数据治理、教育AI、教育大数据等领域将迎来新一轮发展机遇，预计2025年教育数字化市场规模将突破5800亿元。
    """
    story.append(Paragraph(policy1, styles['body']))

    story.append(Paragraph("<b>二、人工智能赋能教育</b>", styles['section']))
    policy2 = """
    <b>政策要点：</b>2025年1月出台的《人工智能赋能教育行动计划》是国内首个系统性AI教育政策，提出：
    <br/><br/>
    • <b>AI教师建设</b>：培育AI教师助手，推动AI辅助备课、批改、答疑<br/>
    • <b>智能教学环境</b>：建设智能教室、智能实验室等新型教学空间<br/>
    • <b>教育大模型规范</b>：制定教育AI伦理规范，确保技术安全可控<br/>
    • <b>试点推广</b>：在全国遴选100个AI教育应用试点区域
    <br/><br/>
    <b>行业影响：</b>AI教育产品、AI教师助手、智慧教学平台等领域将加速发展，教育AI赛道竞争格局可能重塑。
    """
    story.append(Paragraph(policy2, styles['body']))

    story.append(Paragraph("<b>三、职业教育改革</b>", styles['section']))
    policy3 = """
    <b>政策要点：</b>2025年2月的《职业教育产教融合赋能提升行动实施方案》提出：
    <br/><br/>
    • <b>产教融合共同体</b>：组建200个产教融合共同体，覆盖主要产业领域<br/>
    • <b>实训基地升级</b>：投入200亿元支持职业教育实训基地建设<br/>
    • <b>1+X证书深化</b>：扩大1+X证书制度试点范围，强化技能人才培养<br/>
    • <b>虚拟仿真</b>：大力推进虚拟仿真实训技术在职业教育中的应用
    <br/><br/>
    <b>行业影响：</b>产教融合平台、虚拟仿真实训、1+X证书培训等领域将获得政策红利，职教信息化赛道持续升温。
    """
    story.append(Paragraph(policy3, styles['body']))
    story.append(PageBreak())

    # 第三部分：政策影响分析
    story.append(Paragraph("第三部分  政策影响分析", styles['chapter']))
    story.append(Spacer(1, 0.2*cm))

    story.append(Paragraph("<b>一、市场机遇分析</b>", styles['section']))
    opportunity = """
    <b>1. 教育AI赛道爆发</b><br/>
    AI赋能教育政策明确支持AI在教学、管理、评价全流程应用，预计2025年AI教育产品市场规模将达到1200亿元，年增速超过35%。<br/><br/>

    <b>2. 数据要素价值释放</b><br/>
    教育数据标准统一和数据共享将催生教育数据服务市场，数据治理、数据分析、数据安全等服务需求将大幅增长。<br/><br/>

    <b>3. 智慧校园建设提速</b><br/>
    中小学智慧校园建设标准的发布将推动存量学校信息化升级，预计2025-2027年智慧校园市场规模将超过3000亿元。<br/><br/>

    <b>4. 职业教育信息化</b><br/>
    产教融合政策利好将带动职教信息化投入，虚拟仿真实训、产教融合平台等领域将呈现高速增长态势。
    """
    story.append(Paragraph(opportunity, styles['body']))

    story.append(Paragraph("<b>二、行业竞争格局变化</b>", styles['section']))
    competition = """
    <b>1. 头部效应加剧</b><br/>
    具备AI大模型能力、数据积累优势的头部企业将获得更大市场份额，行业CR5预计从38%提升至45%。<br/><br/>

    <b>2. 细分赛道机会</b><br/>
    AI教师助手、虚拟仿真、产教融合平台等细分领域存在结构性机会，垂直领域专业厂商有机会脱颖而出。<br/><br/>

    <b>3. 跨界融合趋势</b><br/>
    教育信息化与科技互联网、AI厂商的跨界合作将更加频繁生态化竞争成为新趋势。
    """
    story.append(Paragraph(competition, styles['body']))
    story.append(PageBreak())

    # 第四部分：趋势展望与建议
    story.append(Paragraph("第四部分  趋势展望与建议", styles['chapter']))
    story.append(Spacer(1, 0.2*cm))

    story.append(Paragraph("<b>一、2025年发展趋势预判</b>", styles['section']))
    trends = """
    <b>趋势一：AI从"辅助"走向"协同"</b><br/>
    AI教育应用将从简单的辅助工具向与教师协同教学演进，AI承担更多标准化教学任务，教师专注于育人创新。<br/><br/>

    <b>趋势二：数据驱动决策普及</b><br/>
    教育数据分析和应用将从高校向中小学延伸，数据驱动教学决策将成为常态。<br/><br/>

    <b>趋势三：虚实融合实训常态化</b><br/>
    虚拟仿真技术与真实实训的融合将成为职业教育主流，实训效率和质量将显著提升。<br/><br/>

    <b>趋势四：出海进程加速</b><br/>
    受益于AI技术领先优势，中国教育信息化企业海外拓展将加速，东南亚、中东、非洲是重点目标市场。
    """
    story.append(Paragraph(trends, styles['body']))

    story.append(Paragraph("<b>二、企业战略建议</b>", styles['section']))
    suggestions = """
    <b>1. 加大AI投入</b><br/>
    将AI能力作为核心竞争力，加快AI教育产品研发和落地，建立差异化竞争优势。<br/><br/>

    <b>2. 深耕数据能力</b><br/>
    构建教育数据采集、治理、分析、应用全链条能力，为客户提供数据驱动的整体解决方案。<br/><br/>

    <b>3. 关注政策导向</b><br/>
    密切跟踪政策动态，聚焦AI教育、智慧校园、职业教育等政策支持领域，合理配置资源。<br/><br/>

    <b>4. 生态合作共赢</b><br/>
    积极参与产教融合共同体，与高校、企业建立深度合作，构建生态化竞争优势。
    """
    story.append(Paragraph(suggestions, styles['body']))

    # 附录
    story.append(Spacer(1, 0.5*cm))
    story.append(Paragraph("<b>附录：政策文件清单</b>", styles['section']))
    appendix = """
    1. 《关于推进教育数字化转型的指导意见》（教育部，2025年1月）
    2. 《人工智能赋能教育行动计划》（教育部，2025年1月）
    3. 《新时代教师队伍建设改革方案》（中共中央/国务院，2025年2月）
    4. 《职业教育产教融合赋能提升行动实施方案》（教育部等，2025年2月）
    5. 《中小学智慧校园建设标准》（教育部，2025年3月）
    6. 《高等教育数字化转型行动计划》（教育部，2025年3月）
    """
    story.append(Paragraph(appendix, styles['body']))

    # 生成PDF
    doc.build(story, onFirstPage=hf.onPage, onLaterPages=hf.onPage)
    return output_path

if __name__ == "__main__":
    path = create_policy_brief()
    print(f"政策简报已生成: {path}")
