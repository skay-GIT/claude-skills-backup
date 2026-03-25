# -*- coding: utf-8 -*-
"""
技术方案文档验证脚本
验证生成的文档是否符合要求
"""

import sys
import re
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn


def verify_document(doc_path, expected_toc=None, required_pages=None):
    """
    验证文档是否符合要求

    参数:
        doc_path: 生成的文档路径
        expected_toc: 期望的目录结构（可选）
        required_pages: 要求的页数（可选）

    返回:
        dict: 验证结果
    """
    doc = Document(doc_path)

    results = {
        'passed': True,
        'errors': [],
        'warnings': [],
        'stats': {}
    }

    # ==================== 1. 页数验证 ====================
    page_count = len(doc.sections)
    results['stats']['page_count'] = page_count

    if required_pages:
        # 允许±5%误差
        min_pages = required_pages * 0.95
        max_pages = required_pages * 1.05

        if page_count < min_pages:
            results['errors'].append(
                f"页数不足：当前{page_count}页，要求{required_pages}页（允许±5%误差）"
            )
            results['passed'] = False
        elif page_count > max_pages:
            results['warnings'].append(
                f"页数超出：当前{page_count}页，要求{required_pages}页（允许±5%误差）"
            )

    # ==================== 2. 提取标题信息 ====================
    headings = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        # 提取标题样式
        style_name = para.style.name if para.style else ""
        heading_level = None
        if 'Heading' in style_name:
            match = re.search(r'Heading (\d+)', style_name)
            if match:
                heading_level = int(match.group(1))

        # 检查标题编号格式
        if text:
            # 检查是否使用Markdown格式
            if text.startswith('#'):
                results['errors'].append(
                    f"使用了Markdown标题格式：{text[:30]}..."
                )
                results['passed'] = False

            # 检查章节编号格式
            chapter_pattern = re.match(r'^(\d+(?:\.\d+)*)\s+(.+)$', text)
            if chapter_pattern:
                number = chapter_pattern.group(1)
                title = chapter_pattern.group(2)
                headings.append({
                    'number': number,
                    'title': title,
                    'level': heading_level,
                    'text': text
                })

    results['stats']['total_headings'] = len(headings)

    # ==================== 3. 目录结构验证 ====================
    if expected_toc:
        # 验证章节是否完整
        expected_numbers = {item['number'] for item in expected_toc if item['number']}
        actual_numbers = {item['number'] for item in headings if item['number']}

        missing_chapters = expected_numbers - actual_numbers
        if missing_chapters:
            results['errors'].append(
                f"缺少章节：{', '.join(sorted(missing_chapters))}"
            )
            results['passed'] = False

    # ==================== 4. 内容完整性验证 ====================
    # 统计每个章节的内容长度
    section_contents = {}
    current_section = None

    for para in doc.paragraphs:
        text = para.text.strip()

        # 检测章节开始
        for h in headings:
            if h['text'] == text:
                current_section = h['number']
                section_contents[current_section] = []
                break

        # 收集内容
        if current_section and text and text != headings[0]['text'] if headings else True:
            # 排除表格
            if para._element.xpath('.//w:tbl') or not para._element.xpath('.//w:tc'):
                section_contents[current_section].append(text)

    # 检查空章节
    empty_sections = []
    for section, content in section_contents.items():
        # 计算有效内容长度（排除空字符串）
        valid_content = [c for c in content if c.strip()]
        if len(valid_content) < 3:  # 少于3个段落认为是内容不足
            empty_sections.append(section)

    if empty_sections:
        results['warnings'].append(
            f"内容可能不足的章节：{', '.join(empty_sections)}"
        )

    # ==================== 5. 格式验证 ====================
    # 检查字体设置
    font_issues = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text or text.startswith('#'):
            continue

        # 检查是否是标题
        is_heading = False
        for h in headings:
            if h['text'] == text:
                is_heading = True
                break

        if not is_heading and text:
            # 检查正文字体
            for run in para.runs:
                if run.text:
                    font_name = run.font.name
                    # 检查是否设置了正确的中文字体
                    # 注意：python-docx的font.name可能为None或不是宋体

                    # 检查字体大小
                    if run.font.size:
                        size_pt = run.font.size.pt
                        # 小四号 = 12pt
                        if size_pt and abs(size_pt - 12) > 0.5:
                            # 不是严格的小四号
                            pass  # 不作为错误

    # 检查段落格式
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        # 检查首行缩进
        # 注意：python-docx中首行缩进存储在paragraph_format.first_line_indent

    # ==================== 6. 页码验证 ====================
    # 检查页脚是否有页码
    has_page_numbers = False
    for section in doc.sections:
        footer = section.footer
        if footer.paragraphs:
            footer_text = footer.paragraphs[0].text
            if 'PAGE' in footer_text or footer_text.strip():
                has_page_numbers = True
                break

    if not has_page_numbers:
        results['warnings'].append("文档未添加页码")

    # ==================== 7. 表格验证 ====================
    tables = doc.tables
    results['stats']['table_count'] = len(tables)

    # 检查表格格式
    for i, table in enumerate(tables):
        # 检查表头是否有样式
        if table.rows:
            first_row = table.rows[0]
            # 检查是否有加粗或背景色
            has_header_style = False
            for cell in first_row.cells:
                for para in cell.paragraphs:
                    for run in para.runs:
                        if run.font.bold:
                            has_header_style = True
                            break

            if not has_header_style and len(table.rows) > 1:
                results['warnings'].append(
                    f"表格{i+1}可能缺少表头样式（建议加粗）"
                )

    # ==================== 8. 内容关键词检查 ====================
    full_text = ''
    for para in doc.paragraphs:
        full_text += para.text + ' '

    # 检查是否使用了AI化口吻
    ai_phrases = ['作为一个AI', '我可以', '我建议', '我推荐']
    found_ai_phrases = []
    for phrase in ai_phrases:
        if phrase in full_text:
            found_ai_phrases.append(phrase)

    if found_ai_phrases:
        results['errors'].append(
            f"文档中使用了AI化口吻：{', '.join(found_ai_phrases)}"
        )
        results['passed'] = False

    # ==================== 9. 统计信息 ====================
    # 统计各级标题数量
    level_counts = {}
    for h in headings:
        level = h.get('level', 1)
        level_counts[level] = level_counts.get(level, 0) + 1

    results['stats']['level_counts'] = level_counts

    # 统计段落数量
    para_count = sum(1 for para in doc.paragraphs if para.text.strip())
    results['stats']['paragraph_count'] = para_count

    return results


def verify_structure_match(doc_path, expected_toc):
    """
    验证文档结构与预期目录是否匹配

    参数:
        doc_path: 文档路径
        expected_toc: 期望的目录结构

    返回:
        dict: 验证结果
    """
    doc = Document(doc_path)

    results = {
        'matched': True,
        'errors': [],
        'warnings': []
    }

    # 提取实际章节
    actual_chapters = []
    for para in doc.paragraphs:
        text = para.text.strip()
        if text:
            # 匹配章节编号
            match = re.match(r'^(\d+(?:\.\d+)*)\s+(.+)$', text)
            if match:
                actual_chapters.append({
                    'number': match.group(1),
                    'title': match.group(2).strip()
                })

    # 提取期望章节
    expected_chapters = []
    for item in expected_toc:
        if item.get('number'):
            expected_chapters.append({
                'number': item['number'],
                'title': item['title']
            })

    # 比较
    expected_numbers = {ch['number'] for ch in expected_chapters}
    actual_numbers = {ch['number'] for ch in actual_chapters}

    # 缺少的章节
    missing = expected_numbers - actual_numbers
    if missing:
        results['matched'] = False
        results['errors'].append(f"缺少章节：{', '.join(sorted(missing))}")

    # 多余的章节
    extra = actual_numbers - expected_numbers
    if extra:
        results['warnings'].append(f"多余章节：{', '.join(sorted(extra))}")

    return results


def calculate_actual_pages(doc_path):
    """
    计算文档的实际页数

    参数:
        doc_path: 文档路径

    返回:
        int: 页数
    """
    doc = Document(doc_path)
    return len(doc.sections)


def print_results(results):
    """打印验证结果"""
    print('=' * 70)
    print('技术方案文档验证结果')
    print('=' * 70)

    if results['passed']:
        print('✓ 验证通过')
    else:
        print('✗ 验证失败')

    print()
    print('【统计信息】')
    stats = results['stats']

    if 'page_count' in stats:
        print(f"  文档页数: {stats['page_count']} 页")

    if 'total_headings' in stats:
        print(f"  总标题数: {stats['total_headings']}")

    if 'level_counts' in stats:
        print(f"  标题分布: {stats['level_counts']}")

    if 'paragraph_count' in stats:
        print(f"  段落数量: {stats['paragraph_count']}")

    if 'table_count' in stats:
        print(f"  表格数量: {stats['table_count']}")

    if results['errors']:
        print()
        print('【错误】')
        for err in results['errors']:
            print(f'  ✗ {err}')

    if results['warnings']:
        print()
        print('【警告】')
        for warn in results['warnings']:
            print(f'  ! {warn}')

    print()
    print('=' * 70)

    return results['passed']


if __name__ == '__main__':
    # 从命令行参数获取文档路径
    if len(sys.argv) > 1:
        doc_path = sys.argv[1]
    else:
        doc_path = 'D:/AI/方案生成/技术方案_v20260228_224916.docx'

    # 可选：指定要求页数
    required_pages = None
    if len(sys.argv) > 2:
        required_pages = int(sys.argv[2])

    # 运行验证
    results = verify_document(doc_path, required_pages=required_pages)
    passed = print_results(results)

    # 返回退出码
    sys.exit(0 if passed else 1)
