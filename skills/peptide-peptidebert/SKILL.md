---
name: peptide-peptidebert
description: "使用 PeptideBERT 核对溶血、溶解性或抗污三类预测。适用于模型与权重任务。"
---

# PeptideBERT

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 指定一个终点并核对对应检查点，检查 data/split_augment.py 对重复序列和数据增强的处理。
2. 验证注意力掩码和标签编码，按任务分列原始分值、阈值及截断记录，独立评估每个分类头。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.6，参考文献 106](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/ChakradharG/PeptideBERT)
