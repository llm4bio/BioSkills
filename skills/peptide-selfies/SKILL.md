---
name: peptide-selfies
description: "使用 SELFIES 在 SELFIES 与 SMILES 之间转换并核验肽结构往返一致性。适用于随附脚本任务。"
---

# SELFIES

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit selfies
python scripts/run.py smiles 'NCC(=O)N[C@@H](C)C(=O)O'
```

## 操作

1. 确认输入方向及 SELFIES 版本和 semantic constraints。保留括号 token 边界，避免字符截断。
2. 用 `selfies.encoder` 或 `selfies.decoder` 转换，再把输出反向转换。将两次解析的分子以同一 RDKit 设置输出为带手性的规范串。
3. 输出两种表示和回转检查。编码器报错、组分丢失或立体变化时保留原记录并说明差异。图合法性与肽键拓扑分开验证。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

示例请求：把甘氨酰丙氨酸的 SMILES 转成 SELFIES 并校验。

[综述 · 表 1 · p.4，参考文献 31](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/the-matter-lab/selfies)
