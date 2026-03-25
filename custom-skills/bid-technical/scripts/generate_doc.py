# -*- coding: utf-8 -*-
"""
技术方案Word文档生成器
用于生成符合格式要求的技术方案文档
"""

import sys
import os
from datetime import datetime
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING


class BidDocGenerator:
    """技术方案文档生成器"""

    def __init__(self, template_path=None):
        """
        初始化生成器

        参数:
            template_path: 模板文件路径（可选）
        """
        self.doc = Document()
        self.template_path = template_path

        # 设置默认页面边距
        for section in self.doc.sections:
            section.top_margin = Cm(2.54)
            section.bottom_margin = Cm(2.54)
            section.left_margin = Cm(2.54)
            section.right_margin = Cm(2.54)

    def set_chinese_font(self, run, font_name='宋体', font_size=12):
        """
        设置中文字体

        参数:
            run: Word run对象
            font_name: 字体名称
            font_size: 字体大小
        """
        run.font.name = font_name
        run.font.size = Pt(font_size)

        # 设置中文字体的XML属性
        r = run._r
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), font_name)
        rFonts.set(qn('w:eastAsia'), font_name)
        rFonts.set(qn('w:hAnsi'), font_name)
        r._r.append(rFonts)

    def add_heading(self, text, level=1):
        """
        添加标题

        参数:
            text: 标题文本
            level: 标题级别（1-6）

        返回:
            paragraph: 添加的段落对象
        """
        # 根据级别设置格式
        if level == 1:
            # 一级标题
            heading = self.doc.add_heading(text, level=1)
            heading.style.font.size = Pt(16)
            heading.style.font.bold = True
            heading.style.font.name = '黑体'

            # 设置段前段后间距
            heading.paragraph_format.space_before = Pt(18)
            heading.paragraph_format.space_after = Pt(18)

            # 设置中文字体
            for run in heading.runs:
                self.set_chinese_font(run, '黑体', 16)
                run.font.bold = True

        elif level == 2:
            # 二级标题
            heading = self.doc.add_heading(text, level=2)
            heading.style.font.size = Pt(14)
            heading.style.font.bold = True
            heading.style.font.name = '黑体'

            # 设置段前段后间距
            heading.paragraph_format.space_before = Pt(12)
            heading.paragraph_format.space_after = Pt(12)

            # 设置中文字体
            for run in heading.runs:
                self.set_chinese_font(run, '黑体', 14)
                run.font.bold = True

        elif level == 3:
            # 三级标题
            heading = self.doc.add_heading(text, level=3)
            heading.style.font.size = Pt(12)
            heading.style.font.bold = True
            heading.style.font.name = '黑体'

            # 设置段前段后间距
            heading.paragraph_format.space_before = Pt(6)
            heading.paragraph_format.space_after = Pt(6)

            # 设置中文字体
            for run in heading.runs:
                self.set_chinese_font(run, '黑体', 12)
                run.font.bold = True

        return heading

    def add_paragraph(self, text, indent=True):
        """
        添加段落

        参数:
            text: 段落文本
            indent: 是否首行缩进

        返回:
            paragraph: 添加的段落对象
        """
        para = self.doc.add_paragraph(text)

        # 设置段落格式
        para.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY  # 两端对齐

        # 设置行距
        para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        para.paragraph_format.line_spacing = Pt(12)  # 1.5倍行距

        # 设置首行缩进
        if indent:
            para.paragraph_format.first_line_indent = Pt(24)  # 2字符

        # 设置字体
        for run in para.runs:
            self.set_chinese_font(run, '宋体', 12)
            run.font.bold = False

        return para

    def add_table(self, data, has_header=True):
        """
        添加表格

        参数:
            data: 表格数据（二维列表）
            has_header: 是否包含表头

        返回:
            table: 添加的表格对象
        """
        # 添加表格
        rows = len(data)
        cols = len(data[0]) if data else 0
        table = self.doc.add_table(rows=rows, cols=cols)
        table.style = 'Table Grid'

        # 填充数据
        for i, row_data in enumerate(data):
            row = table.rows[i]
            for j, cell_text in enumerate(row_data):
                cell = row.cells[j]
                cell.text = str(cell_text)

                # 设置单元格对齐
                cell.paragraphs[0].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cell.paragraphs[0].paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

                # 设置字体
                for run in cell.paragraphs[0].runs:
                    self.set_chinese_font(run, '宋体', 10.5)
                    run.font.bold = False

                # 如果是第一行，设置表头样式
                if i == 0 and has_header:
                    for run in cell.paragraphs[0].runs:
                        run.font.bold = True

        return table

    def add_page_break(self):
        """添加分页符"""
        self.doc.add_page_break()

    def add_page_numbers(self):
        """添加页码"""
        for section in self.doc.sections:
            # 创建或获取页脚
            footer = section.footer
            if not footer.paragraphs:
                footer.add_paragraph()
            footer_paragraph = footer.paragraphs[0]
            footer_paragraph.clear()

            # 设置页脚居中
            footer_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

            # 添加页码
            run = footer_paragraph.add_run()
            run.text = '— '

            # 添加页码域
            fldChar1 = OxmlElement('w:fldChar')
            fldChar1.set(qn('w:fldCharType'), 'begin')

            instrText = OxmlElement('w:instrText')
            instrText.text = 'PAGE'

            fldChar2 = OxmlElement('w:fldChar')
            fldChar2.set(qn('w:fldCharType'), 'end')

            r = run._r
            r.append(fldChar1)
            r.append(instrText)
            r.append(fldChar2)

            run2 = footer_paragraph.add_run()
            run2.text = ' —'

            # 设置页脚字体
            for r in footer_paragraph.runs:
                r.font.size = Pt(10)
                self.set_chinese_font(r, '宋体', 10)

    def save(self, output_path):
        """
        保存文档

        参数:
            output_path: 输出文件路径
        """
        # 确保目录存在
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        self.doc.save(output_path)
        return output_path


def generate_document_from_toc(toc, content_map, output_path, required_pages=None):
    """
    根据目录结构和内容生成Word文档

    参数:
        toc: 目录结构列表
        content_map: 内容映射字典 {章节编号: 内容}
        output_path: 输出文件路径
        required_pages: 要求页数（可选）

    返回:
        str: 生成的文档路径
    """
    generator = BidDocGenerator()

    # 遍历目录生成内容
    for item in toc:
        number = item.get('number', '')
        title = item.get('title', '')
        level = item.get('level', 1)

        # 确定标题级别
        if level == 1:
            heading_level = 1
        elif level == 2:
            heading_level = 2
        else:
            heading_level = 3

        # 添加章节标题
        heading_text = f"{number} {title}" if number else title
        generator.add_heading(heading_text, level=heading_level)

        # 获取并添加内容
        if number in content_map:
            content = content_map[number]
            if isinstance(content, list):
                for para in content:
                    generator.add_paragraph(para)
            else:
                generator.add_paragraph(str(content))

    # 添加页码
    generator.add_page_numbers()

    # 保存文档
    generator.save(output_path)

    return output_path


if __name__ == '__main__':
    # 测试代码
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
    else:
        output_path = 'D:/AI/方案生成/测试文档.docx'

    # 创建生成器
    gen = BidDocGenerator()

    # 添加测试内容
    gen.add_heading('24 项目技术方案', level=1)
    gen.add_paragraph('这是测试段落内容。')

    gen.add_heading('24.1 项目概述', level=2)
    gen.add_paragraph('这是项目概述的详细内容。')

    # 添加表格
    table_data = [
        ['序号', '项目', '说明'],
        ['1', '测试1', '说明1'],
        ['2', '测试2', '说明2']
    ]
    gen.add_table(table_data)

    # 添加页码
    gen.add_page_numbers()

    # 保存
    gen.save(output_path)
    print(f"文档已生成: {output_path}")
