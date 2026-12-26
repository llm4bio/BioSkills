---
name: peptide-hmm
description: "使用 Profile HMM 由多序列比对建立家族 profile。适用于上游命令任务。"
---

# Profile HMM

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 检查 Stockholm 输入中的缺口及重复权重，使用 hmmbuild family.hmm aligned.sto。
2. 执行 hmmsearch --tblout hits.tsv family.hmm query.fa，核对命中区间、覆盖率及偏倚修正。

## 交付

保留原始编号、比对或检索参数及样品映射，单列无法对应的记录。

[综述 · 正文，参考文献 87](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://hmmer.org/)
