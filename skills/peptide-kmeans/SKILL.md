---
name: peptide-kmeans
description: "使用 K-means clustering 按连续描述符聚类肽家族。适用于随附脚本任务。"
---

# K-means clustering

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

准备 features.csv，首行为表头，第一列是唯一 ID，后面至少两列有限数值，至少三行样本。末尾参数如有，代表簇数。

```bash
python -m pip install numpy scikit-learn
python scripts/run.py features.csv 2
```

## 操作

1. 准备有限数值矩阵，剔除 ID 和实验标签，核对各列量纲。
2. 标准化后多次初始化，检查不同随机种子下的成员稳定性，返回簇大小及距中心最近的真实样本。

## 交付

附上样本划分、实际使用的特征及结果表。区分原文指标与本次复算值。

[综述 · 表 1 · p.4，参考文献 101](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html)
