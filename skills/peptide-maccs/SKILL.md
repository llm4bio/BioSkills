---
name: peptide-maccs
description: "使用 MACCS 计算 MACCS 结构键。适用于随附脚本任务。"
---

# MACCS

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## 操作

1. 使用 RDKit 的 167 位表示，记录保留位及芳香性模型。
2. 比较置位数量和交集，检查大分子结构键饱和导致的相似度偏高。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

[综述 · 正文，参考文献 47](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/rdkit/rdkit)
