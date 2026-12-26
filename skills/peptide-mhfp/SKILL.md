---
name: peptide-mhfp
description: "使用 MHFP (文中 MHPF) 计算 MinHash 分子指纹。适用于方法复现任务。"
---

# MHFP (文中 MHPF)

从原方法提取参数和数据划分。缺少定义时列出缺口，将替代实现标记为近似。

## 操作

1. 核实实现采用的子结构片段、最小半径及环选项，区分文中拼写与软件名。
2. 用 MHFPEncoder 生成同种子同维度签名，统计逐位置相等比例，检查同图自相似性。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

[综述 · 正文 p.10](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/reymond-group/mhfp)
