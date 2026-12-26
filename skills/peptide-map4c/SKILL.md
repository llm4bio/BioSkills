---
name: peptide-map4c
description: "使用 MAP4C 用 mapchiral 的手性感知 MAP 指纹比较立体异构肽。适用于随附脚本任务。"
---

# MAP4C

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit mapchiral
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## 操作

1. 以异构 SMILES 提供两分子，核对所有待比较手性中心和双键 E/Z。文献写 MAP4C，上游称 MAPC 或 mapchiral。
2. 用相同的 `max_radius=2`、`n_permutations=2048` 和默认种子编码两者。先测自相似性，再用 `jaccard_similarity` 计算签名匹配。
3. 报告设置、相似度、未指定中心及结构差异。近似签名碰撞时以带手性的原图复核，避免用相似度判定结构同一性。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

示例请求：比较一对只改变丙氨酸手性的二肽。

[综述 · 表 1 · p.4，参考文献 56](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/reymond-group/mapchiral)
