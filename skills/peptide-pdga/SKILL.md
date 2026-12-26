---
name: peptide-pdga
description: "使用 PDGA 分析遗传算法的拓扑与 MXFP 距离。适用于软件接口任务。"
---

# PDGA

先核对上游版本、依赖与示例入口。用发行版示例确认返回字段，再映射实际数据。

## 操作

1. 查阅 run_PDGA.py 参数顺序，记录参考分子、topology、种群与随机状态，先用上游样例检查编码。
2. 按代提取 MXFP 距离、重复率与拓扑类别，按规范结构去重并核对距离方向，保留每代来源。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.6，参考文献 84](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/reymond-group/PeptideDesignGA)
