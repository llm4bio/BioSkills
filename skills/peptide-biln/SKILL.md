---
name: peptide-biln
description: "使用 BILN 使用 BILN-converter 双向转换 HELM 与 Boehringer Ingelheim Line Notation。适用于上游命令任务。"
---

# BILN

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 保留链分隔符、带括号的连接编号及附着点。逐字核对词典中的大小写和方括号内的单体名。
2. 在上游目录运行 `python BILN.py --biln A-G-S`，反向用 `python BILN.py --helm 'PEPTIDE1{A.G.S}$$$$'`。批量依照仓库样例使用 `--table_biln` 或 `--table_helm`，保存行号。
3. 按单体顺序、端基和成对连接核对回转结果。编号可被重排，比较实际边。未映射单体单列并保留原串。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

示例请求：把 A-G-S 从 BILN 转成 HELM 后复核。

[综述 · 表 1 · p.4，参考文献 43](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/rochoa85/BILN-converter)
