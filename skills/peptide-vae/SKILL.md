---
name: peptide-vae
description: "使用 Variational Autoencoder 审核 Dean 与 Walper 的 VAE 生成数据。适用于结果分析任务。"
---

# Variational Autoencoder

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 区分重构与先验采样，取原始条数、去重规则及训练集快照。
2. 分别核算逐序列重构准确率、有效率、唯一率及训练集重叠，列明每项分母。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.4，参考文献 107](https://doi.org/10.1016/j.drudis.2026.104612)
