---
name: peptide-peptune
description: "使用 PepTune 检查离散扩散的多目标候选表。适用于结果分析任务。"
---

# PepTune

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 核对模型卡、tokenizer、目标方向和缺失值，解析修饰肽 SMILES 并保留立体信息。
2. 同结构多次采样保留来源，在同尺度目标表上复核 Pareto 支配关系，列出不可比较条目。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.7，参考文献 29](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://huggingface.co/ChatterjeeLab/PepTune)
