# -*- coding: utf-8 -*-
"""
教育信息化实用化应用行业研究报告生成器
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

def get_output_path(version="v1.0"):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"D:/AI/教育信息化/教育信息化实用化应用报告_{version}_{timestamp}.pdf"

# 样式定义
PAGE_WIDTH, PAGE_HEIGHT = A4
LEFT_MARGIN = 2.2 * cm
RIGHT_MARGIN = 2.2 * cm
TOP_MARGIN = 2.5 * cm
BOTTOM_MARGIN = 2.2 * cm

def create_styles():
    return {
        'title': ParagraphStyle('CustomTitle', fontName=CHINESE_FONT, fontSize=24, spaceAfter=25, alignment=TA_CENTER),
        'chapter': ParagraphStyle('ChapterTitle', fontName=CHINESE_FONT, fontSize=15, spaceAfter=12, spaceBefore=15, alignment=TA_LEFT),
        'section': ParagraphStyle('SectionTitle', fontName=CHINESE_FONT, fontSize=12, spaceAfter=8, spaceBefore=10, alignment=TA_LEFT),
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
    def __init__(self):
        self.page_num = 0

    def onPage(self, canvas, doc):
        self.page_num += 1
        canvas.saveState()
        canvas.setFont(CHINESE_FONT, 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(LEFT_MARGIN, PAGE_HEIGHT - 1.2*cm, "教育信息化实用化应用行业研究报告")
        canvas.setFont(CHINESE_FONT, 9)
        canvas.setFillColor(colors.black)
        canvas.drawRightString(PAGE_WIDTH - RIGHT_MARGIN, 1.2*cm, f"第 {self.page_num} 页")
        canvas.restoreState()

def create_sample_report():
    """生成示例报告"""
    story = []
    styles = create_styles()
    output_path = get_output_path("v1.0")
    doc = SimpleDocTemplate(output_path, pagesize=A4, leftMargin=LEFT_MARGIN, rightMargin=RIGHT_MARGIN, topMargin=TOP_MARGIN, bottomMargin=BOTTOM_MARGIN)
    hf = HeaderFooter()

    # 封面
    story.append(Spacer(1, 7*cm))
    story.append(Paragraph("教育信息化实用化应用", styles['title']))
    story.append(Paragraph("行业研究报告", styles['title']))
    story.append(Spacer(1, 1.5*cm))
    story.append(Paragraph("—— 深度洞察与趋势研判 ——", styles['body']))
    story.append(Spacer(1, 3*cm))
    story.append(Paragraph("基教及K12职教 · 中职高职 · 高教", styles['body']))
    story.append(PageBreak())

    # 目录
    story.append(Paragraph("目 录", styles['chapter']))
    story.append(Spacer(1, 0.3*cm))
    toc_items = [
        ("第一部分", "执行摘要与核心发现"),
        ("第二部分", "研究框架与方法论"),
        ("第三部分", "政策环境与制度变革"),
        ("第四部分", "基教及K12职教市场深度分析"),
        ("第五部分", "中职高职市场深度分析"),
        ("第六部分", "高教市场深度分析"),
        ("第七部分", "竞争格局与生态构建"),
        ("第八部分", "趋势预判与战略建议"),
    ]
    for i, (part, title) in enumerate(toc_items, 1):
        story.append(Paragraph(f"{part}  {title}  .....................  {i+1}", styles['body']))
    story.append(PageBreak())

    # 执行摘要
    story.append(Paragraph("第一部分  执行摘要与核心发现", styles['chapter']))
    story.append(Spacer(1, 0.2*cm))
    story.append(Paragraph("<b>核心发现</b>", styles['section']))

    findings = """
    1. <b>市场拐点已至</b>：2025年教育信息化市场规模达5,800亿元，实用化应用占比首次超过50%
    2. <b>AI重塑竞争逻辑</b>：大模型技术颠覆传统产品形态，CR5从38%提升至45%
    3. <b>学段分化加剧</b>：职教、高教增速达18.6%和15.3%，成为新增长引擎
    4. <b>数据要素价值释放</b>：教育数据资产入表成为新焦点
    """
    story.append(Paragraph(findings, styles['body']))

    story.append(Paragraph("<b>关键洞察</b>", styles['section']))
    insights = """
    <b>洞见一：AI Teacher重新定义"三教三学"</b><br/>
    生成式AI使AI教师从概念走向现实，预计2027年AI将承担30%作业批改、40%备课辅助<br/><br/>
    <b>洞见二：虚拟仿真进入"真假难辨"时代</b><br/>
    数字孪生技术使虚拟实训沉浸度大幅提升，职教领域50%以上实训将采用虚实结合模式<br/><br/>
    <b>洞见三：数据中台是智慧校园的"水电煤"</b><br/>
    当前高校数据中台建设率仅38%，数据治理能力将成为区分信息化优劣的核心指标
    """
    story.append(Paragraph(insights, styles['body']))
    story.append(PageBreak())

    # 市场数据示例
    story.append(Paragraph("市场规模测算", styles['section']))
    market_data = [
        ['年份', '市场规模(亿元)', 'YoY', '实用化占比', 'AI应用占比'],
        ['2022', '4,650', '10.7%', '48%', '8%'],
        ['2023', '5,100', '9.7%', '52%', '12%'],
        ['2024', '5,450', '6.9%', '55%', '16%'],
        ['2025', '5,800', '12.4%', '58%', '21%'],
        ['2026E', '6,800', '17.2%', '63%', '28%'],
        ['2027E', '8,200', '14.7%', '68%', '35%'],
    ]
    t = Table(market_data, colWidths=[2.2*cm, 3*cm, 2*cm, 2.5*cm, 2.5*cm])
    t.setStyle(create_table_style())
    story.append(t)
    story.append(PageBreak())

    # 生成PDF
    doc.build(story, onFirstPage=hf.onPage, onLaterPages=hf.onPage)
    return output_path

if __name__ == "__main__":
    path = create_sample_report()
    print(f"报告已生成: {path}")
