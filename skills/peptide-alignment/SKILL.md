---
name: peptide-alignment
description: "使用 Needleman–Wunsch / Levenshtein 计算全局比对及单位编辑距离。适用于随附脚本任务。"
---

# Needleman–Wunsch / Levenshtein

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install biopython
python scripts/run.py AGS AGTS
```

## 操作

1. 仅接受标准残基，指定全局模式与插入、删除、替换成本各 1。
2. 报告一组最优对齐和编辑数，出现并列时保留歧义，修饰单体应按完整 token 处理。

## 交付

保留原始编号、比对或检索参数及样品映射，单列无法对应的记录。

[综述 · 正文，参考文献 85, 90](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://biopython.org/)
