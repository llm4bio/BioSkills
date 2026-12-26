---
name: peptide-blast
description: "使用 BLAST 检索短肽的局部同源匹配。适用于上游命令任务。"
---

# BLAST

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 准备标准 FASTA 及本地蛋白库，记录建库时间和过滤设置。
2. 短肽可用 `blastp -task blastp-short -query query.fa -db proteins -outfmt "6 qseqid sseqid pident length qlen evalue bitscore"`，同时报告覆盖度和短序列偶然命中。

## 交付

保留原始编号、比对或检索参数及样品映射，单列无法对应的记录。

[综述 · 正文，参考文献 86](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://blast.ncbi.nlm.nih.gov/)
