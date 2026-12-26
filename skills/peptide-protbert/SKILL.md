---
name: peptide-protbert
description: "使用 ProtBERT 生成 ProtBERT 序列向量。适用于模型与权重任务。"
---

# ProtBERT

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 按模型卡在残基间插空格，核实大小写和罕见字母映射。
2. 读取 last_hidden_state，结合特殊 token 掩码和 attention mask 取有效位，核对长度。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 正文，参考文献 74, 75](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://huggingface.co/Rostlab/prot_bert)
