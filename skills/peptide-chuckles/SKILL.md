---
name: peptide-chuckles
description: "使用 CHUCKLES 核查 CHUCKLES 单体片段、肽键切分和原子级结构重建。适用于方法复现任务。"
---

# CHUCKLES

从原方法提取参数和数据划分。缺少定义时列出缺口，将替代实现标记为近似。

## 操作

1. 区分 Siani 等人的 CHUCKLES 与具体模型的衍生格式。保存原始片段、掩码及片段顺序，采用该实现的分隔符和主链方向。
2. 对 PepINVENT 数据，从 `data/query_peptide_preparation/` 示例确定连接约定。检查跨片段环号、支链及 N 取代，单个未闭环片段应放回完整图后再解析。
3. 对已填充记录生成片段到原子索引表，核查重建前后异构 SMILES 和端基。对掩码记录只报告可验证的固定区域及空位。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

示例请求：检查一条 PepINVENT 查询中的单体边界和闭环编号。

[综述 · 表 1 · p.4，参考文献 37, 38](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/MolecularAI/PepINVENT)
