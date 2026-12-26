---
name: peptide-peptide-gpt
description: "使用 Peptide-GPT 核查 GPT-2 肽生成和条件标签。适用于结果分析任务。"
---

# Peptide-GPT

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 从 inference.py 对应记录读取模型、条件 token 与生成长度，去掉明确的控制符。
2. 按条件核对 HAPPENN 或 PeptideBERT 标签来源，输出每组样本数、无效记录及预测器复用情况。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.6，参考文献 126](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/aayush-shah14/PeptideGPT)
