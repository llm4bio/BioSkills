---
name: peptide-esm
description: "使用 ESM / ESM-2 提取 ESM 逐残基嵌入。适用于模型与权重任务。"
---

# ESM / ESM-2

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 选定检查点与返回层，使用配套 alphabet 的 batch converter，逐条核对 token 长度。
2. 在评估模式提取 representations，去除起止和填充位置，输出每条 L×D 矩阵及可选均值。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 正文，参考文献 73](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/facebookresearch/esm)
