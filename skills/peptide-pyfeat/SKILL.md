---
name: peptide-pyfeat
description: "使用 PyFeat 从 FASTA 生成蛋白序列特征矩阵。适用于上游命令任务。"
---

# PyFeat

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 运行 python main.py --help，明确选择 --sequenceType=Protein，逐行核对 --fasta 与 --label。
2. 按上游 Protein 示例设定 --kTuple 和 --kGap，保存实际启用的特征族，检查短序列的零向量及训练测试列序。

## 交付

返回 ID 对应的矩阵、列或维度定义、预处理设置及缺失记录。

[综述 · 表 1 · p.5，参考文献 67](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/mrzResearchArena/PyFeat)
