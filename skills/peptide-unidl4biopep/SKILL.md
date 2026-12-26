---
name: peptide-unidl4biopep
description: "使用 UniDL4BioPep 对齐 ESM-2 表示与肽分类 CNN。适用于模型与权重任务。"
---

# UniDL4BioPep

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 打开 Pretrained_model_usage_template.ipynb，核对终点、ESM 层号及模型文件。
2. 检查去除特殊 token 后的有效长度及池化维度，按原始顺序返回类别分数和正类字典。

## 交付

附上样本划分、实际使用的特征及结果表。区分原文指标与本次复算值。

[综述 · 表 1 · p.5，参考文献 79](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/dzjxzyd/UniDL4BioPep)
