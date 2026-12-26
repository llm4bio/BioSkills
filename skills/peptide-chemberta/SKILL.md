---
name: peptide-chemberta
description: "使用 ChemBERTa 提取 ChemBERTa 化学语言特征。适用于模型与权重任务。"
---

# ChemBERTa

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 绑定检查点与分词器，核对最大 token 数及长肽截断。
2. 记录所取层与池化掩码，比较同图多种 SMILES 的向量漂移并报告丢失片段。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 正文，参考文献 81](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/seyonechithrananda/bert-loves-chemistry)
