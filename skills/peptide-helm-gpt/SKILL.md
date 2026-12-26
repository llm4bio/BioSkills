---
name: peptide-helm-gpt
description: "使用 HELM-GPT 验证生成的 HELM 语法和属性记录。适用于结果分析任务。"
---

# HELM-GPT

使用论文附表、用户提供的预测表或已有运行记录。只有汇总值时限定在可复算的统计量，并列出缺失字段。

## 操作

1. 根据 generate.py 输出检查单体词表、长度截断及显式连接端点。
2. 将 HELM 解析成功、原子图重建成功及有评分的数量分列，分开核对 KRAS 与通透性评分单位。

## 交付

保存每批来源、有效条数和去重依据。模型评分与实验结果分别标注。

[综述 · 表 1 · p.6，参考文献 41](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/charlesxu90/helm-gpt)
