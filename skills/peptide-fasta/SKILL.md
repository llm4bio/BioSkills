---
name: peptide-fasta
description: "使用 FASTA 检查天然肽 FASTA 的记录边界、重复编号和异常残基。适用于随附脚本任务。"
---

# FASTA

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

准备 library.fasta，例如两行 `>sample` 和 `AGS`。

```bash
python scripts/run.py library.fasta
```

## 操作

1. 按标题行首个空白前的 token 取 ID，合并跨行序列，保留原始大小写。明确样品是未修饰线性天然肽后，才按标准 20 种大写字母检查。
2. 将空记录、重名、星号、缺口、低置信代码以及可能表示 D 型的小写字母逐条定位。多个 ID 共用序列时保留各自测定信息。
3. 输出 ID、长度、原序列、异常及同序列 ID。若有封端、桥联或非天然单体，保留单独结构字段并转到 HELM 或 BILN。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

示例请求：检查 library.fasta 并保留重复序列的不同编号。

[综述 · 表 1 · p.4，参考文献 33](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://biopython.org/docs/latest/api/Bio.SeqIO.FastaIO.html)
