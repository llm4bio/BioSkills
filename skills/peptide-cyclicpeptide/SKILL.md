---
name: peptide-cyclicpeptide
description: "使用 Cyclicpeptide 解析环肽单体与额外连接。适用于随附脚本任务。"
---

# Cyclicpeptide

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install cyclicpeptide==1.4.2
python scripts/run.py Ala-Gly-Ser
```

## 操作

1. 选用上游支持的序列语法，保留分支和闭环编号，先用线性对照检查默认边定义。
2. 调用 SequenceTransformer.read_sequence，核对额外边与隐含主链，比较旋转前后的图同构性，单独记录手性。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

[综述 · 表 1 · p.6，参考文献 123](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/dfwlab/cyclicpeptide)
