---
name: peptide-pepmnet
description: "使用 PepMNet 核查双层图网络的色谱保留时间预测。适用于模型与权重任务。"
---

# PepMNet

从项目文档核对依赖、检查点、分词器或图处理版本及推理样例。缺少配套权重时报告缺项，保留可验证的输入检查。

## 操作

1. 按 environment.yml 创建环境，检查 rt_tester.py 中的权重及数据位置，按原子与残基映射核对图。
2. 按色谱方法和梯度分组输出预测、观测及残差，记录时间单位。amp_tester.py 属于另一分类终点。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.5，参考文献 117](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/danielgarzonotero/PepMNet)
