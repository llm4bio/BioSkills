---
name: peptide-peptideclm
description: "使用 PeptideCLM 使用肽化学语言模型评估膜通透性。适用于模型与权重任务。"
---

# PeptideCLM

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 使用上游 notebook 配套的 SMILES tokenizer 和通透性分类头，记录未知 token 与截断。
2. 按训练时的 SMILES 规则编码，对同一结构的不同写法检查预测漂移，返回模型分值及标签方向。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.5，参考文献 28](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/AaronFeller/PeptideCLM)
