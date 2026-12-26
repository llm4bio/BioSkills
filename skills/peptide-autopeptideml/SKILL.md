---
name: peptide-autopeptideml
description: "使用 AutoPeptideML 训练和检验自定义肽性质分类基线。适用于软件接口任务。"
---

# AutoPeptideML

先核对上游版本、依赖与示例入口。用发行版示例确认返回字段，再映射实际数据。

## 操作

1. 用上游 examples 中的 notebook 导入已标注序列，先固定测试集与同源分组。
2. 仅在训练部分选择表示及模型，导出划分、参数和独立集 PR-AUC，列出重叠序列和类别分布。

## 交付

附上样本划分、实际使用的特征及结果表。区分原文指标与本次复算值。

[综述 · 表 1 · p.5，参考文献 23](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/IBM/AutoPeptideML)
