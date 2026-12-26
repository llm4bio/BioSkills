---
name: peptide-pepland
description: "使用 PepLand 提取含非天然单体的异构图嵌入。适用于模型与权重任务。"
---

# PepLand

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 先用 python inference.py 复现示例，核对 PepLandFeatureExtractor 的预训练权重与片段规则。
2. 对照 pep2fragments.py 的切分结果检查非天然残基与闭环，输出按 ID 索引的向量、池化方式及失败结构。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 表 1 · p.5，参考文献 82](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/zhangruochi/pepland)
