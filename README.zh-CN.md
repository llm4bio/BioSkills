# LLM4BioSkills

[English](README.md) · **简体中文** · [浏览全部技能](https://llm4bio.github.io/skills/) · [来源与许可明细](THIRD_PARTY_NOTICES.md)

按研究问题查找生物信息学、蛋白质科学和药物研发相关的智能体技能。网页默认显示 **1,397 条科研记录**，覆盖 16 个研究方向。另可查看来自同批项目的 [501 条通用工具记录](https://llm4bio.github.io/skills/?group=tools)。点击卡片可以查看功能、主要任务、相关用途、来源和许可。

[蛋白结构预测](https://llm4bio.github.io/skills/?tag=fold) · [复合物结构预测](https://llm4bio.github.io/skills/?tag=cofold) · [结构相似性搜索](https://llm4bio.github.io/skills/?tag=search) · [MSA 多序列比对](https://llm4bio.github.io/skills/?tag=msa) · [抗体设计](https://llm4bio.github.io/skills/?tag=ab) · [多肽设计](https://llm4bio.github.io/skills/?tag=pep) · [酶设计](https://llm4bio.github.io/skills/?tag=enz) · [Binder 设计](https://llm4bio.github.io/skills/?tag=bind)

## 按研究场景浏览

[蛋白质与序列](https://llm4bio.github.io/skills/?group=proteins) (76) · [结构生物学](https://llm4bio.github.io/skills/?group=structure) (138) · [蛋白设计](https://llm4bio.github.io/skills/?group=design) (143) · [多肽化学信息学](https://llm4bio.github.io/skills/?group=peptides) (86)

[测序与基因组](https://llm4bio.github.io/skills/?group=genomics) (86) · [遗传与群体进化](https://llm4bio.github.io/skills/?group=genetics) (82) · [转录与表观组](https://llm4bio.github.io/skills/?group=transcriptomics) (63) · [单细胞与空间组](https://llm4bio.github.io/skills/?group=cells) (30)

[蛋白组与代谢组](https://llm4bio.github.io/skills/?group=omics) (34) · [微生物与生态](https://llm4bio.github.io/skills/?group=ecology) (17) · [系统与功能生物学](https://llm4bio.github.io/skills/?group=systems) (81) · [药物发现与药化](https://llm4bio.github.io/skills/?group=discovery) (281)

[分子模拟与计算化学](https://llm4bio.github.io/skills/?group=chemistry) (117) · [疾病与临床转化](https://llm4bio.github.io/skills/?group=clinical) (121) · [成像与神经科学](https://llm4bio.github.io/skills/?group=imaging) (19) · [数据与研究方法](https://llm4bio.github.io/skills/?group=methods) (298)

一条记录可以对应多个场景，各类数量有重叠。选择具体任务时，默认包含辅助用途。勾选“仅主要用途”可缩小范围。例如，“多肽设计”也收录设计结果分析指南。[多肽化学信息学](https://llm4bio.github.io/skills/?group=peptides) 还包括分子表示、性质计算、序列比对等任务。

## 仓库内容

| 位置 | 内容 | 授权与访问 |
| --- | --- | --- |
| [skills/](skills/) | 86 个原创英文多肽指南，其中 16 个附带 Python 脚本 | LLM4Bio 原创部分采用 [MIT](LICENSE) |
| [third_party/](third_party/) | 收录 1,220 份上游条目，包含 1,197 个技能、6 个辅助指南、15 个工作流和 2 份方法文档 | 按项目、子目录及文件核对上游许可 |
| [directory.json](directory.json) | 全站共 1,898 条记录，其中 592 条仅提供索引 | 逐条标注来源和许可 |
| [catalog.json](catalog.json) | 原有 86 个多肽技能的用途、工具和测试范围 | 原创多肽目录 |
| [TEST_RESULTS.md](TEST_RESULTS.md) | 原有多肽技能的本地测试记录 | 仅覆盖这 86 个指南中的指定案例 |

仓库内有 **1,289 份 `SKILL.md`**，其中包括 6 个辅助指南。17 份工作流和方法文档另有文件名。默认科研视图包含 1,382 个技能、13 个工作流和 2 份方法文档。计数以来源条目为单位，同名技能可以有不同实现。

网页使用 [directory.json](directory.json)。`source` 对应 `sources` 中的来源，项目名、提交号和 `path` 指向上游文件。`file` 表示本仓库中的文件位置，缺少该字段表示仅收录索引。`relatedURL` 指向同类公开资源，`related` 标记辅助用途。

## 如何使用第三方技能

在网页选择技能后，先看上游说明、许可证、所需软件和数据。独立技能可以复制整个目录，同时保留脚本、参考资料、版权及许可文件。安装同名技能前请核对来源和目标目录。需要共享代码、模型权重、数据库或在线服务的技能，按上游项目的说明配置环境。下面用本仓库的原创多肽指南演示安装与运行。

## 原创多肽指南

每个技能都有一份英文 `SKILL.md`，说明准备工作、操作步骤、示例和结果解读。

[安装一个技能](#安装一个技能) · [运行第一个示例](#运行第一个示例) · [测试范围](#测试范围) · [多肽指南目录](#多肽指南目录)

## 按问题选择技能

| 想解决的问题 | 从哪里开始 | 重点看什么 |
| --- | --- | --- |
| FASTA 文件能直接用于分析吗？ | [FASTA](skills/peptide-fasta/SKILL.md) | 标识符是否重复，是否有空序列或异常字符 |
| 怎样从序列得到化学结构？ | [HELM](skills/peptide-helm/SKILL.md) 或 [pyPept](skills/peptide-pypept/SKILL.md) | 单体身份、末端修饰和交联位置是否正确 |
| 已有 SMILES，怎样计算分子式和质量？ | [RDKit](skills/peptide-rdkit/SKILL.md) | 精确质量和平均质量分别是多少 |
| 两个立体异构体有多相似？ | [SMILES](skills/peptide-smiles/SKILL.md) 和 [MAP4C](skills/peptide-map4c/SKILL.md) | 手性中心是否标明，指纹能否区分构型 |
| 给定 pH 时多肽带多少电荷？等电点是多少？ | [PepFuNN](skills/peptide-pepfunn/SKILL.md) 和 [pIChemiSt](skills/peptide-pichemist/SKILL.md) | 前者估算指定 pH 下的净电荷，后者估算净电荷为零时的 pH |
| 不同多肽中哪些残基相互对应？ | [全局比对](skills/peptide-alignment/SKILL.md) 或 [PepSeA](skills/peptide-pepsea/SKILL.md) | 比对中的空位，以及比对列对应的原始残基编号 |
| 怎样分析一张多肽描述符表？ | [PCA](skills/peptide-pca/SKILL.md)、[K-means](skills/peptide-kmeans/SKILL.md) 或 [t-SNE](skills/peptide-tsne/SKILL.md) | 分别查看主要变异方向、样本分群或局部近邻 |

## 安装一个技能

以 RDKit 为例。先在终端中克隆仓库，将仓库路径保存在变量中。

```bash
git clone https://github.com/llm4bio/LLM4BioSkills.git
skills_dir="$PWD/LLM4BioSkills"
```

在同一个终端中，切换到你要使用该技能的项目根目录。把整个技能文件夹复制到 `.agents/skills/` 下，这样智能体就能同时读取指南和脚本。

```bash
mkdir -p .agents/skills
cp -R "$skills_dir/skills/peptide-rdkit" .agents/skills/
```

在智能体使用的 Python 环境中执行 `python -m pip install rdkit`。重新加载项目后，可以这样提问。

> 请用 `$peptide-rdkit` 计算 `NCC(=O)O` 的分子式和精确质量，并解释它与平均质量的区别。

## 运行第一个示例

如果只想试跑脚本，完成上面的克隆和路径设置后，就可以在同一终端中执行以下命令。这里以游离甘氨酸的 SMILES `NCC(=O)O` 为输入，在独立的 Python 环境中计算分子性质。

```bash
cd "$skills_dir/skills/peptide-rdkit"
python3 -m venv .venv
.venv/bin/python -m pip install rdkit
.venv/bin/python scripts/run.py 'NCC(=O)O'
```

脚本输出一行 JSON。可以先核对以下三个字段。

| 输出字段 | 甘氨酸示例 | 如何理解 |
| --- | --- | --- |
| `formula` | `C2H5NO2` | 分子中各元素的原子数 |
| `exact_mass_Da` | 约 75.03203 Da | 按特定同位素的质量计算，本例为单同位素质量 |
| `average_mass_Da` | 约 75.067 Da | 按天然同位素丰度加权计算的平均质量 |

这两个质量值对应中性甘氨酸。质谱图的横轴表示离子的质荷比（`m/z`），对照谱图前需要确认离子形式、加合物和电荷数。

## 测试范围

[本地测试记录](TEST_RESULTS.md) 列出了这 86 个多肽技能各自的输入、预期结果、实测结果和检查范围。表中的四类标记说明每个例子实际运行到了哪一步。

| 标记 | 技能数 | 实际检查内容 |
| --- | ---: | --- |
| `Script` | 16 | 运行仓库随附的 Python 脚本并核对输出 |
| `Upstream` | 3 | 在本地运行 BILN-converter、pIChemiSt 和 MHFP |
| `Library` | 1 | 使用 PyHMMER 构建模型，测试范围仅限 Python 库 |
| `Partial` | 66 | 用小样本检查单个计算步骤、输入格式或结果解读 |

完整模型推理、需授权的平台和实时在线预测服务尚未经过端到端验证。

## 多肽指南目录

[多肽表示与格式转换](#多肽表示与格式转换)（11） · [分子指纹与相似性](#分子指纹与相似性)（13） · [机器学习与模型评估](#机器学习与模型评估)（13） · [理化性质与可开发性](#理化性质与可开发性)（14）

[多肽设计结果分析](#多肽设计结果分析)（15） · [特征提取与向量表示](#特征提取与向量表示)（10） · [序列比对与构效关系](#序列比对与构效关系)（7） · [参考数据库与数据集](#参考数据库与数据集)（3）

目录依据 [Erckes 等发表于 *Drug Discovery Today* 的综述（2026）](https://doi.org/10.1016/j.drudis.2026.104612) 整理。综述表 1 的 66 条记录中，天然产物指纹计算出现两次，去重后为 65 项。另有 21 项来自正文。CamSol 与 CamSol-PTM 合并为一项，ProtT5 的不同版本也合并为一项。

需要按名称、类别或测试范围筛选时，可以读取 [catalog.json](catalog.json)。目录结构参考了 [AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills) 和 [AcademicForge](https://github.com/HughYau/AcademicForge)。

## 多肽表示与格式转换

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [SMILES](skills/peptide-smiles/SKILL.md) | 规范化多肽 SMILES，检查手性中心和立体化学标记 | 本地脚本 | 表 1，第 4 页 |
| [SELFIES](skills/peptide-selfies/SKILL.md) | 在 SMILES 与 SELFIES 之间往返转换，核对分子图是否一致 | 本地脚本 | 表 1，第 4 页 |
| [FASTA](skills/peptide-fasta/SKILL.md) | 检查天然多肽序列的字符、空记录和重复标识符 | 本地脚本 | 表 1，第 4 页 |
| [PLN](skills/peptide-pln/SKILL.md) | 解析 Protein Line Notation 中的单体、末端和成环标记 | 方法指南 | 表 1，第 4 页 |
| [CHUCKLES](skills/peptide-chuckles/SKILL.md) | 核对 CHUCKLES 片段边界，重建完整分子 | 方法指南 | 表 1，第 4 页 |
| [HELM](skills/peptide-helm/SKILL.md) | 检查 HELM 表示，将由标准残基组成的单条肽链转换为 SMILES | 本地脚本 | 表 1，第 4 页 |
| [BILN](skills/peptide-biln/SKILL.md) | 使用 BILN-converter 在 BILN 与 HELM 之间双向转换 | 上游命令行工具 | 表 1，第 4 页 |
| [PICKAPEP](skills/peptide-pickapep/SKILL.md) | 查看修饰肽或环肽的化学结构 | 桌面或网页界面 | 表 1，第 5 页 |
| [pyPept](skills/peptide-pypept/SKILL.md) | 从 BILN 生成保留立体化学信息的 SMILES | 本地脚本 | 表 1，第 5 页 |
| [NextMove Sugar & Splice](skills/peptide-sugar-splice/SKILL.md) | 核对 HELM、PLN 与原子级结构之间的转换结果 | 授权平台 | 表 1，第 5 页 |
| [Cyclicpeptide](skills/peptide-cyclicpeptide/SKILL.md) | 读取环肽中的单体及主链以外的连接 | 本地脚本 | 表 1，第 6 页 |

## 分子指纹与相似性

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [MAP4](skills/peptide-map4/SKILL.md) | 比较多肽结构的 MAP4 MinHash 签名 | 上游命令行工具 | 表 1，第 4 页 |
| [MAP4C](skills/peptide-map4c/SKILL.md) | 用包含手性信息的 MAP 指纹比较多肽立体异构体 | 本地脚本 | 表 1，第 4 页 |
| [MCFP](skills/peptide-mcfp/SKILL.md) | 对照 NORINE 记录核查单体组成指纹 | 方法指南 | 表 1，第 4 页 |
| [MSFP](skills/peptide-msfp/SKILL.md) | 检查单体指纹能否反映分支、连接类型和成环等拓扑特征 | 方法指南 | 表 1，第 4 页 |
| [NP Fingerprint calculation](skills/peptide-np-fingerprints/SKILL.md) | 在同一批多肽上比较不同天然产物指纹的表现 | 上游命令行工具 | 表 1，第 4–5 页 |
| [Iktos PepTools](skills/peptide-iktos/SKILL.md) | 比较 Iktos PepTools 中不同层级的多肽图指纹 | 授权平台 | 表 1，第 7 页 |
| [MACCS](skills/peptide-maccs/SKILL.md) | 比较两条多肽的 MACCS 子结构特征 | 本地脚本 | 正文，第 9 页 |
| [PubChem Fingerprint](skills/peptide-pubchem-fp/SKILL.md) | 解读 PubChem 的 881 位结构指纹 | 方法指南 | 正文，第 9 页 |
| [2DP](skills/peptide-2dp/SKILL.md) | 比较药效团特征之间的拓扑距离 | 方法指南 | 正文，第 9 页 |
| [Atom Pair](skills/peptide-atom-pair/SKILL.md) | 计算两个多肽结构的原子对指纹 | 本地脚本 | 正文，第 9 页 |
| [ECFP / Morgan](skills/peptide-ecfp/SKILL.md) | 比较两条多肽的 Morgan 指纹，并考虑手性 | 本地脚本 | 正文，第 9–10 页 |
| [MHFP（综述中写作 MHPF）](skills/peptide-mhfp/SKILL.md) | 比较基于 MinHash 的分子指纹 | 方法指南 | 正文，第 9 页 |
| [MXFP](skills/peptide-mxfp/SKILL.md) | 解读大分子扩展原子对指纹之间的距离 | 方法指南 | 正文，第 14 页 |

## 机器学习与模型评估

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [AntiBP2](skills/peptide-antibp2/SKILL.md) | 复核已发表的 AntiBP2 支持向量机分类结果 | 结果复核 | 表 1，第 4 页 |
| [Random Forest](skills/peptide-avp-rf/SKILL.md) | 复核随机森林对抗病毒肽的分类评测 | 结果复核 | 表 1，第 4 页 |
| [XGBoost](skills/peptide-ahp-xgb/SKILL.md) | 查看 XGBoost 对食源性降压肽的评估方法 | 方法指南 | 表 1，第 4 页 |
| [k-NN](skills/peptide-dengue-knn/SKILL.md) | 复核登革热相关肽研究中 k 近邻与随机森林的对比结果 | 结果复核 | 表 1，第 4 页 |
| [Naïve Bayes](skills/peptide-tox-nb/SKILL.md) | 复核朴素贝叶斯模型对多肽毒性的评估结果 | 结果复核 | 表 1，第 4 页 |
| [长短期记忆网络（LSTM）](skills/peptide-lstm/SKILL.md) | 区分抗菌肽和降压肽两项 LSTM 评测的任务与指标 | 结果复核 | 表 1，第 4 页 |
| [K-means 聚类](skills/peptide-kmeans/SKILL.md) | 按描述符对多肽聚类，从每一类中选出最接近聚类中心的实际样本 | 本地脚本 | 表 1，第 4 页 |
| [t-SNE 降维](skills/peptide-tsne/SKILL.md) | 把高维描述符投影到二维平面，观察哪些多肽互为近邻 | 本地脚本 | 表 1，第 4 页 |
| [UniDL4BioPep](skills/peptide-unidl4biopep/SKILL.md) | 核对 ESM-2 特征与 UniDL4BioPep 卷积网络的输入是否匹配 | 模型 | 表 1，第 5 页 |
| [AutoPeptideML](skills/peptide-autopeptideml/SKILL.md) | 复核自定义多肽分类任务的数据划分和评估流程 | 上游工作流 | 表 1，第 5 页 |
| [Pu-Peptides](skills/peptide-pu-peptides/SKILL.md) | 评估仅有正例和未标注样本时的多肽分类结果 | 方法指南 | 表 1，第 5 页 |
| [PepCNN / Pep-CNN](skills/peptide-pepcnn/SKILL.md) | 辨别 PepCNN 代码库的残基级预测与 Pep-CNN 论文的整肽分类任务 | 结果复核 | 表 1，第 5 页 |
| [PCA](skills/peptide-pca/SKILL.md) | 将多肽描述符降至前两个主成分，查看各自解释的方差比例 | 本地脚本 | 正文，第 12 页 |

## 理化性质与可开发性

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [BBPpred](skills/peptide-bbppred/SKILL.md) | 解读多肽能否穿过血脑屏障的分类结果 | 在线服务 | 表 1，第 4 页 |
| [RDKit](skills/peptide-rdkit/SKILL.md) | 计算分子式、精确质量、平均质量、拓扑极性表面积和氢键供受体数 | 本地脚本 | 表 1，第 5 页 |
| [PepFuNN](skills/peptide-pepfunn/SKILL.md) | 计算天然多肽的净电荷，统计违反溶解性和合成经验规则的次数 | 本地脚本 | 表 1，第 5 页 |
| [StaPep](skills/peptide-stapep/SKILL.md) | 核对订书肽的侧链桥连位置和拓扑，检查通透性分析的输入 | 上游工作流 | 表 1，第 5 页 |
| [PeptideCLM](skills/peptide-peptideclm/SKILL.md) | 核查 PeptideCLM 对环肽通透性的预测 | 模型 | 表 1，第 5 页 |
| [PepMNet](skills/peptide-pepmnet/SKILL.md) | 复核 PepMNet 对色谱保留行为的预测 | 模型 | 表 1，第 5 页 |
| [MahLooL](skills/peptide-mahlool/SKILL.md) | 读取短肽的溶解性评分 | 在线服务 | 表 1，第 6 页 |
| [HAPPENN](skills/peptide-happenn/SKILL.md) | 解读 HAPPENN 的溶血性评分 | 在线服务 | 表 1，第 6 页 |
| [PeptideBERT](skills/peptide-peptidebert/SKILL.md) | 分别查看溶血性、溶解性或抗非特异性吸附的预测分数 | 模型 | 表 1，第 6 页 |
| [CamSol / CamSol-PTM](skills/peptide-camsol/SKILL.md) | 比较不同 pH 或修饰条件下的溶解性曲线 | 在线服务 | 表 1，第 6 页 |
| [Pep-Calc.com](skills/peptide-pep-calc/SKILL.md) | 为多肽和类肽的质谱峰匹配可能的离子形式 | 在线服务 | 表 1，第 6 页 |
| [pIChemiSt](skills/peptide-pichemist/SKILL.md) | 根据可电离基团估算多肽的等电点 | 上游命令行工具 | 表 1，第 6 页 |
| [PepSySco](skills/peptide-pepsysco/SKILL.md) | 对照已完成的合成记录，解读多肽合成成功与否的预测 | 在线服务 | 表 1，第 6 页 |
| [ToxinPred 3.0](skills/peptide-toxinpred3/SKILL.md) | 核对毒性分类标签，统计有预测结果的样本比例 | 上游命令行工具 | 表 1，第 6 页 |

## 多肽设计结果分析

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [变分自编码器（VAE）](skills/peptide-vae/SKILL.md) | 核查多肽变分自编码器的输出表 | 结果复核 | 表 1，第 4 页 |
| [ProT-Diff](skills/peptide-prot-diff/SKILL.md) | 核对 ProT-Diff 各阶段的样本数，追踪样本来源 | 结果复核 | 表 1，第 4 页 |
| [GANDALF](skills/peptide-gandalf/SKILL.md) | 复核 GANDALF 生成肿瘤靶向肽的记录 | 结果复核 | 表 1，第 6 页 |
| [PandoraGAN](skills/peptide-pandoragan/SKILL.md) | 衡量已有 PandoraGAN 输出的序列多样性 | 结果复核 | 表 1，第 6 页 |
| [PepDiffusion](skills/peptide-pepdiffusion/SKILL.md) | 追踪潜空间中的记录与解码后序列的对应关系 | 结果复核 | 表 1，第 6 页 |
| [目标导向的序列优化 / MomdTDSRL](skills/peptide-momdtdsrl/SKILL.md) | 核查以特定目标优化多肽序列时的奖励变化记录 | 结果复核 | 表 1，第 6 页 |
| [PDGA](skills/peptide-pdga/SKILL.md) | 核查多肽遗传算法结果中的拓扑结构和距离指标 | 上游工作流 | 表 1，第 6 页 |
| [LSTM_Pep](skills/peptide-lstm-pep/SKILL.md) | 按迭代轮次追踪样本标识 | 结果复核 | 表 1，第 6 页 |
| [Peptide-GPT](skills/peptide-peptide-gpt/SKILL.md) | 核对生成结果与条件标签的对应关系 | 结果复核 | 表 1，第 6 页 |
| [HELM-GPT](skills/peptide-helm-gpt/SKILL.md) | 检查生成的 HELM 表达式是否完整，统计有评分的样本比例 | 结果复核 | 表 1，第 6 页 |
| [PepINVENT](skills/peptide-pepinvent/SKILL.md) | 核查补全后的多肽是否保留固定片段及预期的闭环连接 | 上游工作流 | 表 1，第 7 页 |
| [PepTune](skills/peptide-peptune/SKILL.md) | 核对多目标评估中各项指标的结果 | 结果复核 | 表 1，第 7 页 |
| [Menten Platform](skills/peptide-menten/SKILL.md) | 查看平台导出的大环分子设计结果 | 授权平台 | 表 1，第 7 页 |
| [ProteinStudio (ProteinQure)](skills/peptide-proteinstudio/SKILL.md) | 复核含非标准氨基酸的多肽模拟结果 | 授权平台 | 表 1，第 7 页 |
| [REINVENT](skills/peptide-reinvent/SKILL.md) | 比较 REINVENT 与 PepINVENT 的运行记录，追踪结果差异 | 结果复核 | 正文，第 14 页 |

## 特征提取与向量表示

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [ProFET](skills/peptide-profet/SKILL.md) | 检查 ProFET 从短肽序列计算的特征 | 上游工作流 | 表 1，第 5 页 |
| [PyFeat](skills/peptide-pyfeat/SKILL.md) | 从 FASTA 文件中提取蛋白质特征 | 上游命令行工具 | 表 1，第 5 页 |
| [PDAUG](skills/peptide-pdaug/SKILL.md) | 查看 Galaxy 中 PDAUG 计算多肽描述符的流程 | 桌面或网页界面 | 表 1，第 5 页 |
| [PepLand](skills/peptide-pepland/SKILL.md) | 提取非标准多肽的异构图嵌入向量 | 模型 | 表 1，第 5 页 |
| [ESM / ESM-2](skills/peptide-esm/SKILL.md) | 用 ESM 或 ESM-2 提取逐残基特征 | 模型 | 正文，第 11 页 |
| [ProtBERT](skills/peptide-protbert/SKILL.md) | 准备 ProtBERT 输入，核对每个残基对应的嵌入向量 | 模型 | 正文，第 11 页 |
| [ProtT5 / Prot-T5-XL](skills/peptide-prott5/SKILL.md) | 提取 ProtT5 编码器生成的序列表示 | 模型 | 正文，第 11 页 |
| [MoLFormer](skills/peptide-molformer/SKILL.md) | 检查 MoLFormer 为多肽 SMILES 生成的向量表示 | 模型 | 正文，第 11 页 |
| [ChemBERTa](skills/peptide-chemberta/SKILL.md) | 核对 ChemBERTa 分词后的长度，检查多肽 SMILES 是否被截断 | 模型 | 正文，第 11 页 |
| [FEGS](skills/peptide-fegs/SKILL.md) | 核对从蛋白质或多肽序列计算的 FEGS 数值特征 | 方法指南 | 正文，第 10 页 |

## 序列比对与构效关系

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [PepSeA](skills/peptide-pepsea/SKILL.md) | 比对用 HELM 表示的修饰肽序列 | 上游工作流 | 表 1，第 6 页 |
| [Lead Discovery Premium](skills/peptide-lead-discovery/SKILL.md) | 关联多肽序列及其化学结构 | 授权平台 | 表 1，第 6 页 |
| [LiveDesign](skills/peptide-livedesign/SKILL.md) | 在 LiveDesign 中比较大环分子 | 授权平台 | 表 1，第 6 页 |
| [Datagrok](skills/peptide-datagrok/SKILL.md) | 将序列比对中的位置与活性数据关联 | 授权平台 | 表 1，第 6 页 |
| [BLAST](skills/peptide-blast/SKILL.md) | 查找与短肽查询序列局部匹配的片段 | 上游命令行工具 | 正文，第 11 页 |
| [Needleman–Wunsch / Levenshtein](skills/peptide-alignment/SKILL.md) | 进行全局序列比对，计算 Levenshtein 编辑距离 | 本地脚本 | 正文，第 11 页 |
| [Profile HMM](skills/peptide-hmm/SKILL.md) | 从多肽的多序列比对结果构建隐马尔可夫模型（Profile HMM） | 上游命令行工具 | 正文，第 11 页 |

## 参考数据库与数据集

| 技能 | 可以用来做什么 | 使用方式 | 综述出处 |
| --- | --- | --- | --- |
| [NORINE](skills/peptide-norine/SKILL.md) | 查询非核糖体肽的结构和单体记录 | 数据库 | 正文，第 10 页 |
| [UniRef](skills/peptide-uniref/SKILL.md) | 核查序列所属的 UniRef 聚类及其来源 | 数据库 | 正文，第 11 页 |
| [BFD](skills/peptide-bfd/SKILL.md) | 追溯用于蛋白质模型预训练的 BFD 数据来源 | 数据库 | 正文，第 11 页 |

## 许可与再分发

LLM4Bio 的原创指南、脚本、分类体系和目录原创部分采用 [MIT 许可证](LICENSE)。在复制或分发其全部或实质性部分时，须保留版权声明与许可声明。

第三方文件、说明文字和改编内容适用各自的上游条款。再分发时需保留对应许可证、署名及声明。以 NVIDIA 为例，文档可按 CC BY 4.0 使用，代码默认采用 Apache-2.0，部分导入的辅助代码采用 BSD-3-Clause。VenusFactory2 的项目许可含非商业限制。部分条目使用专有条款，部分未找到明确授权。目录收录本身不授予额外权利。软件包、数据、模型权重、商标及在线服务可能另有许可、费用或账号要求。

[第三方声明](THIRD_PARTY_NOTICES.md) 按来源列出具体版本、收录数量、许可证和例外情况。
