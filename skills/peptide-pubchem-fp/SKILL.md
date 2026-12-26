---
name: peptide-pubchem-fp
description: "使用 PubChem Fingerprint 读取 PubChem 结构键。适用于方法复现任务。"
---

# PubChem Fingerprint

从原方法提取参数和数据划分。缺少定义时列出缺口，将替代实现标记为近似。

## 操作

1. 核对 CID 与立体化学后获取 Fingerprint2D，按 Base64 解码并读取前四字节大端长度。
2. 确认 881 位有效载荷，去掉末尾填充位，再按位比较并记录 CID 和获取日期。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

[综述 · 正文，参考文献 48](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://pubchem.ncbi.nlm.nih.gov/)
