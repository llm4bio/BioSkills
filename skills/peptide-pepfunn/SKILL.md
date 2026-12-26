---
name: peptide-pepfunn
description: "使用 PepFuNN 分析天然肽电荷及合成和溶解性规则。适用于随附脚本任务。"
---

# PepFuNN

在此 Skill 目录的独立 Python 环境运行。先用示例检查依赖，再换成实际输入。

## 本地示例

```bash
python -m pip install pepfunn==1.0.0
python scripts/run.py AGS
```

## 操作

1. 先核对新版 pepfunn 与旧版 [PepFun2](https://github.com/rochoa85/PepFun2) 的命名空间，脚本接收标准线性肽。
2. 用 Sequence 获取净电荷与触发规则数，注明默认 pH 和经验规则，复杂肽另用上游 BILN 图指纹模块检查连接。

## 交付

按样品 ID 给出数值、单位或分值方向、计算条件与失败原因。保留实验值的原始限定符。

[综述 · 表 1 · p.5，参考文献 19, 131, 132](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/novonordisk-research/pepfunn)
