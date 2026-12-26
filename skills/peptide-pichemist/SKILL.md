---
name: peptide-pichemist
description: "使用 pIChemiSt 预测修饰肽等电点并核对 pKa 来源。适用于上游命令任务。"
---

# pIChemiSt

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 安装上游 pIChemiSt 后先用 pichemist -h 核对版本。示例运行 `pichemist -if fasta_stdin -i AGS --method pkamatcher`。
2. 修饰肽切换为 smiles_stdin，检查端基电离设置和片段 pKa 来源，利用 --plot_ph_q_curve 检查净电荷过零区间。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.6，参考文献 27](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/AstraZeneca/peptide-tools)
