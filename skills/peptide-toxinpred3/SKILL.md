---
name: peptide-toxinpred3
description: "使用 ToxinPred 3.0 整理肽毒性分类和适用范围。适用于上游命令任务。"
---

# ToxinPred 3.0

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 用 pip install toxinpred3 安装后执行 toxinpred3 -h，按示例 peptide.fa 检查输入和本机可用模型。
2. 保留模型模式、阈值、原始分类和异常输入。单独呈现实验毒性终点，核对分数和标签方向。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.6，参考文献 21](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/raghavagps/toxinpred3)
