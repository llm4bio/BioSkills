---
name: peptide-smiles
description: "使用 SMILES 规范化肽的原子级表示，追踪手性、同位素及盐形式。适用于随附脚本任务。"
---

# SMILES

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## 操作

1. 读取完整异构 SMILES，保留原始行、组分、形式电荷、同位素以及原子映射。点号可能引入对离子，先确认比较的是制剂还是母体。
2. 用同一 RDKit 版本解析并重新输出 canonical isomeric SMILES。对含映射号的反应物，单独保存原子映射后再做去映射比较。CXSMILES 或增强立体组须保留原文件，随附脚本仅接收普通 SMILES。
3. 输出原串、规范串、组分数和未指派中心。字符串不同再核对质子化、互变异构和手性。两条未指派构型的图一致只能说明已编码信息一致。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

示例请求：比较两条 SMILES 是否表示同一立体异构体。

[综述 · 表 1 · p.4，参考文献 26](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://www.rdkit.org/docs/GettingStartedInPython.html)
