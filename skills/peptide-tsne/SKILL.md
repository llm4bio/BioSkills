---
name: peptide-tsne
description: "使用 t-SNE dimensionality reduction 可视化肽描述符空间。适用于随附脚本任务。"
---

# t-SNE dimensionality reduction

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

准备 features.csv，首行为表头，第一列是唯一 ID，后面至少两列有限数值，至少三行样本。末尾参数如有，代表perplexity。

```bash
python -m pip install numpy scikit-learn
python scripts/run.py features.csv 2
```

## 操作

1. 按 ID 对齐数值矩阵，设 perplexity 小于样本数，固定随机种子并保存预处理。
2. 换种子检查邻域重叠，将标签作为图层，避免从二维簇间距离推断活性差异。

## 交付

附上样本划分、实际使用的特征及结果表。区分原文指标与本次复算值。

[综述 · 表 1 · p.4，参考文献 102](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/Keda0411/acps)
