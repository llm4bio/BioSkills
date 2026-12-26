---
name: peptide-molformer
description: "使用 MoLFormer 编码肽 SMILES 的 MoLFormer 表示。适用于模型与权重任务。"
---

# MoLFormer

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 检查模型卡的规范化及立体信息处理，对 D/L 对照检查分词结果。
2. 固定池化方式，输出有效 token 数与向量，对相同编码的异构体标注表示碰撞。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 正文，参考文献 80](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/IBM/molformer)
