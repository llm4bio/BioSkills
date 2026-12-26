---
name: peptide-reinvent
description: "使用 REINVENT 追溯 PepINVENT 与 REINVENT 的实现差异。适用于结果分析任务。"
---

# REINVENT

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 从运行日志确定小分子基线版本、词表与评分组件，核实是否使用肽片段 tokenizer。
2. 按输入格式、闭环支持、奖励项与失败记录整理对照表，标明版本不匹配项。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 正文，参考文献 127](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/MolecularAI/REINVENT4)
