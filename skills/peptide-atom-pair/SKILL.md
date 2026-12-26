---
name: peptide-atom-pair
description: "使用 Atom Pair 计算原子对指纹。适用于随附脚本任务。"
---

# Atom Pair

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## 操作

1. 指定拓扑距离、手性与位长，确保两个输入的组分处理一致。
2. 用相同发生器编码并报告按位相似度，核查长程距离上限与哈希碰撞。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

[综述 · 正文，参考文献 53](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/rdkit/rdkit)
