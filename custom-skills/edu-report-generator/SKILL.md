---
name: edu-report-generator
description: Use when user requests generating education informatization industry research report in PDF format - includes K12 vocational, secondary vocational, higher education analysis with market data, policy analysis, competitive landscape and insights
metadata:
  author: 42ailab
  version: '1.0'
  title: 教育信息化行业报告生成器
  description_zh: 生成教育信息化实用化应用行业研究报告PDF，包含基教、K12职教、中职高职、高教四大板块，含市场数据、政策分析、竞争格局和深度洞察
---

# 教育信息化行业报告生成器

## Overview

生成专业深度的教育信息化实用化应用行业研究报告PDF，支持基教及K12职教、中职高职、高教三个学段的市场分析、政策解读、竞争格局和趋势洞察。

## When to Use

- 用户请求生成教育信息化行业研究报告
- 需要PDF格式输出
- 包含市场数据、政策分析、竞争格局
- 按版本号和时间戳保存文件

## When NOT to Use

- 生成Word/Excel等其他格式报告
- 非教育信息化主题的报告
- 简单的数据汇总而非深度行业分析

## Quick Reference

| 操作 | 命令 |
|------|------|
| 生成报告 | 调用Skill后提供报告要求 |
| 指定输出目录 | D:\AI\教育信息化 |
| 文件命名格式 | 教育信息化实用化应用报告_v{版本号}_{时间戳}.pdf |

## Report Structure

### 必须包含的内容

1. **执行摘要与核心发现**
   - 市场规模数据（2022-2027年预测）
   - AI应用占比趋势
   - 关键洞察（至少3条）

2. **政策环境分析**
   - 政策演进三阶段
   - 2024-2025年最新政策
   - 政策工具箱表格

3. **基教及K12职教市场分析**
   - 市场结构表格
   - AI教育应用深度洞察
   - 智慧校园困境分析
   - 供应商竞争图谱

4. **中职高职市场分析**
   - 虚拟仿真实训趋势
   - 产教融合平台价值重构
   - 1+X证书数据分析

5. **高教市场分析**
   - 数据中台建设洞察
   - AI for Education实践
   - 供应商格局

6. **竞争格局与趋势**
   - 市场集中度分析
   - 趋势预判（2025-2028）
   - 投资建议矩阵

### 技术规范

- 字体：使用SimHei (C:/Windows/Fonts/simhei.ttf)
- 页面：A4尺寸
- 页边距：上下2.2-2.5cm，左右2.2cm
- 页眉：报告标题
- 页脚：页码（格式：第 X 页）
- 表格：使用TableStyle统一样式
- 段落：使用ParagraphStyle控制格式

## Generation Process

### Step 1: 分析用户需求

确定以下信息：
- 报告用途（投标/行业研究/工作汇报）
- 是否有现成资料（招标文件、目录结构等）
- 特殊要求

### Step 2: 编写Python脚本

使用reportlab库生成PDF：
```python
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# 注册字体
pdfmetrics.registerFont(TTFont('SimHei', 'C:/Windows/Fonts/simhei.ttf'))
```

### Step 3: 内容组织

1. 封面 → 目录 → 执行摘要
2. 按学段分类：基教职教 → 中职高职 → 高教
3. 竞争格局 → 趋势建议 → 附录
4. 每页添加页眉页码

### Step 4: 输出文件

- 路径：D:\AI\教育信息化\
- 命名：教育信息化实用化应用报告_v{版本}_{时间戳}.pdf

## Common Mistakes

| 问题 | 原因 | 解决方案 |
|------|------|----------|
| 中文显示方块 | 字体未注册 | 使用TTFont注册SimHei |
| 表格内容被遮挡 | 列宽设置不当 | 使用自适应colWidths |
| 大量空白 | 段落间距过大 | 调整Spacer大小 |
| 页码缺失 | 未添加页脚 | 使用canvas绘制页码 |

## Resources

- 脚本文件：`scripts/generate_edu_report.py`
- 依赖库：reportlab, datetime
- 字体路径：C:/Windows/Fonts/simhei.ttf
