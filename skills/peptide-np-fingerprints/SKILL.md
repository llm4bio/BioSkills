---
name: peptide-np-fingerprints
description: "使用 NP Fingerprint calculation 复核天然产物及肽库的多指纹相似性基准。适用于上游命令任务。"
---

# NP Fingerprint calculation

从上游发行版或源码环境运行，先核对帮助信息、输入路径和输出位置。在独立工作目录保留命令和错误日志。

## 操作

1. 在上游 `environment.yml` 环境中核对 `cleanup_script.py` 对 COCONUT 的标准化逻辑。对自己的肽库复制配置，先检查盐、手性及大分子过滤造成的样本损失。
2. 从 `python3 fp_script.py --FP_type rdkit` 对应的输入和输出路径开始，为每种指纹使用同一 ID 集。按 `sim_search_script.py` 的样本数约束设置相同查询批次和随机种子。
3. 报告每种指纹的成功分母、相似度分布、近邻重叠与并列情况，记录编码及度量。排除查询自身，避免将天然产物基准的结论直接外推到肽。

## 交付

记录表示版本、参数、输入 ID 及可比较范围。保留失败记录和分母。

示例请求：比较两个指纹在同一批肽近邻检索中的差异。

[综述 · 表 1 · pp.4–5，参考文献 49](https://doi.org/10.1016/j.drudis.2026.104612) · [工具或方法来源](https://github.com/dahvida/NP_Fingerprints)
