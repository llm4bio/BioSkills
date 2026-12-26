---
name: peptide-map4
description: "使用 MAP4 计算 MAP4 MinHashed atom-pair 指纹并比较肽分子。适用于上游命令任务。"
---

# MAP4

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 准备已解析的 SMILES 及独立的 ID 表。先确认版本是原始 MinHash 签名还是折叠位向量，固定半径、维度、哈希实现与种子。
2. 使用上游 v1.0 的 `environment.yml` 和 `test.py` 确认示例，再在该源码目录运行 `python map4.py -i peptides.smi -o fingerprints`。记录过滤行，先用同分子的两种写法检测一致性。
3. 对同配置的 MinHash 签名统计相同下标取值相等的比例。折叠位向量另用位集 Tanimoto。需要区分异构体时对照手性感知的 MAP4C。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

示例请求：核对两批 MAP4 签名的维度和可比性。

[综述 · 表 1 · p.4，参考文献 58](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/reymond-group/map4)
