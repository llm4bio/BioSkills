---
name: peptide-prott5
description: "使用 ProtT5 / Prot-T5-XL 提取 ProtT5 编码器表示。适用于模型与权重任务。"
---

# ProtT5 / Prot-T5-XL

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 固定模型大小、预训练语料及精度，按词表空格分词，记录未知符号。
2. 仅取 encoder 隐状态，剔除 EOS 和补齐位置，保存逐位矩阵和池化维度。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 正文，参考文献 74, 75](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://huggingface.co/Rostlab/prot_t5_xl_uniref50)
