---
name: peptide-pepdiffusion
description: "使用 PepDiffusion 复核潜空间扩散结果的可追溯性。适用于结果分析任务。"
---

# PepDiffusion

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 核对 main.py 日志中的 VAE 与 diffusion 权重组合，分开标记潜变量与解码序列。
2. 按批次统计解码失败、重复和训练集重合，核对 combine_mem.py 合并前后的样本总数。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.6，参考文献 134](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/Wangyj2023/PepDiffusion)
