---
name: peptide-pandoragan
description: "使用 PandoraGAN 检查抗病毒肽 GAN 的多样性报告。适用于结果分析任务。"
---

# PandoraGAN

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 读取已有样本和训练数据，区分原始生成集与筛选后集合。
2. 按长度报告唯一序列数、训练集交集及高频重复占比，检查生成模式塌缩。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.6，参考文献 109](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/thoughtworks/antiviral-peptide-predictions-using-gan)
