---
name: peptide-pepinvent
description: "使用 PepINVENT 检查 CHUCKLES 掩码补全的固定片段与成环约束。适用于软件接口任务。"
---

# PepINVENT

先核对上游版本、依赖与示例入口。用发行版示例确认返回字段，再映射实际数据。

## 操作

1. 对照 data/query_peptide_preparation 和 input_to_sampling.py 的配置样例，保存掩码及固定区域原子映射。
2. 对完成记录重建整图，逐位核对固定片段、D/L 手性及闭环原子，导出不合格原因和唯一结构数。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.7，参考文献 18](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/MolecularAI/PepINVENT)
