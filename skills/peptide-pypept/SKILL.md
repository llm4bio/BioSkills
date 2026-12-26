---
name: peptide-pypept
description: "使用 pyPept 把 BILN 转成原子图和异构 SMILES。适用于随附脚本任务。"
---

# pyPept

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

脚本在当前进程关闭 pandas 的字符串类型推断，兼容 pyPept 1.0.0 读取单体库。

```bash
python -m pip install pyPept==1.0.0 pandas rdkit
python scripts/run.py A-G-S
```

## 操作

1. 按上游单体库核对缩写与 R 组，先运行 A-G-S 作为线性对照。
2. 用 Sequence 解析后构建 Molecule，核对输出中的手性及连接数，三维需求再用上游构象模块并标记模型来源。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

[综述 · 表 1 · p.5，参考文献 44](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/Boehringer-Ingelheim/pyPept)
