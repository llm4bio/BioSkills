---
name: peptide-ecfp
description: "使用 ECFP / Morgan 比较手性感知 Morgan 位指纹。适用于随附脚本任务。"
---

# ECFP / Morgan

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## 操作

1. 以半径 2、2048 位为默认，明确 ECFP4 的 4 指直径。
2. 用同一发生器分别编码两分子，检查立体中心和局部结构差异，比较 Tanimoto 与 Dice。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

[综述 · 正文，参考文献 54, 55](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/rdkit/rdkit)
