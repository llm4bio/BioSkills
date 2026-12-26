---
name: peptide-rdkit
description: "使用 RDKit 计算肽的分子式、精确质量、TPSA 和氢键计数。适用于随附脚本任务。"
---

# RDKit

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)O'
```

## 操作

1. 输入带立体信息的 SMILES，确认是否包含盐、封端、闭环键及显式电荷。
2. 以完整分子计算描述符，对照分子式核查失水数，分别列出单同位素质量与平均分子量。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.5，参考文献 30](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/rdkit/rdkit)
