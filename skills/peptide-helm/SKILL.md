---
name: peptide-helm
description: "使用 HELM 检查 HELM 聚合物、R 基连接和自定义单体库，解析标准肽子集。适用于随附脚本任务。"
---

# HELM

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install rdkit
python scripts/run.py 'PEPTIDE1{A.G.S}$$$$'
```

## 操作

1. 保存 HELM 版本和单体库版本。按聚合物 ID、从 1 开始的局部位置、R 组解析显式连接，区分组信息和注释。命令行用单引号保护美元符。
2. 普通单链可用随附 RDKit 子集检查。复杂构建用 Pistoia HELM Toolkit 加载对应单体定义，检查 R 组是否已被主链使用、跨链边是否匹配、离去基是否正确。
3. 回报原 HELM、字典标识、显式边及解析状态。只在原子图和连接均核对后转 SMILES。子集解析失败时给出未支持的单体或语法。

## 交付

逐条保留输入、输出与转换状态，标出未解析单体、构型或连接。

示例请求：验证 PEPTIDE1{A.G.S}$$$$ 并说明修饰肽的解析边界。

[综述 · 表 1 · p.4，参考文献 39, 40](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/PistoiaHELM)
