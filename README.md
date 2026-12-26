# PeptideSkills

面向多肽化学信息学的 85 个独立 Agent Skills。按任务选择下方目录，点击工具名查看中文步骤、输入要求和核验方法。

## 快速使用

在仓库根目录按需复制完整的 Skill 文件夹到项目。以下示例安装 RDKit 描述符工具。

```bash
mkdir -p .agents/skills
cp -R skills/peptide-rdkit .agents/skills/
```

在支持项目 Skills 的客户端重新加载项目，输入「用 $peptide-rdkit 计算 NCC(=O)O 的分子式和精确质量」。也可以直接执行脚本。

```bash
cd skills/peptide-rdkit
python3 -m venv .venv
.venv/bin/python -m pip install rdkit
.venv/bin/python scripts/run.py 'NCC(=O)O'
```

甘氨酸对照应得到 C2H5NO2 和约 75.03203 Da。批量选取工具可读取 [JSON 索引](catalog.json)。

## 组合示例

- **修饰肽结构**　BILN → pyPept → SMILES → RDKit。按单体字典复核连接、端基和立体化学后再计算质量。
- **异构体检索**　用 SMILES 保存原图，分别用 MACCS、Morgan 和 MAP4C 比较同一对立体异构体。指纹满分仍需核对原子图。
- **构效关系**　用 PepSeA 对齐 HELM，导出原始位置映射到 Datagrok。按实验和单位分组，保留大于号、小于号和缺失值。

## 覆盖与验证

依据 [Erckes 等，Drug Discovery Today (2026)，104612](https://doi.org/10.1016/j.drudis.2026.104612)。表 1 第 4 至 7 页共 66 条，NP Fingerprint calculation 在资源与工具各出现一次，合并为 65 个 Skill。另从正文整理 20 个条目。CamSol 与 PTM 版本、ProtT5 系列分别合并到各自入口。

16 个「随附脚本」在 Python 3.12 下做过示例运行。其余入口提供上游操作、方法复核或已有结果分析，运行取决于对应软件、服务、许可或模型权重。表中的链接按综述及上游项目整理，服务可用性可能变化。PepCNN 链接与参考文献 103 的预测对象有差异，详见该条目。

组织方式参考 [AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills) 与 [AcademicForge](https://github.com/HughYau/AcademicForge)。各工具及模型按原项目许可使用。

## 结构与序列表示（11）

|工具|任务|入口|出处|
|---|---|---|---|
|[SMILES](skills/peptide-smiles/SKILL.md)|规范化肽的原子级表示，追踪手性、同位素及盐形式|随附脚本|表 1 · p.4|
|[SELFIES](skills/peptide-selfies/SKILL.md)|在 SELFIES 与 SMILES 之间转换并核验肽结构往返一致性|随附脚本|表 1 · p.4|
|[FASTA](skills/peptide-fasta/SKILL.md)|检查天然肽 FASTA 的记录边界、重复编号和异常残基|随附脚本|表 1 · p.4|
|[PLN](skills/peptide-pln/SKILL.md)|解析 Peptide Line Notation 中的单体、端基和成环标记|方法复现|表 1 · p.4|
|[CHUCKLES](skills/peptide-chuckles/SKILL.md)|核查 CHUCKLES 单体片段、肽键切分和原子级结构重建|方法复现|表 1 · p.4|
|[HELM](skills/peptide-helm/SKILL.md)|检查 HELM 聚合物、R 基连接和自定义单体库，解析标准肽子集|随附脚本|表 1 · p.4|
|[BILN](skills/peptide-biln/SKILL.md)|使用 BILN-converter 双向转换 HELM 与 Boehringer Ingelheim Line Notation|上游命令|表 1 · p.4|
|[PICKAPEP](skills/peptide-pickapep/SKILL.md)|绘制修饰肽并复查环化结构|图形界面|表 1 · p.5|
|[pyPept](skills/peptide-pypept/SKILL.md)|把 BILN 转成原子图和异构 SMILES|随附脚本|表 1 · p.5|
|[NextMove Sugar & Splice](skills/peptide-sugar-splice/SKILL.md)|在 HELM、PLN 和原子结构之间转换|授权平台|表 1 · p.5|
|[Cyclicpeptide](skills/peptide-cyclicpeptide/SKILL.md)|解析环肽单体与额外连接|随附脚本|表 1 · p.6|

## 分子指纹与相似性（13）

|工具|任务|入口|出处|
|---|---|---|---|
|[MAP4](skills/peptide-map4/SKILL.md)|计算 MAP4 MinHashed atom-pair 指纹并比较肽分子|上游命令|表 1 · p.4|
|[MAP4C](skills/peptide-map4c/SKILL.md)|用 mapchiral 的手性感知 MAP 指纹比较立体异构肽|随附脚本|表 1 · p.4|
|[MCFP](skills/peptide-mcfp/SKILL.md)|复核 NORINE 单体组成指纹的字典覆盖和键顺序|方法复现|表 1 · p.4|
|[MSFP](skills/peptide-msfp/SKILL.md)|检查单体结构指纹的拓扑编码与连接覆盖|方法复现|表 1 · p.4|
|[NP Fingerprint calculation](skills/peptide-np-fingerprints/SKILL.md)|复核天然产物及肽库的多指纹相似性基准|上游命令|表 1 · pp.4–5|
|[Iktos PepTools](skills/peptide-iktos/SKILL.md)|核查多层肽图指纹及预测输入|授权平台|表 1 · p.7|
|[MACCS](skills/peptide-maccs/SKILL.md)|计算 MACCS 结构键|随附脚本|正文|
|[PubChem Fingerprint](skills/peptide-pubchem-fp/SKILL.md)|读取 PubChem 结构键|方法复现|正文|
|[2DP](skills/peptide-2dp/SKILL.md)|比较二维药效团距离表示|方法复现|正文|
|[Atom Pair](skills/peptide-atom-pair/SKILL.md)|计算原子对指纹|随附脚本|正文|
|[ECFP / Morgan](skills/peptide-ecfp/SKILL.md)|比较手性感知 Morgan 位指纹|随附脚本|正文|
|[MHFP (文中 MHPF)](skills/peptide-mhfp/SKILL.md)|计算 MinHash 分子指纹|方法复现|正文|
|[MXFP](skills/peptide-mxfp/SKILL.md)|分析大分子扩展原子对距离|方法复现|正文|

## 特征工程与嵌入（9）

|工具|任务|入口|出处|
|---|---|---|---|
|[ProFET](skills/peptide-profet/SKILL.md)|提取蛋白序列衍生特征并检查短肽适用性|软件接口|表 1 · p.5|
|[PyFeat](skills/peptide-pyfeat/SKILL.md)|从 FASTA 生成蛋白序列特征矩阵|上游命令|表 1 · p.5|
|[PDAUG](skills/peptide-pdaug/SKILL.md)|在 Galaxy 中建立肽描述符分析流程|图形界面|表 1 · p.5|
|[PepLand](skills/peptide-pepland/SKILL.md)|提取含非天然单体的异构图嵌入|模型与权重|表 1 · p.5|
|[ESM / ESM-2](skills/peptide-esm/SKILL.md)|提取 ESM 逐残基嵌入|模型与权重|正文|
|[ProtBERT](skills/peptide-protbert/SKILL.md)|生成 ProtBERT 序列向量|模型与权重|正文|
|[ProtT5 / Prot-T5-XL](skills/peptide-prott5/SKILL.md)|提取 ProtT5 编码器表示|模型与权重|正文|
|[MoLFormer](skills/peptide-molformer/SKILL.md)|编码肽 SMILES 的 MoLFormer 表示|模型与权重|正文|
|[ChemBERTa](skills/peptide-chemberta/SKILL.md)|提取 ChemBERTa 化学语言特征|模型与权重|正文|

## 统计学习与模型评估（13）

|工具|任务|入口|出处|
|---|---|---|---|
|[AntiBP2](skills/peptide-antibp2/SKILL.md)|审查抗菌肽 SVM 分类报告|结果分析|表 1 · p.4|
|[Random Forest](skills/peptide-avp-rf/SKILL.md)|核查 Chang 抗病毒肽随机森林评估|结果分析|表 1 · p.4|
|[XGBoost](skills/peptide-ahp-xgb/SKILL.md)|复核食源降压肽分类|方法复现|表 1 · p.4|
|[k-NN](skills/peptide-dengue-knn/SKILL.md)|核查登革病毒相关肽的 k-NN 与 RF 文献基准|结果分析|表 1 · p.4|
|[Naïve Bayes](skills/peptide-tox-nb/SKILL.md)|审核抗菌肽毒性朴素贝叶斯结果|结果分析|表 1 · p.4|
|[Long Short-Term Memory](skills/peptide-lstm/SKILL.md)|区分抗菌和降压肽 LSTM 基准|结果分析|表 1 · p.4|
|[K-means clustering](skills/peptide-kmeans/SKILL.md)|按连续描述符聚类肽家族|随附脚本|表 1 · p.4|
|[t-SNE dimensionality reduction](skills/peptide-tsne/SKILL.md)|可视化肽描述符空间|随附脚本|表 1 · p.4|
|[UniDL4BioPep](skills/peptide-unidl4biopep/SKILL.md)|对齐 ESM-2 表示与肽分类 CNN|模型与权重|表 1 · p.5|
|[AutoPeptideML](skills/peptide-autopeptideml/SKILL.md)|训练和检验自定义肽性质分类基线|软件接口|表 1 · p.5|
|[Pu-Peptides](skills/peptide-pu-peptides/SKILL.md)|复核正例与未标注数据的性质分类|方法复现|表 1 · p.5|
|[PepCNN / Pep-CNN](skills/peptide-pepcnn/SKILL.md)|辨别治疗肽分类与蛋白结合残基预测|结果分析|表 1 · p.5|
|[PCA](skills/peptide-pca/SKILL.md)|降维肽描述符矩阵|随附脚本|正文|

## 性质与可开发性（14）

|工具|任务|入口|出处|
|---|---|---|---|
|[BBPpred](skills/peptide-bbppred/SKILL.md)|解读血脑屏障肽分类结果|在线工具|表 1 · p.4|
|[RDKit](skills/peptide-rdkit/SKILL.md)|计算肽的分子式、精确质量、TPSA 和氢键计数|随附脚本|表 1 · p.5|
|[PepFuNN](skills/peptide-pepfunn/SKILL.md)|分析天然肽电荷及合成和溶解性规则|随附脚本|表 1 · p.5|
|[StaPep](skills/peptide-stapep/SKILL.md)|核对烃订书肽结构与通透性模型输入|软件接口|表 1 · p.5|
|[PeptideCLM](skills/peptide-peptideclm/SKILL.md)|使用肽化学语言模型评估膜通透性|模型与权重|表 1 · p.5|
|[PepMNet](skills/peptide-pepmnet/SKILL.md)|核查双层图网络的色谱保留时间预测|模型与权重|表 1 · p.5|
|[MahLooL](skills/peptide-mahlool/SKILL.md)|读取短肽溶解性分类|在线工具|表 1 · p.6|
|[HAPPENN](skills/peptide-happenn/SKILL.md)|解读溶血倾向评分|在线工具|表 1 · p.6|
|[PeptideBERT](skills/peptide-peptidebert/SKILL.md)|核对溶血、溶解性或抗污三类预测|模型与权重|表 1 · p.6|
|[CamSol / CamSol-PTM](skills/peptide-camsol/SKILL.md)|评估 pH 与翻译后修饰对相对溶解性的影响|在线工具|表 1 · p.6|
|[Pep-Calc.com](skills/peptide-pep-calc/SKILL.md)|核对肽及类肽的质谱峰归属|在线工具|表 1 · p.6|
|[pIChemiSt](skills/peptide-pichemist/SKILL.md)|预测修饰肽等电点并核对 pKa 来源|上游命令|表 1 · p.6|
|[PepSySco](skills/peptide-pepsysco/SKILL.md)|评估线性肽合成成功评分|在线工具|表 1 · p.6|
|[ToxinPred 3.0](skills/peptide-toxinpred3/SKILL.md)|整理肽毒性分类和适用范围|上游命令|表 1 · p.6|

## 比对与构效关系（7）

|工具|任务|入口|出处|
|---|---|---|---|
|[PepSeA](skills/peptide-pepsea/SKILL.md)|对含非天然单体的 HELM 记录多序列比对|软件接口|表 1 · p.6|
|[Lead Discovery Premium](skills/peptide-lead-discovery/SKILL.md)|联动生物序列和化学结构视图|授权平台|表 1 · p.6|
|[LiveDesign](skills/peptide-livedesign/SKILL.md)|比对大环肽并查看构效关系|授权平台|表 1 · p.6|
|[Datagrok](skills/peptide-datagrok/SKILL.md)|建立肽序列与活性联动视图|授权平台|表 1 · p.6|
|[BLAST](skills/peptide-blast/SKILL.md)|检索短肽的局部同源匹配|上游命令|正文|
|[Needleman–Wunsch / Levenshtein](skills/peptide-alignment/SKILL.md)|计算全局比对及单位编辑距离|随附脚本|正文|
|[Profile HMM](skills/peptide-hmm/SKILL.md)|由多序列比对建立家族 profile|上游命令|正文|

## 分子设计与生成结果分析（15）

|工具|任务|入口|出处|
|---|---|---|---|
|[Variational Autoencoder](skills/peptide-vae/SKILL.md)|审核 Dean 与 Walper 的 VAE 生成数据|结果分析|表 1 · p.4|
|[ProT-Diff](skills/peptide-prot-diff/SKILL.md)|核查蛋白语言模型与扩散模型的输出统计|结果分析|表 1 · p.4|
|[GANDALF](skills/peptide-gandalf/SKILL.md)|评估肿瘤靶向肽 GAN 的生成记录|结果分析|表 1 · p.6|
|[PandoraGAN](skills/peptide-pandoragan/SKILL.md)|检查抗病毒肽 GAN 的多样性报告|结果分析|表 1 · p.6|
|[PepDiffusion](skills/peptide-pepdiffusion/SKILL.md)|复核潜空间扩散结果的可追溯性|结果分析|表 1 · p.6|
|[Goal directed sequence optimization / MomdTDSRL](skills/peptide-momdtdsrl/SKILL.md)|检查目标导向强化学习的奖励记录|结果分析|表 1 · p.6|
|[PDGA](skills/peptide-pdga/SKILL.md)|分析遗传算法的拓扑与 MXFP 距离|软件接口|表 1 · p.6|
|[LSTM_Pep](skills/peptide-lstm-pep/SKILL.md)|追踪靶点条件下的 LSTM 输出|结果分析|表 1 · p.6|
|[Peptide-GPT](skills/peptide-peptide-gpt/SKILL.md)|核查 GPT-2 肽生成和条件标签|结果分析|表 1 · p.6|
|[HELM-GPT](skills/peptide-helm-gpt/SKILL.md)|验证生成的 HELM 语法和属性记录|结果分析|表 1 · p.6|
|[PepINVENT](skills/peptide-pepinvent/SKILL.md)|检查 CHUCKLES 掩码补全的固定片段与成环约束|软件接口|表 1 · p.7|
|[PepTune](skills/peptide-peptune/SKILL.md)|检查离散扩散的多目标候选表|结果分析|表 1 · p.7|
|[Menten Platform](skills/peptide-menten/SKILL.md)|审查大环肽设计平台导出物|授权平台|表 1 · p.7|
|[ProteinStudio (ProteinQure)](skills/peptide-proteinstudio/SKILL.md)|核对非天然肽模拟结果|授权平台|表 1 · p.7|
|[REINVENT](skills/peptide-reinvent/SKILL.md)|追溯 PepINVENT 与 REINVENT 的实现差异|结果分析|正文|

## 参考数据集（3）

|工具|任务|入口|出处|
|---|---|---|---|
|[NORINE](skills/peptide-norine/SKILL.md)|查询非核糖体肽单体和拓扑|数据库|正文|
|[UniRef](skills/peptide-uniref/SKILL.md)|核对预训练语料中的同源簇|数据库|正文|
|[BFD](skills/peptide-bfd/SKILL.md)|核查蛋白语言模型 BFD 数据来源|数据库|正文|
