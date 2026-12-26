---
name: peptide-pca
description: "使用 PCA 降维肽描述符矩阵。适用于随附脚本任务。"
---

# PCA

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

准备 features.csv，首行为表头，第一列是唯一 ID，后面至少两列有限数值，至少三行样本。末尾参数如有，代表运行参数。

```bash
python -m pip install numpy scikit-learn
python scripts/run.py features.csv
```

## 操作

1. 仅选择数值描述符，核查方差和异常值，保留样本顺序。
2. 中心化并按列标准化后输出前两主成分、解释方差及载荷，比较重复分析时允许轴反号。

## 交付

附上样本划分、实际使用的特征及结果表。区分原文指标与本次复算值。

[综述 · 正文 p.12](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
