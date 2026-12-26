---
name: peptide-mxfp
description: "使用 MXFP 分析大分子扩展原子对距离。适用于方法复现任务。"
---

# MXFP

从原方法提取参数和数据划分。缺少定义时列出缺口，将替代实现标记为近似。

## 操作

1. 读取 PDGA 使用的 MXFP 定义，区分药效团通道和距离分箱。
2. 固定同一归一化规则，按通道拆分绝对差值，保留总距离和贡献最大的通道。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

[综述 · 正文，参考文献 84](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/reymond-group/PeptideDesignGA)
