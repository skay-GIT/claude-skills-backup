# -*- coding: utf-8 -*-
"""
Word文档页码添加脚本
用于为生成的技术方案文档添加页码
"""

from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def add_page_numbers(doc_path):
    """
    为Word文档添加页码

    参数:
        doc_path: Word文档路径

    返回:
        bool: 成功返回True，失败返回False
    """
    try:
        doc = Document(doc_path)
        section = doc.sections[0]

        # 创建或获取页脚
        footer = section.footer
        if not footer.paragraphs:
            footer.add_paragraph()
        footer_paragraph = footer.paragraphs[0]
        footer_paragraph.clear()

        # 设置页脚内容 - 居中显示页码
        footer_paragraph.alignment = 1  # CENTER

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
            r.font.name = '宋体'

        doc.save(doc_path)
        return True
    except Exception as e:
        print(f"添加页码失败: {e}")
        return False


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        doc_path = sys.argv[1]
        if add_page_numbers(doc_path):
            print(f"已为文档添加页码: {doc_path}")
        else:
            print("页码添加失败")
    else:
        print("用法: python add_page_numbers.py <文档路径>")
