# Claude Code Skills Backup

备份日期: 2026-03-25

## 自定义技能列表

| 技能名称 | 描述 |
|---------|------|
| bid-technical | 标书技术方案编写助手 |
| edu-report-generator | 教育信息化行业研究报告生成器 |
| research-to-diagram | 深度调研主题并自动生成知识关系图谱PDF |
| skill-snapshot | 技能快照工具 |
| skill-snapshot-skill | 技能快照技能 |
| 方案内容补充 | 技术方案详细编写助手 |

## 恢复方法

将 `custom-skills/` 目录下的技能复制到 Claude Code 的 skills 目录即可。

```bash
# 备份
cp -r custom-skills/* ~/.claude/skills/

# 或使用 42plugin 安装
42plugin install <skill-path>
```
