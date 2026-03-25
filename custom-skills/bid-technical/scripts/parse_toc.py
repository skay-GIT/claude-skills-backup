# -*- coding: utf-8 -*-
"""
目录结构解析器
用于从目录结构文件中提取目录信息
"""

import re
import sys
from docx import Document


def parse_toc_from_docx(doc_path):
    """
    从Word文档中提取目录结构

    参数:
        doc_path: Word文档路径

    返回:
        list: 目录列表，每项包含编号、标题、层级
    """
    doc = Document(doc_path)
    toc = []

    # 常见的章节编号模式
    patterns = [
        # 阿拉伯数字编号: 24, 24.1, 24.1.1, 1, 1.1
        r'^(\d+(?:\.\d+)*)\s+(.+)$',
        # 中文编号: 第一章, 第一节, 第1章, 第1节
        r'^(第[一二三四五六七八九十\d]+章|第[一二三四五六七八九十\d]+节)\s+(.+)$',
        # 一、二、三级标题
        r'^([一二三四五六七八九十]+)[、.]\s+(.+)$',
        # (1), (2), (a), (b)
        r'^(\([a-zA-Z0-9]+\))\s+(.+)$',
    ]

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue

        # 跳过空行和特殊标记
        if text.startswith('=') or text.startswith('-') or text.startswith('*'):
            continue

        # 尝试匹配各种编号模式
        matched = False
        for pattern in patterns:
            match = re.match(pattern, text)
            if match:
                number = match.group(1)
                title = match.group(2).strip()

                # 确定层级
                level = determine_level(number)

                toc.append({
                    'number': number,
                    'title': title,
                    'level': level,
                    'full_text': text
                })
                matched = True
                break

        # 如果没有匹配到编号，检查是否为标题样式
        if not matched:
            # 检查段落样式
            style_name = para.style.name if para.style else ""
            if 'Heading' in style_name:
                # 提取标题中的文本
                level_match = re.search(r'Heading (\d+)', style_name)
                if level_match:
                    level = int(level_match.group(1))
                    # 尝试从文本中提取编号
                    for pattern in patterns:
                        match = re.match(pattern, text)
                        if match:
                            number = match.group(1)
                            title = match.group(2).strip()
                            toc.append({
                                'number': number,
                                'title': title,
                                'level': level,
                                'full_text': text
                            })
                            matched = True
                            break
                    if not matched:
                        toc.append({
                            'number': '',
                            'title': text,
                            'level': level,
                            'full_text': text
                        })

    return toc


def parse_toc_from_markdown(md_path):
    """
    从Markdown文件中提取目录结构

    参数:
        md_path: Markdown文件路径

    返回:
        list: 目录列表
    """
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()

    toc = []
    lines = content.split('\n')

    # Markdown标题模式
    md_pattern = re.compile(r'^(#{1,6})\s+(.+)$')

    for line in lines:
        line = line.strip()
        if not line:
            continue

        match = md_pattern.match(line)
        if match:
            hashes = match.group(1)
            title = match.group(2).strip()
            level = len(hashes)

            # 尝试从标题中提取编号
            number = extract_number_from_title(title)

            toc.append({
                'number': number,
                'title': title,
                'level': level,
                'full_text': line
            })

    return toc


def parse_toc_from_text(txt_path):
    """
    从纯文本文件中提取目录结构

    参数:
        txt_path: 文本文件路径

    返回:
        list: 目录列表
    """
    with open(txt_path, 'r', encoding='utf-8') as f:
        content = f.read()

    toc = []
    lines = content.split('\n')

    # 常见的目录格式模式
    patterns = [
        r'^(\d+(?:\.\d+)*)[.、]\s+(.+)$',  # 1. 2.1 2.1.1
        r'^(第[一二三四五六七八九十\d]+章)\s+(.+)$',  # 第一章
        r'^(第[一二三四五六七八九十\d]+节)\s+(.+)$',  # 第一节
        r'^([一二三四五六七八九十]+)[、.]\s+(.+)$',  # 一、 二、
        r'^(\([a-z]+\))\s+(.+)$',  # (1) (a)
    ]

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # 跳过明显不是目录的行
        if len(line) < 2:
            continue

        for pattern in patterns:
            match = re.match(pattern, line)
            if match:
                number = match.group(1)
                title = match.group(2).strip()
                level = determine_level(number)

                toc.append({
                    'number': number,
                    'title': title,
                    'level': level,
                    'full_text': line
                })
                break

    return toc


def extract_number_from_title(title):
    """
    从标题中提取编号

    参数:
        title: 标题文本

    返回:
        str: 编号，如果没有编号则返回空字符串
    """
    # 尝试匹配各种编号格式
    patterns = [
        r'^(\d+(?:\.\d+)*)\s+',  # 1 1.1 1.1.1
        r'^(第[一二三四五六七八九十\d]+章)\s+',  # 第一章
        r'^(第[一二三四五六七八九十\d]+节)\s+',  # 第一节
        r'^([一二三四五六七八九十]+)[、.]\s+',  # 一、 二、
    ]

    for pattern in patterns:
        match = re.match(pattern, title)
        if match:
            return match.group(1)

    return ''


def determine_level(number):
    """
    根据编号确定层级

    参数:
        number: 章节编号

    返回:
        int: 层级（1-6）
    """
    if not number:
        return 1

    # 阿拉伯数字层级
    if number.isdigit():
        return 1

    if '.' in number:
        parts = number.split('.')
        # 24 -> 1级
        # 24.1 -> 2级
        # 24.1.1 -> 3级
        return len(parts)

    # 中文编号
    if '章' in number:
        return 1
    if '节' in number:
        return 2

    # 一、二、三级
    cn_numbers = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5,
                  '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}
    if number[0] in cn_numbers:
        return cn_numbers[number[0]]

    return 1


def parse_toc(file_path):
    """
    通用的目录解析函数

    参数:
        file_path: 目录文件路径

    返回:
        list: 目录列表
    """
    if file_path.endswith('.docx'):
        return parse_toc_from_docx(file_path)
    elif file_path.endswith('.md'):
        return parse_toc_from_markdown(file_path)
    elif file_path.endswith('.txt'):
        return parse_toc_from_text(file_path)
    else:
        raise ValueError(f"不支持的文件格式: {file_path}")


def print_toc(toc):
    """打印目录结构"""
    print("=" * 60)
    print("目录结构")
    print("=" * 60)

    for i, item in enumerate(toc):
        level = item['level']
        indent = "  " * (level - 1)
        number = item['number'] + " " if item['number'] else ""
        print(f"{indent}{number}{item['title']}")

    print()
    print(f"共 {len(toc)} 个章节/小节")


def export_toc_json(toc, output_path):
    """导出目录为JSON格式"""
    import json
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(toc, f, ensure_ascii=False, indent=2)
    print(f"目录已导出到: {output_path}")


if __name__ == '__main__':
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        try:
            toc = parse_toc(file_path)
            print_toc(toc)

            # 如果提供了输出路径，导出为JSON
            if len(sys.argv) > 2:
                export_toc_json(toc, sys.argv[2])
        except Exception as e:
            print(f"解析失败: {e}")
    else:
        print("用法: python parse_toc.py <目录文件路径> [输出JSON路径]")
        print("支持格式: .docx, .md, .txt")
