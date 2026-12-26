---
name: peptide-momdtdsrl
description: "使用 Goal directed sequence optimization / MomdTDSRL 检查目标导向强化学习的奖励记录。适用于结果分析任务。"
---

# Goal directed sequence optimization / MomdTDSRL

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 按论文 bbae444 还原目标名称、方向与归一化约定，导入已有训练日志。
2. 对齐迭代轮次与独立运行，分别绘制分项和总奖励，报告缺失项、有效率及多样性变化。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.6，参考文献 111](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/p1acemker/MomdTDSRL)
