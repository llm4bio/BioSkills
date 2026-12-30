# BioSkills

[English](README.md) · **简体中文** · [搜索全部条目](https://llm4bio.github.io/skills/?group=all) · [多肽指南](PEPTIDES.zh-CN.md) · [来源与许可](THIRD_PARTY_NOTICES.md)

按研究任务查找生物信息学、蛋白质科学和药物研发技能。下方列出 **1,397 条科研记录**，涵盖 16 个研究方向，另有 **502 条通用工具记录**，共 1,899 条。

[GitHub Star 分类排行榜](https://llm4bio.github.io/skills/?group=all&rank=stars) · [蛋白设计](https://llm4bio.github.io/skills/?group=design&rank=stars) · [Binder 设计](https://llm4bio.github.io/skills/?tag=bind&rank=stars) · [多肽化学信息学](https://llm4bio.github.io/skills/?group=peptides&rank=stars)

选择研究方向或具体任务，即可按工具原仓库的 GitHub Star 数查看排行。每个仓库在同一榜单只计一次，点击记录数可查看关联指南。[数据与更新脚本](https://github.com/llm4bio/llm4bio.github.io#github-star-rankings)

点击名称查看原文。仓库包含 **1,421 个 `SKILL.md` 文件**和 17 份工作流或方法文档。带 **↗** 的 461 条为仅索引记录，点击可查看上游文件、提供方页面或来源说明。

## 蛋白研究常用任务

| 结构与序列 | 全部相关条目 | 蛋白设计 | 全部相关条目 |
| --- | ---: | --- | ---: |
| [单链蛋白结构预测](#task-fold) | [30](https://llm4bio.github.io/skills/?tag=fold) | [抗体设计](#task-ab) | [14](https://llm4bio.github.io/skills/?tag=ab) |
| [复合物结构预测](#task-cofold) | [26](https://llm4bio.github.io/skills/?tag=cofold) | [多肽设计](#task-pep) | [32](https://llm4bio.github.io/skills/?tag=pep) |
| [结构相似性搜索](#task-search) | [5](https://llm4bio.github.io/skills/?tag=search) | [酶设计](#task-enz) | [7](https://llm4bio.github.io/skills/?tag=enz) |
| [MSA 多序列比对](#task-msa) | [16](https://llm4bio.github.io/skills/?tag=msa) | [Binder 设计](#task-bind) | [51](https://llm4bio.github.io/skills/?tag=bind) |

点击任务名跳到下方表格。点击数字可查看含关联用途的全部条目，例如多肽设计也包含设计结果分析工具。

## 按研究方向浏览

[结构生物学](#area-structure) (120) · [蛋白设计](#area-design) (98) · [蛋白质与序列](#area-proteins) (54) · [多肽化学信息学](#area-peptides) (86)

[测序与基因组](#area-genomics) (72) · [遗传与群体进化](#area-genetics) (69) · [转录与表观组](#area-transcriptomics) (55) · [单细胞与空间组](#area-cells) (29)

[蛋白组与代谢组](#area-omics) (29) · [微生物与生态](#area-ecology) (16) · [系统与功能生物学](#area-systems) (57) · [药物发现与药化](#area-discovery) (243)

[分子模拟与计算化学](#area-chemistry) (103) · [疾病与临床转化](#area-clinical) (77) · [成像与神经科学](#area-imaging) (19) · [数据与研究方法](#area-methods) (270)

[通用与其他工具](#area-tools) (502) · [使用方法](#使用方法) · [许可与再分发](#许可与再分发) · [目录数据](directory.json)

每条记录按一项主要用途归档一次。展开任务可查看名称、功能、来源和许可。同名条目可通过来源或软件环境区分。

<a name="area-structure"></a>

## 结构生物学

<a name="task-fold"></a>

<details open>
<summary><strong>单链蛋白结构预测</strong> (14)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alphafold](third_party/adaptyvbio/protein-design-skills/skills/alphafold/SKILL.md)|使用 AlphaFold 2 预测单链结构，使用 AlphaFold-Multimer 预测多链复合物，并检查模型与界面置信度。|Proteinbase|MIT|
|[boltz-predict](third_party/matsunagalab/mdclaw/skills/boltz-predict/SKILL.md)|用 Boltz-2 预测单体、多聚体或配体复合物结构，也可估算蛋白与配体的结合亲和力。|MDClaw|MIT|
|[boltz2-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/boltz2-nim/SKILL.md)|使用 Boltz-2 NIM 预测单体蛋白或分子复合物结构，并估算蛋白与小分子的结合亲和力。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[colabfold-alternative](third_party/devxia/pie-protein-design-skills/skills/colabfold-alternative/SKILL.md)|使用 ColabFold 快速折叠候选序列，比较结构预测结果。|PIE Protein Design|MIT|
|[esmfold-validation](third_party/devxia/pie-protein-design-skills/skills/esmfold-validation/SKILL.md)|使用 ESMFold 根据单条氨基酸序列预测蛋白质三维结构。|PIE Protein Design|MIT|
|[modeller-predict](third_party/matsunagalab/mdclaw/skills/modeller-predict/SKILL.md)|利用已知模板进行同源建模，为后续模拟准备蛋白结构。|MDClaw|MIT|
|[molclaw-esmfold](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-esmfold/SKILL.md)|从单条蛋白质序列快速预测三维结构。|MolClaw|MIT|
|[omegafold-validation](third_party/devxia/pie-protein-design-skills/skills/omegafold-validation/SKILL.md)|使用 OmegaFold 进行单序列折叠并检查结构一致性。|PIE Protein Design|MIT|
|[openfold-validation](third_party/devxia/pie-protein-design-skills/skills/openfold-validation/SKILL.md)|使用 OpenFold3 预测单体蛋白和复合物结构，并比较不同预测模型。|PIE Protein Design|MIT|
|[openfold2-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/openfold2-nim/SKILL.md)|使用 OpenFold2 预测蛋白单体的三维结构，读取置信度结果。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[protein_structure_pipeline](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_structure_pipeline/SKILL.md) ↗|从序列或 UniProt ID 获取结构，查看 pLDDT、PAE 和三维模型。|VenusFactory2|VenusFactory 非商业|
|[struct-predictor](third_party/ClawBio/ClawBio/skills/struct-predictor/SKILL.md)|使用 Boltz-2 或 OpenFold3 预测单链蛋白或多链复合物，并汇总 pLDDT 和 PAE。|ClawBio|MIT|
|[structure-validation](third_party/devxia/pie-protein-design-skills/skills/structure-validation/SKILL.md)|利用 AlphaFold 3 对比预测的单体或复合物结构与参考结构，并检查置信度。|PIE Protein Design|MIT|
|[tooluniverse-protein-structure-prediction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-structure-prediction/SKILL.md)|从序列预测蛋白三维结构，并结合已知结构、置信度与变异信息解读结果。|ToolUniverse|Apache-2.0|

</details>

<a name="task-cofold"></a>

<details>
<summary><strong>复合物结构预测</strong> (14)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[boltz](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/boltz/SKILL.md)|用 Boltz-2 预测复合物结构，分别解读结构置信度、结合概率和小分子亲和力预测值。|K-Dense · Drug Discovery|MIT|
|[boltz-structure-and-binding](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-structure-and-binding/SKILL.md)|用 Boltz 预测给定体系的单体结构、复合物结构或配体结合姿势，解读结合评分。|Boltz API CLI|MIT|
|[boltz-validation](third_party/devxia/pie-protein-design-skills/skills/boltz-validation/SKILL.md)|使用 Boltz-1 预测蛋白折叠结构，以及包含蛋白质、核酸或小分子的复合物。|PIE Protein Design|MIT|
|[boltz2-validation](third_party/devxia/pie-protein-design-skills/skills/boltz2-validation/SKILL.md)|使用 Boltz-2 预测复合物结构并估算蛋白与配体的结合亲和力。|PIE Protein Design|MIT|
|[chai](third_party/adaptyvbio/protein-design-skills/skills/chai/SKILL.md)|使用 Chai-1 预测蛋白质复合物及蛋白与配体的结合结构，检查预测界面。|Proteinbase|MIT|
|[chai1-validation](third_party/devxia/pie-protein-design-skills/skills/chai1-validation/SKILL.md)|使用 Chai-1 对候选设计做独立的结构验证。|PIE Protein Design|MIT|
|[esmfold2](third_party/Mistletoe-git/protein-binder-design-skills/skills/esmfold2/SKILL.md)|使用 ESMFold2 根据两条已知蛋白质序列预测复合物，检查坐标和置信度。|Protein Binder Design|MIT|
|[molclaw-chai1-predict](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-chai1-predict/SKILL.md)|调用 Chai-1 预测指定生物分子体系的三维构象。|MolClaw|MIT|
|[opendde](third_party/Mistletoe-git/protein-binder-design-skills/skills/opendde/SKILL.md)|使用 OpenDDE 预测已知受体与伙伴的复合物结构，检查预测的界面。|Protein Binder Design|MIT|
|[openfold3-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/openfold3-nim/SKILL.md)|使用 OpenFold3 NIM 预测单体蛋白结构，或包含蛋白质、核酸或配体的复合物结构。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[proteinbase-boltz](third_party/adaptyvbio/protein-design-skills/skills/boltz/SKILL.md)|使用 Boltz-1 或 Boltz-2 预测复合物结构。Boltz-2 的亲和力预测模块还可估算小分子结合强度。|Proteinbase|MIT|
|[protenix](third_party/adaptyvbio/protein-design-skills/skills/protenix/SKILL.md)|使用 Protenix 预测多蛋白复合物以及蛋白与配体的复合物结构。|Proteinbase|MIT|
|[protenix-validation](third_party/devxia/pie-protein-design-skills/skills/protenix-validation/SKILL.md)|通过 Protenix 复核候选序列和复合物构象。|PIE Protein Design|MIT|
|[rosettafold-all-atom](third_party/devxia/pie-protein-design-skills/skills/rosettafold-all-atom/SKILL.md)|使用 RoseTTAFold All-Atom 预测含蛋白和其他分子成分的体系。|PIE Protein Design|MIT|

</details>

<a name="task-search"></a>

<details>
<summary><strong>结构相似性搜索</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[foldseek](third_party/Mistletoe-git/protein-binder-design-skills/skills/foldseek/SKILL.md)|使用本地 Foldseek 数据库搜索与参考受体三维结构相似的蛋白。|Protein Binder Design|MIT|
|[foldseek](third_party/adaptyvbio/protein-design-skills/skills/foldseek/SKILL.md)|在 PDB 或 AlphaFold DB 中搜索与输入结构相似的蛋白，比较折叠与覆盖度。|Proteinbase|MIT|
|[foldseek-structural-search](third_party/google-deepmind/science-skills/skills/foldseek_structural_search/SKILL.md)|将查询蛋白的三维结构与 PDB、AlphaFold、CATH 等结构库进行比对。|DeepMind Science|Apache-2.0|
|[foldseek_structural_similarity](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/foldseek_structural_similarity/SKILL.md) ↗|在 PDB 中检索相似折叠，支持屏蔽指定区域后比较结构。|VenusFactory2|VenusFactory 非商业|

</details>

<details>
<summary><strong>结构数据库检索</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alphafold-database-fetch-and-analyze](third_party/google-deepmind/science-skills/skills/alphafold_database_fetch_and_analyze/SKILL.md)|获取 AlphaFold 数据库预测结果，分析残基置信度和区域不确定性。|DeepMind Science|Apache-2.0|
|[alphafold-db](third_party/ssinder/bioinformatics-agent-skills/skills/alphafold-db/SKILL.md)|下载 AlphaFold DB 结构并读取对应的置信度数据。|Bioinformatics Agent|MIT|
|[alphafold-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/alphafold-skill/SKILL.md) ↗|从 AlphaFold DB 检索已计算的预测结构及其注释。|Life Sciences Research|授权未明确|
|[alphafold-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/alphafold-skill/SKILL.md) ↗|从 AlphaFold DB 检索已计算的预测结构及其注释。|Life Sciences Databases|提供方条款|
|[alphafold_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/alphafold_database/SKILL.md) ↗|查询 AlphaFold DB 中已有的结构和残基置信度。|VenusFactory2|VenusFactory 非商业|
|[molclaw-protein-structure-retrieve](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-structure-retrieve/SKILL.md)|根据标识符检索实验或预测的蛋白结构文件。|MolClaw|MIT|
|[pdb](third_party/adaptyvbio/protein-design-skills/skills/pdb/SKILL.md)|检索 PDB 结构，查找结构相似的条目并提取指定链或结构域。|Proteinbase|MIT|
|[pdb-database](third_party/google-deepmind/science-skills/skills/pdb_database/SKILL.md)|检索和下载实验解析的蛋白、核酸与配体复合物结构。|DeepMind Science|Apache-2.0|
|[rcsb-pdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rcsb-pdb-skill/SKILL.md) ↗|检索 RCSB PDB 的结构元数据、命中列表及 FASTA 序列。|Life Sciences Research|授权未明确|
|[rcsb-pdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rcsb-pdb-skill/SKILL.md) ↗|检索 RCSB PDB 的结构元数据、命中列表及 FASTA 序列。|Life Sciences Databases|提供方条款|
|[rcsb_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/rcsb_database/SKILL.md) ↗|查询 RCSB PDB 条目、蛋白链、配体和实验结构信息。|VenusFactory2|VenusFactory 非商业|
|[tooluniverse-protein-structure-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-structure-retrieval/SKILL.md)|汇集 PDB、AlphaFold、SWISS-MODEL 等结构，比较分辨率、覆盖度与可信度。|ToolUniverse|Apache-2.0|
|[tooluniverse-structural-proteomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-structural-proteomics/SKILL.md)|联合实验结构、预测模型与蛋白质组学证据评估药物靶点。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>结构预处理与修复</strong> (19)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alphafold](third_party/Mistletoe-git/protein-binder-design-skills/skills/alphafold/SKILL.md)|为 AlphaFold 3 准备一对参考序列，并解读已有预测结果的置信度。|Protein Binder Design|MIT|
|[boltz](third_party/Mistletoe-git/protein-binder-design-skills/skills/boltz/SKILL.md)|把链霉亲和素与 Strep-tag II 配对信息整理为 Boltz 的 YAML 输入。|Protein Binder Design|MIT|
|[chai](third_party/Mistletoe-git/protein-binder-design-skills/skills/chai/SKILL.md)|为 Chai 准备标有实体类型的 FASTA，并将预测链对应回参考结构。|Protein Binder Design|MIT|
|[complexa-target](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-target/SKILL.md)|在 Proteina-Complexa 中整理靶标结构记录并核对输入注释。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[md-prepare](third_party/matsunagalab/mdclaw/skills/md-prepare/SKILL.md)|为分子动力学模拟准备结构、溶剂体系与拓扑文件。|MDClaw|MIT|
|[molclaw-extract-chains](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-extract-chains/SKILL.md)|从输入结构中提取指定链用于后续分析。|MolClaw|MIT|
|[molclaw-fix-pdb](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-fix-pdb/SKILL.md)|检查并修复 PDB 坐标文件中的结构异常。|MolClaw|MIT|
|[molclaw-pack-sidechains](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-pack-sidechains/SKILL.md)|为给定骨架补充或调整残基侧链构象。|MolClaw|MIT|
|[molclaw-pdbfixer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-pdbfixer/SKILL.md)|用 PDBFixer 清理结构，处理缺失原子与非标准残基。|MolClaw|MIT|
|[molclaw-pulchura-rebuild](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-pulchura-rebuild/SKILL.md)|使用 PULCHRA 从简化结构重建蛋白质原子坐标。|MolClaw|MIT|
|[molclaw-residue-mapper](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-residue-mapper/SKILL.md)|映射不同结构和序列之间的残基编号。|MolClaw|MIT|
|[molclaw-target-protein-preparation](third_party/InternScience/MolClaw/skills/L2_workflows/01-target-protein-preparation.md) · 工作流|获取并整理目标蛋白结构，准备对接或设计所需的输入。|MolClaw|MIT|
|[packmol-generate-mixture](third_party/jinzhezenggroup/computational-chemistry-agent-skills/data-processing/packmol-generate-mixture/SKILL.md)|用 Packmol 将分子置入模拟盒，生成初始坐标。|Computational Chemistry|LGPL-3.0-or-later|
|[pdb](third_party/Mistletoe-git/protein-binder-design-skills/skills/pdb/SKILL.md)|提取 1RSU 晶体结构中的受体链，保留序列与坐标之间的编号映射。|Protein Binder Design|MIT|
|[protenix](third_party/Mistletoe-git/protein-binder-design-skills/skills/protenix/SKILL.md)|将参考蛋白与标签肽整理为顺序明确的 Protenix 输入文件。|Protein Binder Design|MIT|
|[rfd4-proteina-annotated-cif](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-annotated-cif/SKILL.md)|检查和编辑含设计条件的 CIF 文件，核对原子与残基标注。|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfdiffusion3](third_party/Mistletoe-git/protein-binder-design-skills/skills/rfdiffusion3/SKILL.md)|核对 RFdiffusion3 多肽示例的输入约束、参考坐标与残基映射。|Protein Binder Design|MIT|
|[structure-preprocessing](third_party/devxia/pie-protein-design-skills/skills/structure-preprocessing/SKILL.md)|检查并修复输入结构，为设计流程准备受体文件。|PIE Protein Design|MIT|
|[structure_file_prep](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/structure_file_prep/SKILL.md) ↗|整理结构文件、链与残基编号，准备后续分析输入。|VenusFactory2|VenusFactory 非商业|

</details>

<details>
<summary><strong>结构评估与置信度</strong> (19)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bindcraft](third_party/Mistletoe-git/protein-binder-design-skills/skills/bindcraft/SKILL.md)|复查已有 BindCraft 复合物，追踪设计和结构预测的来源。|Protein Binder Design|MIT|
|[binder-gauntlet](third_party/Mistletoe-git/protein-binder-design-skills/skills/binder-gauntlet/SKILL.md)|复查候选 Binder 的预测与对照，检查筛选中重复使用的证据。|Protein Binder Design|MIT|
|[boltz-protein-screen](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-protein-screen/SKILL.md)|依据 Boltz 的结合置信度与界面指标对已有蛋白结合物进行排序。|Boltz API CLI|MIT|
|[boltzgen](third_party/Mistletoe-git/protein-binder-design-skills/skills/boltzgen/SKILL.md)|核对 BoltzGen 样本的坐标、序列及其配套置信度文件。|Protein Binder Design|MIT|
|[cross-validation](third_party/devxia/pie-protein-design-skills/skills/cross-validation/SKILL.md)|比较 Boltz、Chai、OmegaFold 和 ESMFold 的独立预测结果。|PIE Protein Design|MIT|
|[de-novo-binder-scoring](third_party/Mistletoe-git/protein-binder-design-skills/skills/de-novo-binder-scoring/SKILL.md)|评估跨链置信度和参考姿势一致性，并关联实测记录。|Protein Binder Design|MIT|
|[fast-screening](third_party/devxia/pie-protein-design-skills/skills/fast-screening/SKILL.md)|通过轻量级单序列预测对设计结果进行早期筛选。|PIE Protein Design|MIT|
|[filtering-ranking](third_party/devxia/pie-protein-design-skills/skills/filtering-ranking/SKILL.md)|根据 AlphaFold3 输出指标过滤和排序蛋白设计候选。|PIE Protein Design|MIT|
|[germinal](third_party/Mistletoe-git/protein-binder-design-skills/skills/germinal/SKILL.md)|核对 Germinal 抗体输出中的链类型与残基编号。|Protein Binder Design|MIT|
|[ipsae](third_party/Mistletoe-git/protein-binder-design-skills/skills/ipsae/SKILL.md)|使用 ipSAE 根据预测的对齐误差评估链间界面的置信度。|Protein Binder Design|MIT|
|[ipsae](third_party/adaptyvbio/protein-design-skills/skills/ipsae/SKILL.md)|根据链间对齐误差计算 ipSAE，用界面置信度对预测的复合物排序。|Proteinbase|MIT|
|[molclaw-protein-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-metrics/SKILL.md)|计算蛋白结构和候选设计的质量指标。|MolClaw|MIT|
|[mosaic](third_party/Mistletoe-git/protein-binder-design-skills/skills/mosaic/SKILL.md)|将已有 Mosaic 优化曲线与独立验证证据进行对照。|Protein Binder Design|MIT|
|[protein-design-workflow](third_party/Mistletoe-git/protein-binder-design-skills/skills/protein-design-workflow/SKILL.md)|从口袋与受体准备开始，核对序列、预测置信度和报告中的证据。|Protein Binder Design|MIT|
|[protein-qc](third_party/Mistletoe-git/protein-binder-design-skills/skills/protein-qc/SKILL.md)|检查候选蛋白序列性质、预测界面质量及结构一致性。|Protein Binder Design|MIT|
|[protein-qc](third_party/adaptyvbio/protein-design-skills/skills/protein-qc/SKILL.md)|检查候选蛋白序列性质、预测界面质量及结构一致性。|Proteinbase|MIT|
|[quality-check](third_party/devxia/pie-protein-design-skills/skills/quality-check/SKILL.md)|检查蛋白设计流程的阶段输出与质量指标。|PIE Protein Design|MIT|
|[rfd4-proteina](third_party/Mistletoe-git/protein-binder-design-skills/skills/rfd4-proteina/SKILL.md)|对照参考坐标，检查 RFD4-Proteina 给出的多肽结合姿势。|Protein Binder Design|MIT|
|[rfdiffusion](third_party/Mistletoe-git/protein-binder-design-skills/skills/rfdiffusion/SKILL.md)|将已有 RFdiffusion 骨架和位点映射与参考结构对照。|Protein Binder Design|MIT|

</details>

<details>
<summary><strong>口袋与结合界面</strong> (14)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[binder-hotspot-selection](third_party/Mistletoe-git/protein-binder-design-skills/skills/binder-hotspot-selection/SKILL.md)|结合生物学组装和局部表面化学环境评估目标表位及热点。|Protein Binder Design|MIT|
|[binding-site-analysis](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/binding-site-analysis/SKILL.md)|定位可结合的口袋，分析其几何形状、表面及成药性。|K-Dense · Drug Discovery|MIT|
|[molclaw-fpocket](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-fpocket/SKILL.md)|识别三维结构上的潜在配体结合口袋。|MolClaw|MIT|
|[molclaw-fpocket-toolkit-base](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-fpocket-toolkit-base/SKILL.md)|准备 Fpocket 工具输入，检查检测输出和口袋评分。|MolClaw|MIT|
|[molclaw-interaction-visualizer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-interaction-visualizer/SKILL.md)|将蛋白与配体之间的关键相互作用标注到分子图中。|MolClaw|MIT|
|[molclaw-p2rank](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-p2rank/SKILL.md)|使用 P2Rank 预测蛋白结构上的小分子结合位点。|MolClaw|MIT|
|[molclaw-prolif-md](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-md/SKILL.md)|从动力学轨迹统计蛋白与配体的接触及相互作用频率。|MolClaw|MIT|
|[molclaw-prolif-pdb](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-pdb/SKILL.md)|从已有复合物坐标中计算相互作用指纹。|MolClaw|MIT|
|[molclaw-prolif-protein-protein](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-protein-protein/SKILL.md)|从轨迹提取蛋白界面的相互作用指纹和稳定性指标。|MolClaw|MIT|
|[molclaw-prolif-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-tool/SKILL.md)|通过 ProLIF 将复合物结构转换为相互作用特征。|MolClaw|MIT|
|[molclaw-protein-ligand-interactions](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-ligand-interactions/SKILL.md)|分析蛋白与配体之间的氢键、疏水接触和相互作用模式。|MolClaw|MIT|
|[pocketgen-ligand](third_party/devxia/pie-protein-design-skills/skills/pocketgen-ligand/SKILL.md)|使用 PocketGen 根据配体和周围的蛋白质支架建模结合口袋残基。|PIE Protein Design|MIT|
|[protein-interactions](third_party/ssinder/bioinformatics-agent-skills/skills/protein-interactions/SKILL.md)|解析 PLIP 相互作用报告及 AlphaFold 置信度，查看链间接触和热点。|Bioinformatics Agent|MIT|
|[tooluniverse-gpcr-structural-pharmacology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gpcr-structural-pharmacology/SKILL.md)|结合受体构象和配体结合位点分析 GPCR 结构药理学问题。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>蛋白相互作用</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[string-database](third_party/google-deepmind/science-skills/skills/string_database/SKILL.md)|查询 STRING 中的蛋白关联与功能富集。|DeepMind Science|Apache-2.0|
|[string-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/string-skill/SKILL.md) ↗|检索 STRING 蛋白互作网络和每条关联的证据。|Life Sciences Research|授权未明确|
|[string-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/string-skill/SKILL.md) ↗|检索 STRING 蛋白互作网络和每条关联的证据。|Life Sciences Databases|提供方条款|
|[string_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/string_database/SKILL.md) ↗|查询 STRING 中的蛋白关联与功能富集。|VenusFactory2|VenusFactory 非商业|
|[tooluniverse-protein-interactions](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-interactions/SKILL.md)|从相互作用数据库检索蛋白质关联、实验支持的相互作用及整理过的复合物记录。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>冷冻电镜与实验结构</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[relion](third_party/K-Dense-AI/scientific-agent-skills/skills/relion/SKILL.md)|用 RELION 检查冷冻电镜单颗粒精修和半图后处理结果。|K-Dense AI|MIT|
|[tooluniverse-electron-microscopy](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-electron-microscopy/SKILL.md)|联查 EMDB 密度图、PDB 拟合模型、EMPIAR 原始图像及冷冻电镜断层数据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>分子可视化</strong> (10)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[common](third_party/matsunagalab/mdclaw/skills/common/SKILL.md)|使用 Mol\* 查看已有结构和回放轨迹，或使用 PyMOL 绘制静态图。|MDClaw|MIT|
|[molclaw-visualize-molecule](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-visualize-molecule/SKILL.md)|从分子表示绘制化合物结构。|MolClaw|MIT|
|[molclaw-visualize-protein](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-visualize-protein/SKILL.md)|生成蛋白三维结构和指定残基的视图。|MolClaw|MIT|
|[protein-figure-skill](https://github.com/WUWeifeng710/protein-figure-skill/blob/a5208c1a4c045b3e47ab084c5a97f0fa1386e341/SKILL.md) ↗|使用 PyMOL-PUB 和 PyMOL 生成结构叠合、表面和结合位点特写图。|Protein Figure|授权未明确|
|[pymol](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/pymol/SKILL.md) ↗|显示蛋白与配体、对齐结构、测量距离并导出分子图。|VenusFactory2|VenusFactory 非商业|
|[pymol](third_party/google-deepmind/science-skills/skills/pymol/SKILL.md)|显示蛋白与配体、对齐结构、测量距离并导出分子图。|DeepMind Science|Apache-2.0|
|[pymol-figure](third_party/ESRShbb/MedChemSkills/skills/pymol-figure/SKILL.md)|从复合物结构制作配体接触图、口袋特写和整体视图。|MedChemSkills|MIT|
|[pymol-structure-visualization](third_party/ssinder/bioinformatics-agent-skills/skills/pymol-structure-visualization/SKILL.md)|脚本化设置链、残基、表面和界面视图并渲染结构。|Bioinformatics Agent|MIT|
|[structure-viewer](https://molstar.org/) ↗|在 Codex 的 Mol\* 交互工作区打开、对齐、分析和渲染三维分子结构。|Structure Viewer|提供方条款|
|[tooluniverse-structure-figure](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-structure-figure/SKILL.md)|将蛋白结构或复合物渲染为可核对残基与链标注的科研图片。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>结构叠合与几何分析</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[protein-structure](third_party/ssinder/bioinformatics-agent-skills/skills/protein-structure/SKILL.md)|根据已有蛋白质坐标分析形状与回转半径，指派二级结构并标注残基。|Bioinformatics Agent|MIT|
|[protein-structure-analysis](third_party/awslabs/hcls-agent-skills/skills/protein-structure-analysis/SKILL.md)|对 PDB 和 mmCIF 结构进行叠合，比较 RMSD 和二面角，识别接触与口袋。|AWS HCLS|MIT-0|
|[tooluniverse-protein-structural-annotation-pdb](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-structural-annotation-pdb/SKILL.md)|根据已有结构坐标标注界面、口袋、核心区与表面残基。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>生物大分子对接</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[molclaw-hdock-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-hdock-tool/SKILL.md)|使用 HDOCKlite 对蛋白质进行大分子对接，查看排序后的复合物姿势。|MolClaw|MIT|
|[protein-docking-hdock](third_party/ssinder/bioinformatics-agent-skills/skills/protein-docking-hdock/SKILL.md)|使用 HDOCK 预测蛋白质之间的对接姿势并比较模型评分。|Bioinformatics Agent|MIT|
|[protein-docking-lightdock](third_party/ssinder/bioinformatics-agent-skills/skills/protein-docking-lightdock/SKILL.md)|使用 LightDock 对两种蛋白质的相对取向进行采样并排序。|Bioinformatics Agent|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=structure) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=structure&rank=stars)

<a name="area-design"></a>

## 蛋白设计

<a name="task-ab"></a>

<details open>
<summary><strong>抗体设计</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[antibody-design](third_party/devxia/pie-protein-design-skills/skills/antibody-design/SKILL.md)|整理抗体 CDR 设计、人源化和亲和力成熟的工作流程。|PIE Protein Design|MIT|
|[boltz-protein-design](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-protein-design/SKILL.md)|设计靶向给定蛋白的 Binder，包括多肽、抗体和纳米抗体。|Boltz API CLI|MIT|
|[boltzgen-binder-design](third_party/devxia/pie-protein-design-skills/skills/boltzgen-binder-design/SKILL.md)|用 BoltzGen 处理蛋白、多肽、抗体和纳米抗体等结合分子设计。|PIE Protein Design|MIT|
|[framedipt-inpainting](third_party/devxia/pie-protein-design-skills/skills/framedipt-inpainting/SKILL.md)|用 FrameDiPT 局部重建抗体 CDR、酶活性位点或蛋白界面。|PIE Protein Design|MIT|
|[germinal](third_party/adaptyvbio/protein-design-skills/skills/germinal/SKILL.md)|针对指定表位进行抗体或纳米抗体的从头设计。|Proteinbase|MIT|
|[igdiff-antibody](third_party/devxia/pie-protein-design-skills/skills/igdiff-antibody/SKILL.md)|用 IgDiff 扩散模型开展抗体构架和环区设计。|PIE Protein Design|MIT|
|[tooluniverse-antibody-engineering](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-antibody-engineering/SKILL.md)|比较人源化方案、抗体序列风险和候选物的可开发性。|ToolUniverse|Apache-2.0|

</details>

<a name="task-pep"></a>

<details>
<summary><strong>多肽设计</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bindcraft2](third_party/Mistletoe-git/protein-binder-design-skills/skills/bindcraft2/SKILL.md)|用 1RSU 已知口袋研究 BindCraft2 肽类候选，核对输入与结果。|Protein Binder Design|MIT|
|[diffpepbuilder-design](third_party/devxia/pie-protein-design-skills/skills/diffpepbuilder-design/SKILL.md)|用 DiffPepBuilder 生成面向指定靶点的多肽结合候选。|PIE Protein Design|MIT|
|[ml-peptide-generation](third_party/ssinder/bioinformatics-agent-skills/skills/ml-peptide-generation/SKILL.md)|使用 PepMLM 生成候选肽并按模型伪困惑度初筛。|Bioinformatics Agent|MIT|
|[molclaw-peptide-protein-binder-design](third_party/InternScience/MolClaw/skills/L2_workflows/09-peptide-protein-binder-design.md) · 工作流|汇总给定多肽与蛋白 Binder 的结构和结合评估结果。|MolClaw|MIT|
|[molclaw-peptide-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-peptide-sampling/SKILL.md)|根据参考肽或模板生成多肽分子候选。|MolClaw|MIT|
|[peptide-design](third_party/ssinder/bioinformatics-agent-skills/skills/peptide-design/SKILL.md)|比较多肽的理化性质和分类结果。|Bioinformatics Agent|MIT|
|[rfpeptides-macrocycle](third_party/devxia/pie-protein-design-skills/skills/rfpeptides-macrocycle/SKILL.md)|使用 RFpeptides 研究大环肽结合体和环肽单体设计。|PIE Protein Design|MIT|

</details>

<a name="task-enz"></a>

<details>
<summary><strong>酶设计</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[enzyme-design](third_party/devxia/pie-protein-design-skills/skills/enzyme-design/SKILL.md)|分析酶活性中心、底物特异性和催化效率，规划酶设计。|PIE Protein Design|MIT|
|[tooluniverse-enzyme-design](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-enzyme-design/SKILL.md)|比较酶结构模型中的活性位点几何特征和催化基序。|ToolUniverse|Apache-2.0|

</details>

<a name="task-bind"></a>

<details>
<summary><strong>Binder 设计</strong> (21)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bindcraft](third_party/adaptyvbio/protein-design-skills/skills/bindcraft/SKILL.md)|借助 BindCraft 设计结合蛋白并分析预测的界面质量。|Proteinbase|MIT|
|[bindcraft-workflow](third_party/devxia/pie-protein-design-skills/skills/bindcraft-workflow/SKILL.md)|整理 BindCraft 的输入和筛选结果，完成结合蛋白设计流程。|PIE Protein Design|MIT|
|[binder-design](third_party/Mistletoe-git/protein-binder-design-skills/skills/binder-design/SKILL.md)|比较表位假设和阳性参考，判断哪些结构证据能区分候选方案。|Protein Binder Design|MIT|
|[binder-design](third_party/adaptyvbio/protein-design-skills/skills/binder-design/SKILL.md)|根据靶点、限制条件和所需输出，选择适合的 Binder 设计方案。|Proteinbase|MIT|
|[boltzdesign1-binder](third_party/devxia/pie-protein-design-skills/skills/boltzdesign1-binder/SKILL.md)|用 BoltzDesign1 针对目标表面进行全原子结合蛋白设计。|PIE Protein Design|MIT|
|[boltzgen](third_party/adaptyvbio/protein-design-skills/skills/boltzgen/SKILL.md)|用 BoltzGen 设计全原子结合分子，可处理蛋白、环肽和纳米抗体等形式。|Proteinbase|MIT|
|[campaign-manager](third_party/Mistletoe-git/protein-binder-design-skills/skills/campaign-manager/SKILL.md)|跟踪结合蛋白设计任务、候选、实验与决策记录。|Protein Binder Design|MIT|
|[campaign-manager](third_party/adaptyvbio/protein-design-skills/skills/campaign-manager/SKILL.md)|跟踪结合蛋白设计任务、候选、实验与决策记录。|Proteinbase|MIT|
|[complexa-binder-design](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-binder-design/SKILL.md)|用 Proteina-Complexa 组织靶点准备、序列结构联合设计与结果评估。|NVIDIA BioNeMo|多种许可|
|[complexa-design](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-design/SKILL.md)|组织 Proteina-Complexa 设计任务，覆盖蛋白结合分子和酶支架等场景。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-evaluate-pdbs](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-evaluate-pdbs/SKILL.md)|批量评估现有 PDB 设计结构，比较界面和几何指标。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-sweep](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-sweep/SKILL.md)|批量比较多组 Proteina-Complexa 参数下的设计结果。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[mosaic](third_party/adaptyvbio/protein-design-skills/skills/mosaic/SKILL.md)|在 Mosaic 中组合多个设计目标，以梯度优化结合蛋白。|Proteinbase|MIT|
|[nf-binder-design](third_party/devxia/pie-protein-design-skills/skills/nf-binder-design/SKILL.md)|用 Nextflow 在集群或云端调度多种结合蛋白设计工具。|PIE Protein Design|MIT|
|[protein-binder-design](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/protein-binder-design/SKILL.md)|比较 RFdiffusion 生成的骨架、ProteinMPNN 预测的序列，以及 Boltz-2 或 OpenFold3 的复合物预测与置信度。|NVIDIA BioNeMo|多种许可|
|[protein-binder-design](third_party/Mistletoe-git/protein-binder-design-skills/SKILL.md)|用 1RSU 案例比较结合位点假设、候选姿势与实验证据。|Protein Binder Design|MIT|
|[protein-binder-design](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/protein-binder-design/SKILL.md)|比较 BindCraft 与组合工作流的结合蛋白设计及界面指标。组合工作流中，RFdiffusion 负责骨架生成，ProteinMPNN 负责逆折叠。|K-Dense · Drug Discovery|MIT|
|[proteina-complexa-binder](third_party/devxia/pie-protein-design-skills/skills/proteina-complexa-binder/SKILL.md)|用 Proteina-Complexa 生成可结合蛋白或小分子靶点的候选结构。|PIE Protein Design|MIT|
|[rfdiffusion-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfdiffusion-nim/SKILL.md)|通过 NVIDIA NIM 生成蛋白骨架，处理功能基序与结合界面约束。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[tooluniverse-protein-design-campaign](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-design-campaign/SKILL.md)|汇总多轮 Binder 设计、结构约束和候选筛选记录，比较不同模型表现。|ToolUniverse|Apache-2.0|
|[tooluniverse-protein-therapeutic-design](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-therapeutic-design/SKILL.md)|RFdiffusion 生成骨架，ProteinMPNN 预测相容序列，ESMFold 或 OpenFold2 提供结构预测和评估。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>蛋白质骨架生成</strong> (14)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[colabdesign-workflow](third_party/devxia/pie-protein-design-skills/skills/colabdesign-workflow/SKILL.md)|ColabDesign 涵盖结构生成、局部补全和固定骨架上的序列设计。|PIE Protein Design|MIT|
|[fadiff-multimotif](third_party/devxia/pie-protein-design-skills/skills/fadiff-multimotif/SKILL.md)|为多个功能基序构建联合支架，保留各基序的空间关系。|PIE Protein Design|MIT|
|[foldflow-backbone](third_party/devxia/pie-protein-design-skills/skills/foldflow-backbone/SKILL.md)|通过 FoldFlow 生成三维蛋白骨架。|PIE Protein Design|MIT|
|[framediff-backbone](third_party/devxia/pie-protein-design-skills/skills/framediff-backbone/SKILL.md)|通过 FrameDiff 的几何扩散过程生成蛋白骨架。|PIE Protein Design|MIT|
|[genie3-backbone](third_party/devxia/pie-protein-design-skills/skills/genie3-backbone/SKILL.md)|用 Genie3 联合生成蛋白骨架和侧链结构。|PIE Protein Design|MIT|
|[molclaw-chroma-toolkit](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-chroma-toolkit/SKILL.md)|用 Chroma 生成单链、多链和对称约束下的蛋白骨架。|MolClaw|MIT|
|[protcomposer-workflow](third_party/devxia/pie-protein-design-skills/skills/protcomposer-workflow/SKILL.md)|以三维椭球布局为约束构建目标蛋白构象。|PIE Protein Design|MIT|
|[protpardelle-allatom](third_party/devxia/pie-protein-design-skills/skills/protpardelle-allatom/SKILL.md)|用 Protpardelle 在全原子层面建模蛋白骨架和侧链。|PIE Protein Design|MIT|
|[rfdiffusion](third_party/adaptyvbio/protein-design-skills/skills/rfdiffusion/SKILL.md)|在指定结构约束下生成全新蛋白骨架，支持基序支架与界面设计。|Proteinbase|MIT|
|[rfdiffusion-all-atom](third_party/devxia/pie-protein-design-skills/skills/rfdiffusion-all-atom/SKILL.md)|在配体和其他原子环境约束下生成蛋白结构。|PIE Protein Design|MIT|
|[rfdiffusion3-workflow](third_party/devxia/pie-protein-design-skills/skills/rfdiffusion3-workflow/SKILL.md)|汇总 RFdiffusion3 的全原子建模任务，含结合蛋白和酶支架设计。|PIE Protein Design|MIT|
|[rfdpoly-multipolymer](third_party/devxia/pie-protein-design-skills/skills/rfdpoly-multipolymer/SKILL.md)|在蛋白和 DNA、RNA 等组分共存的体系中进行结构设计。|PIE Protein Design|MIT|
|[structure-generation](third_party/devxia/pie-protein-design-skills/skills/structure-generation/SKILL.md)|用 RFdiffusion 构建蛋白骨架，包含结合蛋白和大环肽设计模式。|PIE Protein Design|MIT|
|[topodiff-workflow](third_party/devxia/pie-protein-design-skills/skills/topodiff-workflow/SKILL.md)|以拓扑特征为条件生成蛋白骨架。|PIE Protein Design|MIT|

</details>

<details>
<summary><strong>逆折叠</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[aligninversepro-optimization](third_party/devxia/pie-protein-design-skills/skills/aligninversepro-optimization/SKILL.md)|AlignInversePro 在给定骨架的条件下，对逆折叠生成的序列进行推理阶段优化。|PIE Protein Design|MIT|
|[bcdesign-inverse](third_party/devxia/pie-protein-design-skills/skills/bcdesign-inverse/SKILL.md)|BC-Design 根据骨架几何形状，结合生化与进化信息预测序列。|PIE Protein Design|MIT|
|[esm-if1-design](third_party/devxia/pie-protein-design-skills/skills/esm-if1-design/SKILL.md)|ESM-IF1 根据给定的蛋白质骨架预测相容序列，也能评估已有序列与骨架的匹配程度。|PIE Protein Design|MIT|
|[ligandmpnn](third_party/adaptyvbio/protein-design-skills/skills/ligandmpnn/SKILL.md)|LigandMPNN 根据给定骨架和附近的配体原子环境预测序列。|Proteinbase|MIT|
|[ligandmpnn-design](third_party/devxia/pie-protein-design-skills/skills/ligandmpnn-design/SKILL.md)|LigandMPNN 根据骨架几何形状和局部化学环境预测氨基酸序列。|PIE Protein Design|MIT|
|[molclaw-protein-sequence-design-validation](third_party/InternScience/MolClaw/skills/L2_workflows/10-protein-sequence-design-validation.md) · 工作流|该指南介绍 ProteinMPNN 的逆折叠、序列与骨架匹配评分，以及变体效应预测。|MolClaw|MIT|
|[molclaw-proteinmpnn-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-proteinmpnn-tool/SKILL.md)|调用 MolClaw 的 ProteinMPNN 工具进行骨架条件下的序列设计。|MolClaw|MIT|
|[pifold-sequence-design](third_party/devxia/pie-protein-design-skills/skills/pifold-sequence-design/SKILL.md)|PiFold 从给定蛋白质骨架的几何特征预测各位置的氨基酸种类。|PIE Protein Design|MIT|
|[proteinmpnn](third_party/adaptyvbio/protein-design-skills/skills/proteinmpnn/SKILL.md)|ProteinMPNN 根据给定的三维骨架预测相容的氨基酸序列。|Proteinbase|MIT|
|[proteinmpnn-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/proteinmpnn-nim/SKILL.md)|用 NVIDIA ProteinMPNN NIM 为已有骨架设计氨基酸序列。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[proteinmpnn_design_workflow](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/proteinmpnn_design_workflow/SKILL.md) ↗|在固定骨架上进行 ProteinMPNN 逆折叠与序列打分。|VenusFactory2|VenusFactory 非商业|
|[sequence-design](third_party/devxia/pie-protein-design-skills/skills/sequence-design/SKILL.md)|比较 ProteinMPNN 等以骨架为条件的序列预测模型。|PIE Protein Design|MIT|
|[solublempnn](third_party/adaptyvbio/protein-design-skills/skills/solublempnn/SKILL.md)|SolubleMPNN 使用在可溶蛋白上训练的 ProteinMPNN 权重，为指定骨架预测相容序列。|Proteinbase|MIT|

</details>

<details>
<summary><strong>定向进化与蛋白优化</strong> (9)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[design-patterns](third_party/devxia/pie-protein-design-skills/skills/design-patterns/SKILL.md)|提供常见蛋白设计任务模板，包括对称环肽结合分子。|PIE Protein Design|MIT|
|[full-pipeline](third_party/devxia/pie-protein-design-skills/skills/full-pipeline/SKILL.md)|串联骨架生成、序列设计、结构验证和结果过滤。|PIE Protein Design|MIT|
|[glycoengineering](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/glycoengineering/SKILL.md) ↗|识别糖基化候选位点，分析糖基化对蛋白性质的影响。|K-Dense AI|授权未明确|
|[glycoengineering](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/glycoengineering/SKILL.md)|识别糖基化候选位点，分析糖基化对蛋白性质的影响。|K-Dense · Drug Discovery|MIT|
|[pipeline-selection](third_party/devxia/pie-protein-design-skills/skills/pipeline-selection/SKILL.md)|按设计目标和计算条件对比多肽、抗体和结合蛋白等流程。|PIE Protein Design|MIT|
|[protein-design-context](third_party/devxia/pie-protein-design-skills/skills/protein-design-context/SKILL.md)|根据设计对象、输入和约束选择抗体、多肽或结合蛋白等流程。|PIE Protein Design|MIT|
|[protein-design-workflow](third_party/adaptyvbio/protein-design-skills/skills/protein-design-workflow/SKILL.md)|组织蛋白设计中的骨架生成、序列设计、回折和筛选流程。|Proteinbase|MIT|
|[rfd4-proteina-autoresearch](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-autoresearch/SKILL.md)|组织多轮生成与筛选，并记录奖励指标、参数和预算。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfd4-proteina-search](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-search/SKILL.md)|在计算预算内按目标评分搜索候选设计分支。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|

</details>

<details>
<summary><strong>可开发性与实验表征</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[adaptyv](third_party/K-Dense-AI/scientific-agent-skills/skills/adaptyv/SKILL.md)|通过 Adaptyv 平台组织蛋白表征实验及结果分析。|K-Dense AI|MIT|
|[adaptyv](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/adaptyv/SKILL.md)|通过 Adaptyv 平台组织蛋白表征实验及结果分析。|K-Dense · Drug Discovery|MIT|
|[binding-characterization](third_party/Mistletoe-git/protein-binder-design-skills/skills/binding-characterization/SKILL.md)|通过 SPR、BLI 等数据评价结合特性，核对样品构建体与结合模型。|Protein Binder Design|MIT|
|[binding-characterization](third_party/adaptyvbio/protein-design-skills/skills/binding-characterization/SKILL.md)|通过 SPR、BLI 等数据评价结合特性，核对样品构建体与结合模型。|Proteinbase|MIT|
|[cell-free-expression](THIRD_PARTY_NOTICES.md#source-register) ↗|可开发性与实验表征 · cell free expression|Protein Binder Design|MIT|
|[cell-free-expression](THIRD_PARTY_NOTICES.md#source-register) ↗|可开发性与实验表征 · cell free expression|Proteinbase|MIT|
|[immunogenicity](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/immunogenicity/SKILL.md)|从序列与免疫学证据评估蛋白药物的潜在免疫原性。|K-Dense · Drug Discovery|MIT|

</details>

<details>
<summary><strong>蛋白质序列生成</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[dima-workflow](third_party/devxia/pie-protein-design-skills/skills/dima-workflow/SKILL.md)|DiMA 在蛋白质语言模型的表示空间中进行扩散，生成氨基酸序列。|PIE Protein Design|MIT|
|[esm3-generative](third_party/devxia/pie-protein-design-skills/skills/esm3-generative/SKILL.md)|ESM3 根据部分提示补全序列和结构。往返预测示例还涉及逆折叠和回折。|PIE Protein Design|MIT|
|[evodiff-sequence](third_party/devxia/pie-protein-design-skills/skills/evodiff-sequence/SKILL.md)|EvoDiff 在氨基酸序列或多序列比对上进行离散扩散，生成蛋白质序列。|PIE Protein Design|MIT|
|[pro-ldm-workflow](third_party/devxia/pie-protein-design-skills/skills/pro-ldm-workflow/SKILL.md)|PRO-LDM 通过条件潜空间扩散生成序列，支持按目标性质优化蛋白质。|PIE Protein Design|MIT|
|[progen2-sequence](third_party/devxia/pie-protein-design-skills/skills/progen2-sequence/SKILL.md)|ProGen2 以自回归方式生成蛋白质序列，也可根据氨基酸条件概率为已有序列评分。|PIE Protein Design|MIT|
|[proteindt-workflow](third_party/devxia/pie-protein-design-skills/skills/proteindt-workflow/SKILL.md)|ProteinDT 根据自然语言描述生成或编辑蛋白质序列。|PIE Protein Design|MIT|

</details>

<details>
<summary><strong>序列与结构联合设计</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[chroma-backbone](third_party/devxia/pie-protein-design-skills/skills/chroma-backbone/SKILL.md)|Chroma 支持生成蛋白质骨架，以及联合采样蛋白质的序列与结构。|PIE Protein Design|MIT|
|[la-proteina-backbone](third_party/devxia/pie-protein-design-skills/skills/la-proteina-backbone/SKILL.md)|La-Proteina 使用潜空间流匹配联合生成残基种类与三维坐标。|PIE Protein Design|MIT|
|[multiflow-codesign](third_party/devxia/pie-protein-design-skills/skills/multiflow-codesign/SKILL.md)|MultiFlow 用流匹配联合生成离散的氨基酸种类与连续的骨架坐标。|PIE Protein Design|MIT|
|[protein-generator](third_party/devxia/pie-protein-design-skills/skills/protein-generator/SKILL.md)|Protein Generator 通过序列空间扩散生成蛋白质序列及对应的三维结构。|PIE Protein Design|MIT|
|[rfd4-proteina-generate](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-generate/SKILL.md)|RFD4-Proteina 生成指南涵盖序列与结构联合设计，以及骨架生成、折叠和逆折叠等独立任务。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfd4-proteina-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-nim/SKILL.md)|RFD4-Proteina 支持序列和结构联合设计。该指南也涵盖固定骨架的逆折叠和带约束的骨架生成。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|

</details>

<details>
<summary><strong>序列与骨架匹配评分</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[score-first-screening](third_party/devxia/pie-protein-design-skills/skills/score-first-screening/SKILL.md)|ProteinMPNN 的纯评分模式衡量已有序列与指定骨架的匹配程度。|PIE Protein Design|MIT|

</details>

<details>
<summary><strong>设计输出核查</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ligandmpnn](third_party/Mistletoe-git/protein-binder-design-skills/skills/ligandmpnn/SKILL.md)|对照原始结构中的配体环境，检查 LigandMPNN 保存的序列。|Protein Binder Design|MIT|
|[proteinmpnn](third_party/Mistletoe-git/protein-binder-design-skills/skills/proteinmpnn/SKILL.md)|核对 ProteinMPNN 导出的 FASTA 序列、多链分隔符与评分标头。|Protein Binder Design|MIT|
|[rfd4-proteina-commitment-curves](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-commitment-curves/SKILL.md)|比较不同扩散阶段的指标分布与亲子结构相关性。|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-proteina-evaluate](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-evaluate/SKILL.md)|汇总设计指标，按结构或序列多样性比较候选。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[solublempnn](third_party/Mistletoe-git/protein-binder-design-skills/skills/solublempnn/SKILL.md)|复查可溶性蛋白模型已生成的序列结果。|Protein Binder Design|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=design) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=design&rank=stars)

<a name="area-proteins"></a>

## 蛋白质与序列

<a name="task-msa"></a>

<details open>
<summary><strong>MSA 多序列比对</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[clustalo_msa](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/clustalo_msa/SKILL.md) ↗|用 EBI Clustal Omega 对齐多条 FASTA 序列，查看保守位点和插入缺失。|VenusFactory2|VenusFactory 非商业|
|[msa-search-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/msa-search-nim/SKILL.md)|通过 NVIDIA ColabFold MSA 服务检索同源序列，生成多序列比对。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[msa-structure-prediction-pipeline](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/msa-structure-prediction-pipeline/SKILL.md)|通过 NVIDIA 托管服务检索 MSA，查看 OpenFold3 结构预测结果。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[protein-sequence-msa](third_party/google-deepmind/science-skills/skills/protein_sequence_msa/SKILL.md)|将多条蛋白序列提交至 Clustal Omega，获得可用于比较的序列比对。|DeepMind Science|Apache-2.0|

</details>

<details>
<summary><strong>序列检索与格式处理</strong> (19)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[analyze-fasta](third_party/ClawBio/ClawBio/skills/analyze-fasta/SKILL.md)|从核酸或蛋白 FASTA 计算序列指标，输出报告与结构化结果。|ClawBio|MIT|
|[biopython](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/biopython/SKILL.md) ↗|处理 FASTA、GenBank、PDB 等文件，进行序列转换和数据库查询。|VenusFactory2|VenusFactory 非商业|
|[biopython](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/biopython/SKILL.md) ↗|读写序列与多序列比对，解析 FASTA、GenBank、PDB 和系统树。|K-Dense AI|单项条款|
|[molclaw-protein-sequence-retrieve](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-sequence-retrieve/SKILL.md)|获取目标蛋白的氨基酸序列和相关标识符。|MolClaw|MIT|
|[molclaw-sequence-valid-check](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-sequence-valid-check/SKILL.md)|核对蛋白序列中的非标准字符和格式。|MolClaw|MIT|
|[ncbi-datasets](third_party/ClawBio/ClawBio/skills/ncbi-datasets/SKILL.md)|检索基因组组装记录和元数据。|ClawBio|MIT|
|[ncbi-datasets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-datasets-skill/SKILL.md) ↗|检索 NCBI 基因组、组装版本、基因与物种分类信息。|Life Sciences Research|授权未明确|
|[ncbi-datasets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-datasets-skill/SKILL.md) ↗|检索 NCBI 基因组、组装版本、基因与物种分类信息。|Life Sciences Databases|提供方条款|
|[ncbi-sequence-fetch](third_party/google-deepmind/science-skills/skills/ncbi_sequence_fetch/SKILL.md)|根据登录号、基因、物种或文献编号从 NCBI 获取蛋白及核酸序列。|DeepMind Science|Apache-2.0|
|[ncbi_sequence](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/ncbi_sequence/SKILL.md) ↗|按登录号或基因名获取核酸、蛋白 FASTA，查询同源序列和 CDS 翻译结果。|VenusFactory2|VenusFactory 非商业|
|[tooluniverse-sequence-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-sequence-analysis/SKILL.md)|检索序列与同源基因，进行读段质控、比对和覆盖度分析。|ToolUniverse|Apache-2.0|
|[tooluniverse-sequence-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-sequence-retrieval/SKILL.md)|从 NCBI、UniProt 等数据库获取核酸或蛋白序列。|ToolUniverse|Apache-2.0|
|[uniprot](third_party/Mistletoe-git/protein-binder-design-skills/skills/uniprot/SKILL.md)|用本地 PDB 注释核对实验构建体对应的数据库编号。|Protein Binder Design|MIT|
|[uniprot](third_party/adaptyvbio/protein-design-skills/skills/uniprot/SKILL.md)|检索 UniProt 蛋白条目，获取序列、功能描述与交叉引用。|Proteinbase|MIT|
|[uniprot-database](third_party/google-deepmind/science-skills/skills/uniprot_database/SKILL.md)|查询 UniProt 蛋白序列、功能注释、物种与相关数据库编号。|DeepMind Science|Apache-2.0|
|[uniprot-rcsb](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/uniprot-rcsb/SKILL.md)|联合 UniProt 与 RCSB PDB，核对蛋白序列、功能与实验结构的对应关系。|K-Dense · Drug Discovery|MIT|
|[uniprot-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/uniprot-skill/SKILL.md) ↗|检索 UniProt 蛋白条目，获取序列、功能描述与交叉引用。|Life Sciences Research|授权未明确|
|[uniprot-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/uniprot-skill/SKILL.md) ↗|检索 UniProt 蛋白条目，获取序列、功能描述与交叉引用。|Life Sciences Databases|提供方条款|
|[uniprot_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/uniprot_database/SKILL.md) ↗|查询 UniProt 蛋白序列、功能注释、物种与相关数据库编号。|VenusFactory2|VenusFactory 非商业|

</details>

<details>
<summary><strong>同源序列搜索</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ncbi-blast-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-blast-skill/SKILL.md) ↗|通过 NCBI BLAST 查找相似序列，跟踪任务并汇总命中。|Life Sciences Research|授权未明确|
|[protein-sequence-similarity-search](third_party/google-deepmind/science-skills/skills/protein_sequence_similarity_search/SKILL.md)|用 MMseqs2 或 BLAST 搜索同源蛋白序列，并查看命中和比对结果。|DeepMind Science|Apache-2.0|
|[protein_sequence_similarity_search](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_sequence_similarity_search/SKILL.md) ↗|用 MMseqs2 或 BLAST 查找同源序列，并衔接多序列比对。|VenusFactory2|VenusFactory 非商业|
|[scikit-bio](third_party/K-Dense-AI/scientific-agent-skills/skills/scikit-bio/SKILL.md)|处理多序列比对、距离矩阵、系统树和微生物群落多样性。|K-Dense AI|BSD-3-Clause|

</details>

<details>
<summary><strong>结构域与功能注释</strong> (9)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[interpro-database](third_party/google-deepmind/science-skills/skills/interpro_database/SKILL.md)|查询 InterPro 蛋白家族、保守结构域与相关功能。|DeepMind Science|Apache-2.0|
|[interpro_domain_annotation](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/interpro_domain_annotation/SKILL.md) ↗|从 InterPro 获取蛋白家族、结构域和功能位点注释。|VenusFactory2|VenusFactory 非商业|
|[protein-analysis](third_party/devxia/pie-protein-design-skills/skills/protein-analysis/SKILL.md)|分析蛋白序列、结构特征及设计候选质量。|PIE Protein Design|MIT|
|[protein_property_prediction](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_property_prediction/SKILL.md) ↗|计算理化性质、表面与二级结构特征，预测蛋白或残基功能。|VenusFactory2|VenusFactory 非商业|
|[quickgo-database](third_party/google-deepmind/science-skills/skills/quickgo_database/SKILL.md)|查询 GO 注释、功能条目层级与 ECO 证据类型。|DeepMind Science|Apache-2.0|
|[quickgo-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/quickgo-skill/SKILL.md) ↗|查询 GO 术语、基因产物注释及本体层级关系。|Life Sciences Research|授权未明确|
|[quickgo-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/quickgo-skill/SKILL.md) ↗|查询 GO 术语、基因产物注释及本体层级关系。|Life Sciences Databases|提供方条款|
|[tooluniverse-protein-lof-mechanism](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-lof-mechanism/SKILL.md)|从蛋白序列、结构和功能位点解释功能缺失机制。|ToolUniverse|Apache-2.0|
|[tooluniverse-residue-functional-mechanism-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-residue-functional-mechanism-interpretation/SKILL.md)|结合结构、功能域和位点注释解释指定蛋白残基的作用。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>蛋白语言模型</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[esm](third_party/K-Dense-AI/scientific-agent-skills/skills/esm/SKILL.md)|ESM3 补全序列、预测结构，ESMC 提取残基嵌入，ESMFold2 预测三维坐标。|K-Dense AI|MIT|
|[esm](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/esm/SKILL.md)|ESM3 支持序列补全、折叠和逆折叠。指南还介绍 ESMC 的序列嵌入和 ESMFold2 的结构预测。|K-Dense · Drug Discovery|MIT|
|[evolla-llm](third_party/devxia/pie-protein-design-skills/skills/evolla-llm/SKILL.md)|使用 Evolla 对蛋白序列和功能提出自然语言查询。|PIE Protein Design|MIT|
|[proteinbase-esm](third_party/adaptyvbio/protein-design-skills/skills/esm/SKILL.md)|ESMC 和 ESM-2 提供序列嵌入、似然和变体评分。ESMFold2 涉及单链结构预测、复合物预测和结合蛋白设计。|Proteinbase|MIT|
|[venus_finetune_workflow](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/venus_finetune_workflow/SKILL.md) ↗|用带标签的序列数据微调蛋白模型，并在新样本上预测。|VenusFactory2|VenusFactory 非商业|

</details>

<details>
<summary><strong>突变效应与稳定性</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[molclaw-foldx-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-foldx-tool/SKILL.md)|利用 FoldX 比较结构稳定性和突变前后的能量变化。|MolClaw|MIT|
|[protein_engineering_hypothesis](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_engineering_hypothesis/SKILL.md) ↗|结合蛋白功能、结构和文献提出可核对的蛋白质工程假设。|VenusFactory2|VenusFactory 非商业|
|[relso-sequence-optimization](third_party/devxia/pie-protein-design-skills/skills/relso-sequence-optimization/SKILL.md)|在潜在表示空间中搜索目标性质更优的蛋白序列。|PIE Protein Design|MIT|
|[tooluniverse-protein-sae-variant-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-sae-variant-interpretation/SKILL.md)|使用从 ESMC 残基表示中提取的稀疏自编码器特征解读变体效应。|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-predictor-dms-validation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-predictor-dms-validation/SKILL.md)|将预测的变异分数与深度突变扫描实测值对照。|ToolUniverse|Apache-2.0|
|[zero_shot_mutation_workflow](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/zero_shot_mutation_workflow/SKILL.md) ↗|通过蛋白语言模型给单点突变打分，输出排序表和位点热图。|VenusFactory2|VenusFactory 非商业|

</details>

<details>
<summary><strong>酶学与动力学</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[brenda_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/brenda_database/SKILL.md) ↗|在 BRENDA 中检索酶分类、底物和动力学数据。|VenusFactory2|VenusFactory 非商业|
|[rhea-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rhea-skill/SKILL.md) ↗|根据反应名称或编号检索 Rhea 生化反应记录。|Life Sciences Research|授权未明确|
|[rhea-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rhea-skill/SKILL.md) ↗|根据反应名称或编号检索 Rhea 生化反应记录。|Life Sciences Databases|提供方条款|
|[tooluniverse-enzyme-kinetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-enzyme-kinetics/SKILL.md)|分析 Km、Vmax、kcat 和催化效率等酶动力学参数。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>蛋白质序列嵌入</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[esm](third_party/Mistletoe-git/protein-binder-design-skills/skills/esm/SKILL.md)|核对已有 ESM 嵌入与序列标识，解读序列的伪对数似然。|Protein Binder Design|MIT|

</details>

[序列似然评分](https://llm4bio.github.io/skills/?tag=seqscore) · 3 条相关记录归在其他主要任务下。

<details>
<summary><strong>抗体序列分析</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ablang-antibody](third_party/devxia/pie-protein-design-skills/skills/ablang-antibody/SKILL.md)|用 AbLang 补全抗体序列缺失的残基，提取序列嵌入。|PIE Protein Design|MIT|
|[antibody-engineering](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/antibody-engineering/SKILL.md)|进行抗体可变区编号、CDR 注释与序列可开发性评估。|K-Dense · Drug Discovery|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=proteins) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=proteins&rank=stars)

<a name="area-peptides"></a>

## 多肽化学信息学

<details>
<summary><strong>多肽表示与格式</strong> (11)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-biln](skills/peptide-biln/SKILL.md)|使用 BILN-converter 在 BILN 与 HELM 之间双向转换。|LLM4Bio|MIT|
|[peptide-chuckles](skills/peptide-chuckles/SKILL.md)|核对 CHUCKLES 片段边界，重建完整分子。|LLM4Bio|MIT|
|[peptide-cyclicpeptide](skills/peptide-cyclicpeptide/SKILL.md)|读取环肽中的单体及主链以外的连接。|LLM4Bio|MIT|
|[peptide-fasta](skills/peptide-fasta/SKILL.md)|检查天然多肽序列的字符、空记录和重复标识符。|LLM4Bio|MIT|
|[peptide-helm](skills/peptide-helm/SKILL.md)|检查 HELM 表示，将由标准残基组成的单条肽链转换为 SMILES。|LLM4Bio|MIT|
|[peptide-pickapep](skills/peptide-pickapep/SKILL.md)|查看修饰肽或环肽的化学结构。|LLM4Bio|MIT|
|[peptide-pln](skills/peptide-pln/SKILL.md)|解析 Protein Line Notation 中的单体、末端和成环标记。|LLM4Bio|MIT|
|[peptide-pypept](skills/peptide-pypept/SKILL.md)|从 BILN 生成保留立体化学信息的 SMILES。|LLM4Bio|MIT|
|[peptide-selfies](skills/peptide-selfies/SKILL.md)|在 SMILES 与 SELFIES 之间往返转换，核对分子图是否一致。|LLM4Bio|MIT|
|[peptide-smiles](skills/peptide-smiles/SKILL.md)|规范化多肽 SMILES，检查手性中心和立体化学标记。|LLM4Bio|MIT|
|[peptide-sugar-splice](skills/peptide-sugar-splice/SKILL.md)|核对 HELM、PLN 与原子级结构之间的转换结果。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>分子指纹与相似性</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-2dp](skills/peptide-2dp/SKILL.md)|比较药效团特征之间的拓扑距离。|LLM4Bio|MIT|
|[peptide-atom-pair](skills/peptide-atom-pair/SKILL.md)|计算两个多肽结构的原子对指纹。|LLM4Bio|MIT|
|[peptide-ecfp](skills/peptide-ecfp/SKILL.md)|比较两条多肽的 Morgan 指纹，并考虑手性。|LLM4Bio|MIT|
|[peptide-iktos](skills/peptide-iktos/SKILL.md)|比较 Iktos PepTools 中不同层级的多肽图指纹。|LLM4Bio|MIT|
|[peptide-maccs](skills/peptide-maccs/SKILL.md)|比较两条多肽的 MACCS 子结构特征。|LLM4Bio|MIT|
|[peptide-map4](skills/peptide-map4/SKILL.md)|比较多肽结构的 MAP4 MinHash 签名。|LLM4Bio|MIT|
|[peptide-map4c](skills/peptide-map4c/SKILL.md)|用包含手性信息的 MAP 指纹比较多肽立体异构体。|LLM4Bio|MIT|
|[peptide-mcfp](skills/peptide-mcfp/SKILL.md)|对照 NORINE 记录核查单体组成指纹。|LLM4Bio|MIT|
|[peptide-mhfp](skills/peptide-mhfp/SKILL.md)|比较基于 MinHash 的分子指纹。|LLM4Bio|MIT|
|[peptide-msfp](skills/peptide-msfp/SKILL.md)|检查单体指纹能否反映分支、连接类型和成环等拓扑特征。|LLM4Bio|MIT|
|[peptide-mxfp](skills/peptide-mxfp/SKILL.md)|解读大分子扩展原子对指纹之间的距离。|LLM4Bio|MIT|
|[peptide-np-fingerprints](skills/peptide-np-fingerprints/SKILL.md)|在同一批多肽上比较不同天然产物指纹的表现。|LLM4Bio|MIT|
|[peptide-pubchem-fp](skills/peptide-pubchem-fp/SKILL.md)|解读 PubChem 的 881 位结构指纹。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>理化性质与可开发性</strong> (14)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-bbppred](skills/peptide-bbppred/SKILL.md)|解读多肽能否穿过血脑屏障的分类结果。|LLM4Bio|MIT|
|[peptide-camsol](skills/peptide-camsol/SKILL.md)|比较不同 pH 或修饰条件下的溶解性曲线。|LLM4Bio|MIT|
|[peptide-happenn](skills/peptide-happenn/SKILL.md)|解读 HAPPENN 的溶血性评分。|LLM4Bio|MIT|
|[peptide-mahlool](skills/peptide-mahlool/SKILL.md)|读取短肽的溶解性评分。|LLM4Bio|MIT|
|[peptide-pep-calc](skills/peptide-pep-calc/SKILL.md)|为多肽和类肽的质谱峰匹配可能的离子形式。|LLM4Bio|MIT|
|[peptide-pepfunn](skills/peptide-pepfunn/SKILL.md)|计算天然多肽的净电荷，统计违反溶解性和合成经验规则的次数。|LLM4Bio|MIT|
|[peptide-pepmnet](skills/peptide-pepmnet/SKILL.md)|复核 PepMNet 对色谱保留行为的预测。|LLM4Bio|MIT|
|[peptide-pepsysco](skills/peptide-pepsysco/SKILL.md)|对照已完成的合成记录，解读多肽合成成功与否的预测。|LLM4Bio|MIT|
|[peptide-peptidebert](skills/peptide-peptidebert/SKILL.md)|分别查看溶血性、溶解性或抗非特异性吸附的预测分数。|LLM4Bio|MIT|
|[peptide-peptideclm](skills/peptide-peptideclm/SKILL.md)|核查 PeptideCLM 对环肽通透性的预测。|LLM4Bio|MIT|
|[peptide-pichemist](skills/peptide-pichemist/SKILL.md)|根据可电离基团估算多肽的等电点。|LLM4Bio|MIT|
|[peptide-rdkit](skills/peptide-rdkit/SKILL.md)|计算分子式、精确质量、平均质量、拓扑极性表面积和氢键供受体数。|LLM4Bio|MIT|
|[peptide-stapep](skills/peptide-stapep/SKILL.md)|核对订书肽的侧链桥连位置和拓扑，检查通透性分析的输入。|LLM4Bio|MIT|
|[peptide-toxinpred3](skills/peptide-toxinpred3/SKILL.md)|核对毒性分类标签，统计有预测结果的样本比例。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>特征与嵌入</strong> (10)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-chemberta](skills/peptide-chemberta/SKILL.md)|核对 ChemBERTa 分词后的长度，检查多肽 SMILES 是否被截断。|LLM4Bio|MIT|
|[peptide-esm](skills/peptide-esm/SKILL.md)|用 ESM-2 将多肽序列转换为逐残基嵌入向量。|LLM4Bio|MIT|
|[peptide-fegs](skills/peptide-fegs/SKILL.md)|核对从蛋白质或多肽序列计算的 FEGS 数值特征。|LLM4Bio|MIT|
|[peptide-molformer](skills/peptide-molformer/SKILL.md)|检查 MoLFormer 为多肽 SMILES 生成的向量表示。|LLM4Bio|MIT|
|[peptide-pdaug](skills/peptide-pdaug/SKILL.md)|查看 Galaxy 中 PDAUG 计算多肽描述符的流程。|LLM4Bio|MIT|
|[peptide-pepland](skills/peptide-pepland/SKILL.md)|提取非标准多肽的异构图嵌入向量。|LLM4Bio|MIT|
|[peptide-profet](skills/peptide-profet/SKILL.md)|检查 ProFET 从短肽序列计算的特征。|LLM4Bio|MIT|
|[peptide-protbert](skills/peptide-protbert/SKILL.md)|核对 ProtBERT 蛋白质语言模型输出的逐残基嵌入。|LLM4Bio|MIT|
|[peptide-prott5](skills/peptide-prott5/SKILL.md)|用 ProtT5 编码器提取多肽序列的逐残基表示。|LLM4Bio|MIT|
|[peptide-pyfeat](skills/peptide-pyfeat/SKILL.md)|从 FASTA 文件中提取蛋白质特征。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>机器学习与评估</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-ahp-xgb](skills/peptide-ahp-xgb/SKILL.md)|查看 XGBoost 对食源性降压肽的评估方法。|LLM4Bio|MIT|
|[peptide-antibp2](skills/peptide-antibp2/SKILL.md)|复核已发表的 AntiBP2 支持向量机分类结果。|LLM4Bio|MIT|
|[peptide-autopeptideml](skills/peptide-autopeptideml/SKILL.md)|复核自定义多肽分类任务的数据划分和评估流程。|LLM4Bio|MIT|
|[peptide-avp-rf](skills/peptide-avp-rf/SKILL.md)|复核随机森林对抗病毒肽的分类评测。|LLM4Bio|MIT|
|[peptide-dengue-knn](skills/peptide-dengue-knn/SKILL.md)|复核登革热相关肽研究中 k 近邻与随机森林的对比结果。|LLM4Bio|MIT|
|[peptide-kmeans](skills/peptide-kmeans/SKILL.md)|按描述符对多肽聚类，从每一类中选出最接近聚类中心的实际样本。|LLM4Bio|MIT|
|[peptide-lstm](skills/peptide-lstm/SKILL.md)|区分抗菌肽和降压肽两项 LSTM 评测的任务与指标。|LLM4Bio|MIT|
|[peptide-pca](skills/peptide-pca/SKILL.md)|将多肽描述符降至前两个主成分，查看各自解释的方差比例。|LLM4Bio|MIT|
|[peptide-pepcnn](skills/peptide-pepcnn/SKILL.md)|辨别 PepCNN 代码库的残基级预测与 Pep-CNN 论文的整肽分类任务。|LLM4Bio|MIT|
|[peptide-pu-peptides](skills/peptide-pu-peptides/SKILL.md)|评估仅有正例和未标注样本时的多肽分类结果。|LLM4Bio|MIT|
|[peptide-tox-nb](skills/peptide-tox-nb/SKILL.md)|复核朴素贝叶斯模型对多肽毒性的评估结果。|LLM4Bio|MIT|
|[peptide-tsne](skills/peptide-tsne/SKILL.md)|把高维描述符投影到二维平面，观察哪些多肽互为近邻。|LLM4Bio|MIT|
|[peptide-unidl4biopep](skills/peptide-unidl4biopep/SKILL.md)|核对 ESM-2 特征与 UniDL4BioPep 卷积网络的输入是否匹配。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>多肽设计结果分析</strong> (15)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-gandalf](skills/peptide-gandalf/SKILL.md)|复核 GANDALF 生成肿瘤靶向肽的记录。|LLM4Bio|MIT|
|[peptide-helm-gpt](skills/peptide-helm-gpt/SKILL.md)|检查生成的 HELM 表达式是否完整，统计有评分的样本比例。|LLM4Bio|MIT|
|[peptide-lstm-pep](skills/peptide-lstm-pep/SKILL.md)|按迭代轮次追踪样本标识。|LLM4Bio|MIT|
|[peptide-menten](skills/peptide-menten/SKILL.md)|查看平台导出的大环分子设计结果。|LLM4Bio|MIT|
|[peptide-momdtdsrl](skills/peptide-momdtdsrl/SKILL.md)|核查以特定目标优化多肽序列时的奖励变化记录。|LLM4Bio|MIT|
|[peptide-pandoragan](skills/peptide-pandoragan/SKILL.md)|衡量已有 PandoraGAN 输出的序列多样性。|LLM4Bio|MIT|
|[peptide-pdga](skills/peptide-pdga/SKILL.md)|核查多肽遗传算法结果中的拓扑结构和距离指标。|LLM4Bio|MIT|
|[peptide-pepdiffusion](skills/peptide-pepdiffusion/SKILL.md)|追踪潜空间中的记录与解码后序列的对应关系。|LLM4Bio|MIT|
|[peptide-pepinvent](skills/peptide-pepinvent/SKILL.md)|核查补全后的多肽是否保留固定片段及预期的闭环连接。|LLM4Bio|MIT|
|[peptide-peptide-gpt](skills/peptide-peptide-gpt/SKILL.md)|核对生成结果与条件标签的对应关系。|LLM4Bio|MIT|
|[peptide-peptune](skills/peptide-peptune/SKILL.md)|核对多目标评估中各项指标的结果。|LLM4Bio|MIT|
|[peptide-prot-diff](skills/peptide-prot-diff/SKILL.md)|核对 ProT-Diff 各阶段的样本数，追踪样本来源。|LLM4Bio|MIT|
|[peptide-proteinstudio](skills/peptide-proteinstudio/SKILL.md)|复核含非标准氨基酸的多肽模拟结果。|LLM4Bio|MIT|
|[peptide-reinvent](skills/peptide-reinvent/SKILL.md)|比较 REINVENT 与 PepINVENT 的运行记录，追踪结果差异。|LLM4Bio|MIT|
|[peptide-vae](skills/peptide-vae/SKILL.md)|核查多肽变分自编码器的输出表。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>多肽比对与构效关系</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-alignment](skills/peptide-alignment/SKILL.md)|进行全局序列比对，计算 Levenshtein 编辑距离。|LLM4Bio|MIT|
|[peptide-blast](skills/peptide-blast/SKILL.md)|查找与短肽查询序列局部匹配的片段。|LLM4Bio|MIT|
|[peptide-datagrok](skills/peptide-datagrok/SKILL.md)|将序列比对中的位置与活性数据关联。|LLM4Bio|MIT|
|[peptide-hmm](skills/peptide-hmm/SKILL.md)|从多肽的多序列比对结果构建隐马尔可夫模型（Profile HMM）。|LLM4Bio|MIT|
|[peptide-lead-discovery](skills/peptide-lead-discovery/SKILL.md)|关联多肽序列及其化学结构。|LLM4Bio|MIT|
|[peptide-livedesign](skills/peptide-livedesign/SKILL.md)|在 LiveDesign 中比较大环分子。|LLM4Bio|MIT|
|[peptide-pepsea](skills/peptide-pepsea/SKILL.md)|比对用 HELM 表示的修饰肽序列。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>参考数据集</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[peptide-bfd](skills/peptide-bfd/SKILL.md)|追溯用于蛋白质模型预训练的 BFD 数据来源。|LLM4Bio|MIT|
|[peptide-norine](skills/peptide-norine/SKILL.md)|查询非核糖体肽的结构和单体记录。|LLM4Bio|MIT|
|[peptide-uniref](skills/peptide-uniref/SKILL.md)|核查序列所属的 UniRef 聚类及其来源。|LLM4Bio|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=peptides) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=peptides&rank=stars)

<a name="area-genomics"></a>

## 测序与基因组

<details>
<summary><strong>测序质控与预处理</strong> (9)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bioqc-mcp](third_party/ClawBio/ClawBio/skills/bioqc-mcp/SKILL.md)|汇总测序质量控制结果并生成可视化图表。|ClawBio|MIT|
|[multiqc-reporter](third_party/ClawBio/ClawBio/skills/multiqc-reporter/SKILL.md)|解析 MultiQC 多样本质量报告，汇总关键异常。|ClawBio|MIT|
|[ngs-bcl-to-fastq](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bcl-to-fastq/SKILL.md) ↗|整理 BCL 到 FASTQ 的数据转换与样本拆分。|NGS Analysis|授权未明确|
|[ngs-fastq-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-fastq-qc/SKILL.md) ↗|汇总测序质量、接头和读段特征，检查 FASTQ 是否适合后续分析。|NGS Analysis|授权未明确|
|[ngs-quality-control](third_party/awslabs/hcls-agent-skills/skills/ngs-quality-control/SKILL.md)|汇总短读长测序质量、接头和覆盖度检查。|AWS HCLS|MIT-0|
|[sample-qc-triage](third_party/ClawBio/ClawBio/skills/sample-qc-triage/SKILL.md)|汇总样本身份、污染和批次质量检查。|ClawBio|MIT|
|[seq-wrangler](third_party/ClawBio/ClawBio/skills/seq-wrangler/SKILL.md)|整理测序读段质控、比对和 BAM 文件处理结果。|ClawBio|MIT|
|[seqtk-downsample](third_party/ClawBio/ClawBio/skills/seqtk-downsample/SKILL.md)|对单端或双端 FASTQ 文件进行可复现的随机抽样。|ClawBio|MIT|
|[tooluniverse-fastq-qc](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-fastq-qc/SKILL.md)|汇总测序质量、接头和读段特征，检查 FASTQ 是否适合后续分析。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>读段比对与覆盖度</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[genomics-workflow-acceleration](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/genomics-workflow-acceleration/SKILL.md)|评估基因组计算耗时与成本，选择适用的 Parabricks 加速方法。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[igv-validator](third_party/ClawBio/ClawBio/skills/igv-validator/SKILL.md)|借助 IGV 图像和测序比对证据复查变异。|ClawBio|MIT|
|[parabricks](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/parabricks/SKILL.md)|在 GPU 上运行基因组读段处理、比对与变异检测流程。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[pysam](third_party/K-Dense-AI/scientific-agent-skills/skills/pysam/SKILL.md)|用 HTSlib 的 Python 接口读写比对文件和已有变异记录。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>基因组组装与评估</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[busco-assessor](third_party/ClawBio/ClawBio/skills/busco-assessor/SKILL.md)|用 BUSCO 评估基因组或转录组组装的完整性。|ClawBio|MIT|
|[genome-build-check](third_party/ClawBio/ClawBio/skills/genome-build-check/SKILL.md)|根据 VCF 头信息、坐标与染色体长度核对参考组装版本。|ClawBio|MIT|

</details>

<details>
<summary><strong>基因与基因组注释</strong> (10)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ensembl-database](third_party/google-deepmind/science-skills/skills/ensembl_database/SKILL.md)|查询 Ensembl 中的基因、转录本、同源关系和变异。|DeepMind Science|Apache-2.0|
|[ensembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ensembl-skill/SKILL.md) ↗|检索 Ensembl 的基因组、基因及转录本注释。|Life Sciences Research|授权未明确|
|[ensembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ensembl-skill/SKILL.md) ↗|检索 Ensembl 的基因组、基因及转录本注释。|Life Sciences Databases|提供方条款|
|[genome-compare](third_party/ClawBio/ClawBio/skills/genome-compare/SKILL.md)|对比个人基因组与参考样本的遗传特征和祖源。|ClawBio|MIT|
|[genome-match](third_party/ClawBio/ClawBio/skills/genome-match/SKILL.md)|比较 Genomebook 模拟群体中不同配对的遗传相容性。|ClawBio|MIT|
|[genomic-intelligence](third_party/K-Dense-AI/scientific-agent-skills/skills/genomic-intelligence/SKILL.md)|通过 DNA 语言模型预测调控特征、基因结构和表达。|K-Dense AI|MIT|
|[gget](third_party/K-Dense-AI/scientific-agent-skills/skills/gget/SKILL.md)|查询基因组、转录本、基因与蛋白数据库信息。|K-Dense AI|BSD-2-Clause|
|[gi-annotation](third_party/ClawBio/ClawBio/skills/gi-annotation/SKILL.md)|根据 DNA 序列预测基因、外显子和转录本结构。|ClawBio|MIT|
|[ncbi_gene](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/ncbi_gene/SKILL.md) ↗|按基因名或编号获取 NCBI Gene 记录与功能注释。|VenusFactory2|VenusFactory 非商业|
|[ucsc-conservation-and-tfbs](third_party/google-deepmind/science-skills/skills/ucsc_conservation_and_tfbs/SKILL.md)|查询 UCSC 基因组浏览器中的保守性评分和转录因子结合位点。|DeepMind Science|Apache-2.0|

</details>

<details>
<summary><strong>变异检测与分型</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[nfcore-sarek-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-sarek-wrapper/SKILL.md)|组织 nf-core/sarek 的基因组变异分析任务。|ClawBio|MIT|
|[ngs-dna-germline-variants](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-germline-variants/SKILL.md) ↗|整理和解释生殖系遗传变异检测结果。|NGS Analysis|授权未明确|
|[ngs-dna-somatic-variants](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-somatic-variants/SKILL.md) ↗|整理和解释体细胞变异检测结果。|NGS Analysis|授权未明确|
|[ngs-dna-umi-panel-variants](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-umi-panel-variants/SKILL.md) ↗|核对含 UMI 的靶向测序面板变异分析任务。|NGS Analysis|授权未明确|
|[ngs-dna-variant-calling](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-variant-calling/SKILL.md) ↗|管理 DNA 测序中的变异检测分析。|NGS Analysis|授权未明确|
|[variant-calling](third_party/awslabs/hcls-agent-skills/skills/variant-calling/SKILL.md)|从短读长测序数据中检测胚系和体细胞短变异。|AWS HCLS|MIT-0|

</details>

<details>
<summary><strong>变异注释与解读</strong> (29)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alphagenome-variant-impact-score](third_party/google-deepmind/science-skills/skills/alphagenome_variant_impact_score/SKILL.md)|用 AlphaGenome 变异影响评分（AVI）注释变异，比较其预测调控效应。|DeepMind Science|Apache-2.0|
|[civic-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/civic-skill/SKILL.md) ↗|查询 CIViC 关于肿瘤变异临床意义的证据。|Life Sciences Research|授权未明确|
|[civic-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/civic-skill/SKILL.md) ↗|查询 CIViC 关于肿瘤变异临床意义的证据。|Life Sciences Databases|提供方条款|
|[clinical-variant-prioritizer](third_party/ClawBio/ClawBio/skills/clinical-variant-prioritizer/SKILL.md)|整合临床和基因组证据，对候选变异排序。|ClawBio|MIT|
|[clinical-variant-reporter](third_party/ClawBio/ClawBio/skills/clinical-variant-reporter/SKILL.md)|整理临床变异、注释及解释报告。|ClawBio|MIT|
|[clinvar-database](third_party/google-deepmind/science-skills/skills/clinvar_database/SKILL.md)|检索 ClinVar 的变异解释、证据和审查状态。|DeepMind Science|Apache-2.0|
|[clinvar-variation-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinvar-variation-skill/SKILL.md) ↗|按变异标识查询 ClinVar 的临床分类与记录。|Life Sciences Research|授权未明确|
|[clinvar-variation-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinvar-variation-skill/SKILL.md) ↗|按变异标识查询 ClinVar 的临床分类与记录。|Life Sciences Databases|提供方条款|
|[dbsnp-database](third_party/google-deepmind/science-skills/skills/dbsnp_database/SKILL.md)|从 dbSNP 查询 rs 编号、等位基因和基因组位置。|DeepMind Science|Apache-2.0|
|[eva-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eva-skill/SKILL.md) ↗|查询欧洲变异档案库的遗传变异记录。|Life Sciences Research|授权未明确|
|[eva-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eva-skill/SKILL.md) ↗|查询欧洲变异档案库的遗传变异记录。|Life Sciences Databases|提供方条款|
|[folklore-variant-evidence](third_party/K-Dense-AI/scientific-agent-skills/skills/folklore-variant-evidence/SKILL.md)|调查遗传变异的证据与可追溯记录。|K-Dense AI|MIT|
|[genomic-variant-interpretation](third_party/awslabs/hcls-agent-skills/skills/genomic-variant-interpretation/SKILL.md)|整理基因组变异的临床意义和功能证据。|AWS HCLS|MIT-0|
|[gnomad-database](third_party/google-deepmind/science-skills/skills/gnomad_database/SKILL.md)|查询 gnomAD 的人群等位基因频率及基因约束。|DeepMind Science|Apache-2.0|
|[gnomad-graphql-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gnomad-graphql-skill/SKILL.md) ↗|用 GraphQL 查询 gnomAD 人群频率、基因约束及变异信息。|Life Sciences Research|授权未明确|
|[gnomad-graphql-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gnomad-graphql-skill/SKILL.md) ↗|用 GraphQL 查询 gnomAD 人群频率、基因约束及变异信息。|Life Sciences Databases|提供方条款|
|[ncbi_clinvar](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/ncbi_clinvar/SKILL.md) ↗|从 ClinVar 查询变异的临床意义和证据。|VenusFactory2|VenusFactory 非商业|
|[rare-high-impact-variants](third_party/ClawBio/ClawBio/skills/rare-high-impact-variants/SKILL.md)|在变异数据中筛选低频、高影响的候选变异。|ClawBio|MIT|
|[tooluniverse-acmg-variant-classification](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-acmg-variant-classification/SKILL.md)|按 ACMG/AMP 规则逐项整理胚系变异的致病性证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-cancer-variant-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cancer-variant-interpretation/SKILL.md)|解释肿瘤变异的功能、临床证据与潜在治疗关联。|ToolUniverse|Apache-2.0|
|[tooluniverse-regulatory-variant-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-regulatory-variant-analysis/SKILL.md)|根据调控元件和表达证据解读非编码变异。|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-analysis/SKILL.md)|从变异数据中筛选有研究价值的位点并汇总证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-functional-annotation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-functional-annotation/SKILL.md)|结合人群频率、结构及临床数据库解释蛋白变异。|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-interpretation/SKILL.md)|整合群体频率、临床数据库和功能研究，解读遗传变异。|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-to-mechanism](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-to-mechanism/SKILL.md)|从变异追踪调控环境、相关基因、分子通路和表型。|ToolUniverse|Apache-2.0|
|[variant-annotation](third_party/ClawBio/ClawBio/skills/variant-annotation/SKILL.md)|汇总遗传变异的功能、频率及临床注释。|ClawBio|MIT|
|[vcf-annotator](third_party/ClawBio/ClawBio/skills/vcf-annotator/SKILL.md)|为 VCF 记录补充基因和功能注释。|ClawBio|MIT|
|[wes-clinical-report-en](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/wes-clinical-report-en/SKILL.md) ↗|根据全外显子组结果生成英文临床研究报告。|ClawBio|专有|
|[wes-clinical-report-es](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/wes-clinical-report-es/SKILL.md) ↗|根据全外显子组结果生成西班牙语临床研究报告。|ClawBio|专有|

</details>

<details>
<summary><strong>结构变异与拷贝数</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cnv-acmg-classifier](third_party/ClawBio/ClawBio/skills/cnv-acmg-classifier/SKILL.md)|按 ACMG 框架评估拷贝数变异证据。|ClawBio|MIT|
|[tooluniverse-structural-variant-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-structural-variant-analysis/SKILL.md)|解读缺失、重复、倒位和易位等较大尺度的基因组变异。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>长读长与泛基因组</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[pacsomatic](third_party/K-Dense-AI/scientific-agent-skills/skills/pacsomatic/SKILL.md)|整理 PacBio HiFi 长读长肿瘤与正常样本配对的体细胞变异分析任务。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>核酸基础模型</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[codonfm-embed](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-embed/SKILL.md)|用 CodonFM Encodon 提取编码序列的密码子级表征。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[codonfm-finetune](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-finetune/SKILL.md)|用带标签的编码序列或变异数据微调 CodonFM Encodon 模型。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[codonfm-score](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-score/SKILL.md)|用 CodonFM Encodon 的掩码密码子概率为编码区变异评分。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[evo2-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/evo2-nim/SKILL.md)|通过 Evo 2 服务进行核酸序列建模和变异评分。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|

</details>

<details>
<summary><strong>基因组区间运算</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[geniml](third_party/K-Dense-AI/scientific-agent-skills/skills/geniml/SKILL.md)|为 Region2Vec 或 scEmbed 的基因组区间嵌入检查 BED 区域与参考区间集合。|K-Dense AI|MIT|
|[genomic-coordinates](third_party/K-Dense-AI/scientific-agent-skills/skills/genomic-coordinates/SKILL.md)|转换基因组区间坐标，识别参考组装版本或序列名称不一致的问题。|K-Dense AI|MIT|
|[gtars](third_party/K-Dense-AI/scientific-agent-skills/skills/gtars/SKILL.md)|用 Gtars 比较基因组区间集合，统计重叠和覆盖度，并将区域编码为词元。|K-Dense AI|MIT|
|[polars-bio](third_party/K-Dense-AI/scientific-agent-skills/skills/polars-bio/SKILL.md)|用 Polars 计算基因组区间重叠、最近邻与覆盖度，并转换基因组文件格式。|K-Dense AI|Apache-2.0|
|[polars-bio](third_party/ClawBio/ClawBio/skills/polars-bio/SKILL.md)|用 Polars 计算基因组区间重叠、最近邻与覆盖度，并转换基因组文件格式。|ClawBio|Apache-2.0|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=genomics) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=genomics&rank=stars)

<a name="area-genetics"></a>

## 遗传与群体进化

<details>
<summary><strong>GWAS 与精细定位</strong> (29)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[biobankjapan-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biobankjapan-phewas-skill/SKILL.md) ↗|查询日本生物样本库的变异与多表型关联。|Life Sciences Research|授权未明确|
|[biobankjapan-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biobankjapan-phewas-skill/SKILL.md) ↗|查询日本生物样本库的变异与多表型关联。|Life Sciences Databases|提供方条款|
|[epigraphdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/epigraphdb-skill/SKILL.md) ↗|查询 EpiGraphDB 的流行病学关联和因果证据。|Life Sciences Research|授权未明确|
|[epigraphdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/epigraphdb-skill/SKILL.md) ↗|查询 EpiGraphDB 的流行病学关联和因果证据。|Life Sciences Databases|提供方条款|
|[fine-mapping](third_party/ClawBio/ClawBio/skills/fine-mapping/SKILL.md)|从关联统计信号中定位候选因果变异。|ClawBio|MIT|
|[finngen-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/finngen-phewas-skill/SKILL.md) ↗|检索 FinnGen 的变异与多种疾病表型关联。|Life Sciences Research|授权未明确|
|[finngen-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/finngen-phewas-skill/SKILL.md) ↗|检索 FinnGen 的变异与多种疾病表型关联。|Life Sciences Databases|提供方条款|
|[genebass-gene-burden-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/genebass-gene-burden-skill/SKILL.md) ↗|检索 Genebass 基因负荷检验与表型关联结果。|Life Sciences Research|授权未明确|
|[genebass-gene-burden-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/genebass-gene-burden-skill/SKILL.md) ↗|检索 Genebass 基因负荷检验与表型关联结果。|Life Sciences Databases|提供方条款|
|[gwas-catalog-region-fetch](third_party/ClawBio/ClawBio/skills/gwas-catalog-region-fetch/SKILL.md)|按染色体区间提取 GWAS Catalog 关联记录。|ClawBio|MIT|
|[gwas-catalog-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gwas-catalog-skill/SKILL.md) ↗|检索 GWAS Catalog 的研究、性状、关联、变异和基因座。|Life Sciences Research|授权未明确|
|[gwas-catalog-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gwas-catalog-skill/SKILL.md) ↗|检索 GWAS Catalog 的研究、性状、关联、变异和基因座。|Life Sciences Databases|提供方条款|
|[gwas-lookup](third_party/ClawBio/ClawBio/skills/gwas-lookup/SKILL.md)|跨多个遗传数据库核对变异、性状和表达关联。|ClawBio|MIT|
|[gwas-pipeline](third_party/ClawBio/ClawBio/skills/gwas-pipeline/SKILL.md)|汇总全基因组关联研究的质控、关联统计和图表。|ClawBio|MIT|
|[gwas-prs](third_party/ClawBio/ClawBio/skills/gwas-prs/SKILL.md)|利用 PGS Catalog 和基因型数据计算多基因评分。|ClawBio|MIT|
|[gwas-sumstats-harmonize](third_party/ClawBio/ClawBio/skills/gwas-sumstats-harmonize/SKILL.md)|统一 GWAS 汇总统计中的等位基因、坐标和效应方向。|ClawBio|MIT|
|[locus-to-gene-mapper-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/locus-to-gene-mapper-skill/SKILL.md) ↗|结合共定位、表达和基因负荷证据，为 GWAS 位点匹配候选基因。|Life Sciences Research|授权未明确|
|[snp-phewas](third_party/ClawBio/ClawBio/skills/snp-phewas/SKILL.md)|跨多种表型检查指定 SNP 的遗传关联。|ClawBio|MIT|
|[tooluniverse-gene-disease-association](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-disease-association/SKILL.md)|汇总基因与疾病的遗传学关联及证据强度。|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-drug-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-drug-discovery/SKILL.md)|从 GWAS 关联区域追踪候选药物靶点和重定位线索。|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-finemapping](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-finemapping/SKILL.md)|对 GWAS 关联区域进行精细定位，比较候选因果变异。|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-snp-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-snp-interpretation/SKILL.md)|整合关联、连锁不平衡、eQTL 和临床注释，解释 GWAS 变异。|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-study-explorer](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-study-explorer/SKILL.md)|从 GWAS 研究和性状中追踪关联位点与样本信息。|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-trait-to-gene](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-trait-to-gene/SKILL.md)|综合遗传学和功能证据，将性状关联信号映射到候选基因。|ToolUniverse|Apache-2.0|
|[tooluniverse-phewas](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-phewas/SKILL.md)|检索单个变异或基因在多个表型中的关联。|ToolUniverse|Apache-2.0|
|[tpmi-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/tpmi-phewas-skill/SKILL.md) ↗|检索台湾精准医疗队列中单个变异的多表型关联。|Life Sciences Research|授权未明确|
|[tpmi-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/tpmi-phewas-skill/SKILL.md) ↗|检索台湾精准医疗队列中单个变异的多表型关联。|Life Sciences Databases|提供方条款|
|[ukb-topmed-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ukb-topmed-phewas-skill/SKILL.md) ↗|检索 UK Biobank 和 TOPMed 的变异表型关联结果。|Life Sciences Research|授权未明确|
|[ukb-topmed-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ukb-topmed-phewas-skill/SKILL.md) ↗|检索 UK Biobank 和 TOPMed 的变异表型关联结果。|Life Sciences Databases|提供方条款|

</details>

<details>
<summary><strong>QTL 与共定位</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[eqtl-catalogue-region-fetch](third_party/ClawBio/ClawBio/skills/eqtl-catalogue-region-fetch/SKILL.md)|提取指定基因组区间内的顺式 eQTL 汇总统计量。|ClawBio|MIT|
|[eqtl-catalogue-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eqtl-catalogue-skill/SKILL.md) ↗|查询不同组织和细胞中的表达数量性状位点。|Life Sciences Research|授权未明确|
|[eqtl-catalogue-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eqtl-catalogue-skill/SKILL.md) ↗|查询不同组织和细胞中的表达数量性状位点。|Life Sciences Databases|提供方条款|
|[gtex-eqtl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gtex-eqtl-skill/SKILL.md) ↗|在 GTEx 查询变异对不同组织基因表达的关联。|Life Sciences Research|授权未明确|
|[gtex-eqtl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gtex-eqtl-skill/SKILL.md) ↗|在 GTEx 查询变异对不同组织基因表达的关联。|Life Sciences Databases|提供方条款|
|[locuscompare-region-render](third_party/ClawBio/ClawBio/skills/locuscompare-region-render/SKILL.md)|对齐展示 GWAS 和 QTL 的区域关联及共定位证据。|ClawBio|MIT|

</details>

<details>
<summary><strong>多基因风险评分</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ancestry-risk-profiler](third_party/ClawBio/ClawBio/skills/ancestry-risk-profiler/SKILL.md)|估计遗传祖源，并解释其对多基因风险分析的影响。|ClawBio|MIT|
|[just-prs-mcp](third_party/ClawBio/ClawBio/skills/just-prs-mcp/SKILL.md)|结合证据等级解释 VCF 或全基因组数据中的多基因评分。|ClawBio|MIT|
|[prs-abstain](third_party/ClawBio/ClawBio/skills/prs-abstain/SKILL.md)|识别证据不足、应暂缓解释的多基因评分结果。|ClawBio|MIT|
|[prs-applicability-gate](third_party/ClawBio/ClawBio/skills/prs-applicability-gate/SKILL.md)|根据人群匹配和数据质量评估多基因评分的适用性。|ClawBio|MIT|
|[tooluniverse-polygenic-risk-score](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-polygenic-risk-score/SKILL.md)|计算并解读多基因风险评分，检查人群适用性。|ToolUniverse|Apache-2.0|
|[wgs-prs](third_party/ClawBio/ClawBio/skills/wgs-prs/SKILL.md)|整理从全基因组数据、变异质控到多基因评分的分析。|ClawBio|MIT|

</details>

<details>
<summary><strong>孟德尔随机化</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[mendelian-randomisation](third_party/ClawBio/ClawBio/skills/mendelian-randomisation/SKILL.md)|从汇总统计开展孟德尔随机化，检查工具变量和敏感性结果。|ClawBio|MIT|
|[tooluniverse-mendelian-randomization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-mendelian-randomization/SKILL.md)|利用遗传工具变量评估暴露与结局之间的因果关联。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>人群遗传与祖源</strong> (10)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[archaic-introgression](third_party/ClawBio/ClawBio/skills/archaic-introgression/SKILL.md)|分析现代基因组中的古人类遗传渗入信号。|ClawBio|MIT|
|[claw-ancestry-pca](third_party/ClawBio/ClawBio/skills/claw-ancestry-pca/SKILL.md)|参考人群基因组数据，通过主成分分析研究祖源结构。|ClawBio|MIT|
|[dnasp](third_party/ClawBio/ClawBio/skills/dnasp/SKILL.md)|根据比对后的 DNA 或多样本 VCF 分析遗传多样性。|ClawBio|MIT|
|[equity-scorer](third_party/ClawBio/ClawBio/skills/equity-scorer/SKILL.md)|从变异或祖源数据评估样本群体多样性和代表性。|ClawBio|MIT|
|[ld-1000g-region-compute](third_party/ClawBio/ClawBio/skills/ld-1000g-region-compute/SKILL.md)|在千人基因组参考人群中计算指定区域的连锁不平衡。|ClawBio|MIT|
|[onekgpd](third_party/K-Dense-AI/scientific-agent-skills/skills/onekgpd/SKILL.md)|在千人基因组项目中查询个体层面的基因型和样本信息。|K-Dense AI|MIT|
|[recombinator](third_party/ClawBio/ClawBio/skills/recombinator/SKILL.md)|模拟亲本基因组间的重组与遗传传递。|ClawBio|MIT|
|[tooluniverse-population-genetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-population-genetics/SKILL.md)|比较人群等位基因频率、遗传分化和平衡检验结果。|ToolUniverse|Apache-2.0|
|[tooluniverse-population-genetics-1000genomes](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-population-genetics-1000genomes/SKILL.md)|结合千人基因组计划数据比较人群遗传差异。|ToolUniverse|Apache-2.0|
|[ukb-navigator](third_party/ClawBio/ClawBio/skills/ukb-navigator/SKILL.md)|按语义检索 UK Biobank 数据字段及相关论文。|ClawBio|MIT|

</details>

<details>
<summary><strong>系统发育与比较基因组</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[etetoolkit](third_party/K-Dense-AI/scientific-agent-skills/skills/etetoolkit/SKILL.md)|用 ETE 解析、比较和展示系统发育树。|K-Dense AI|GPL-3.0-or-later|
|[fastreer](third_party/ClawBio/ClawBio/skills/fastreer/SKILL.md)|从 VCF 或 FASTA 计算系统发育距离矩阵和进化树。|ClawBio|GPL-3.0|
|[phylogenetics](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/phylogenetics/SKILL.md) ↗|使用 MAFFT 进行多序列比对，以 IQ-TREE 或 FastTree 构树并查看分支支持度。|K-Dense AI|授权未明确|
|[phylogenetics-builder](third_party/ClawBio/ClawBio/skills/phylogenetics-builder/SKILL.md)|从序列比对、修剪和模型选择，到最大似然系统树推断。|ClawBio|MIT|
|[tooluniverse-comparative-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-comparative-genomics/SKILL.md)|对比物种间的同源基因、基因组特征与进化关系。|ToolUniverse|Apache-2.0|
|[tooluniverse-phylogenetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-phylogenetics/SKILL.md)|用 Clustal Omega、MUSCLE 或 MAFFT 比对序列，构建 NJ 或 UPGMA 系统发育树。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>罕见病遗传</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[rare-disease-rnaseq](third_party/ClawBio/ClawBio/skills/rare-disease-rnaseq/SKILL.md)|借助 RNA 测序结果分析罕见病候选基因及异常表达。|ClawBio|MIT|
|[tooluniverse-rare-disease-diagnosis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-rare-disease-diagnosis/SKILL.md)|汇总罕见病表型、鉴别诊断和遗传学文献。|ToolUniverse|Apache-2.0|
|[tooluniverse-rare-disease-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-rare-disease-genomics/SKILL.md)|分析罕见病候选基因、变异及表型证据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>药物基因组学</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[clinpgx](third_party/ClawBio/ClawBio/skills/clinpgx/SKILL.md)|检索 ClinPGx 的基因与药物关联证据。|ClawBio|MIT|
|[drug-photo](third_party/ClawBio/ClawBio/skills/drug-photo/SKILL.md)|识别用药图片并关联已有药物基因组信息。|ClawBio|MIT|
|[nutrigx](third_party/ClawBio/ClawBio/skills/nutrigx/SKILL.md)|整理营养与遗传变异之间的研究证据。|ClawBio|MIT|
|[pharmgkb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pharmgkb-skill/SKILL.md) ↗|检索药物与基因变异、代谢及疗效的关联信息。|Life Sciences Research|授权未明确|
|[pharmgkb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pharmgkb-skill/SKILL.md) ↗|检索药物与基因变异、代谢及疗效的关联信息。|Life Sciences Databases|提供方条款|
|[pharmgx-reporter](third_party/ClawBio/ClawBio/skills/pharmgx-reporter/SKILL.md)|将个人遗传数据中的药物基因组学信息整理成报告。|ClawBio|MIT|
|[tooluniverse-pharmacogenomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pharmacogenomics/SKILL.md)|研究基因变异与药物疗效、代谢及不良反应的关联。|ToolUniverse|Apache-2.0|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=genetics) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=genetics&rank=stars)

<a name="area-transcriptomics"></a>

## 转录与表观组

<details>
<summary><strong>RNA-seq 与差异表达</strong> (12)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bulk-rnaseq](third_party/ssinder/bioinformatics-agent-skills/skills/bulk-rnaseq/SKILL.md)|处理批量 RNA 测序数据，从表达计数到差异分析与结果检查。|Bioinformatics Agent|MIT|
|[bulk-rnaseq](third_party/K-Dense-AI/scientific-agent-skills/skills/bulk-rnaseq/SKILL.md)|处理批量 RNA 测序数据，从表达计数到差异分析与结果检查。|K-Dense AI|MIT|
|[de-summary](third_party/ClawBio/ClawBio/skills/de-summary/SKILL.md)|汇总差异表达结果、上下调基因及显著性。|ClawBio|MIT|
|[diff-visualizer](third_party/ClawBio/ClawBio/skills/diff-visualizer/SKILL.md)|展示组间差异表达及相关统计结果。|ClawBio|MIT|
|[nfcore-rnaseq-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-rnaseq-wrapper/SKILL.md)|组织 nf-core/rnaseq 批量转录组分析流程。|ClawBio|MIT|
|[ngs-bulk-rnaseq](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bulk-rnaseq/SKILL.md) ↗|处理批量 RNA 测序数据，从表达计数到差异分析与结果检查。|NGS Analysis|授权未明确|
|[ngs-bulk-rnaseq-counts-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bulk-rnaseq-counts-qc/SKILL.md) ↗|检查批量 RNA-seq 计数矩阵、样本质量和异常值。|NGS Analysis|授权未明确|
|[ngs-bulk-rnaseq-differential-expression](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bulk-rnaseq-differential-expression/SKILL.md) ↗|分析批量 RNA-seq 不同组之间的表达差异。|NGS Analysis|授权未明确|
|[pydeseq2](third_party/K-Dense-AI/scientific-agent-skills/skills/pydeseq2/SKILL.md)|在 Python 中完成原始计数的归一化和差异表达检验。|K-Dense AI|MIT|
|[rna-seq-analysis](third_party/awslabs/hcls-agent-skills/skills/rna-seq-analysis/SKILL.md)|组织批量 RNA-seq 比对、表达量估计与差异分析。|AWS HCLS|MIT-0|
|[rnaseq-de](third_party/ClawBio/ClawBio/skills/rnaseq-de/SKILL.md)|计算组间差异表达，检查统计显著性和表达变化幅度。|ClawBio|MIT|
|[tooluniverse-rnaseq-deseq2](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-rnaseq-deseq2/SKILL.md)|用 DESeq2 分析 RNA 表达计数并汇总差异基因。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>剪接与转录本</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[gi-splice](third_party/ClawBio/ClawBio/skills/gi-splice/SKILL.md)|分析基因组序列的剪接位点预测。|ClawBio|MIT|

</details>

<details>
<summary><strong>RNA 结构与非编码 RNA</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[nfcore-rnastructurome-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-rnastructurome-wrapper/SKILL.md)|组织 nf-core/rnastructurome 的 RNA 结构分析任务。|ClawBio|MIT|
|[oligonucleotides](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/oligonucleotides/SKILL.md)|评估短干扰 RNA 与反义寡核苷酸药物相关的序列特征。|K-Dense · Drug Discovery|MIT|
|[rnacentral-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rnacentral-skill/SKILL.md) ↗|查询 RNAcentral 的非编码 RNA 序列与数据库注释。|Life Sciences Research|授权未明确|
|[rnacentral-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rnacentral-skill/SKILL.md) ↗|查询 RNAcentral 的非编码 RNA 序列与数据库注释。|Life Sciences Databases|提供方条款|
|[tooluniverse-noncoding-rna](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-noncoding-rna/SKILL.md)|查询非编码 RNA 的功能、结构及调控证据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>组织与基因表达</strong> (15)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[arrayexpress-fetch](third_party/ClawBio/ClawBio/skills/arrayexpress-fetch/SKILL.md)|查找并获取 ArrayExpress 的表达研究及样本注释。|ClawBio|MIT|
|[bgee-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bgee-skill/SKILL.md) ↗|查询 Bgee 正常组织中的基因表达和解剖学注释。|Life Sciences Research|授权未明确|
|[bgee-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bgee-skill/SKILL.md) ↗|查询 Bgee 正常组织中的基因表达和解剖学注释。|Life Sciences Databases|提供方条款|
|[biostudies-arrayexpress-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biostudies-arrayexpress-skill/SKILL.md) ↗|检索 BioStudies 和 ArrayExpress 研究项目及文件。|Life Sciences Research|授权未明确|
|[biostudies-arrayexpress-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biostudies-arrayexpress-skill/SKILL.md) ↗|检索 BioStudies 和 ArrayExpress 研究项目及文件。|Life Sciences Databases|提供方条款|
|[celltype-specificity-profiler](third_party/ClawBio/ClawBio/skills/celltype-specificity-profiler/SKILL.md)|比较基因表达的细胞类型特异性。|ClawBio|MIT|
|[geo-fetch](third_party/ClawBio/ClawBio/skills/geo-fetch/SKILL.md)|检索和下载 GEO 表达矩阵与研究描述。|ClawBio|MIT|
|[gi-expression](third_party/ClawBio/ClawBio/skills/gi-expression/SKILL.md)|分析 DNA 模型预测的基因表达信号。|ClawBio|MIT|
|[gtex-database](third_party/google-deepmind/science-skills/skills/gtex_database/SKILL.md)|检索 GTEx 组织表达和变异 eQTL 数据。|DeepMind Science|Apache-2.0|
|[hpa_expression_context](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/hpa_expression_context/SKILL.md) ↗|检索 Human Protein Atlas 中蛋白的组织表达与亚细胞定位。|VenusFactory2|VenusFactory 非商业|
|[human-protein-atlas-database](third_party/google-deepmind/science-skills/skills/human_protein_atlas_database/SKILL.md)|查询人类蛋白质图谱的组织分布与亚细胞定位。|DeepMind Science|Apache-2.0|
|[human-protein-atlas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/human-protein-atlas-skill/SKILL.md) ↗|检索人类蛋白质图谱中的组织表达和蛋白定位。|Life Sciences Research|授权未明确|
|[human-protein-atlas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/human-protein-atlas-skill/SKILL.md) ↗|检索人类蛋白质图谱中的组织表达和蛋白定位。|Life Sciences Databases|提供方条款|
|[tooluniverse-expression-data-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-expression-data-retrieval/SKILL.md)|查找基因和蛋白在不同组织及细胞中的表达数据。|ToolUniverse|Apache-2.0|
|[xena-tcga-gene-query](third_party/ClawBio/ClawBio/skills/xena-tcga-gene-query/SKILL.md)|在 UCSC Xena 检索 TCGA 基因表达及肿瘤对照差异。|ClawBio|MIT|

</details>

<details>
<summary><strong>ATAC-seq 与 ChIP-seq</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[deeptools](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/deeptools/SKILL.md) ↗|分析测序覆盖度，绘制基因组信号热图与分布曲线。|K-Dense AI|BSD|
|[encode-ccres-database](third_party/google-deepmind/science-skills/skills/encode_ccres_database/SKILL.md)|查询 ENCODE 候选顺式调控元件和组织注释。|DeepMind Science|Apache-2.0|
|[encode-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/encode-skill/SKILL.md) ↗|查询 ENCODE 功能基因组实验和调控数据。|Life Sciences Research|授权未明确|
|[encode-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/encode-skill/SKILL.md) ↗|查询 ENCODE 功能基因组实验和调控数据。|Life Sciences Databases|提供方条款|
|[ngs-atacseq-peaks-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-atacseq-peaks-qc/SKILL.md) ↗|评估 ATAC-seq 峰和染色质可及性数据质量。|NGS Analysis|授权未明确|
|[ngs-chip-cutrun-peaks-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-chip-cutrun-peaks-qc/SKILL.md) ↗|检查 ChIP-seq 及 CUT&amp;RUN 的富集峰质量。|NGS Analysis|授权未明确|
|[ngs-epigenomics-peaks](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-epigenomics-peaks/SKILL.md) ↗|按实验类型选择染色质或组蛋白富集峰分析。|NGS Analysis|授权未明确|

</details>

<details>
<summary><strong>基因调控与染色质</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alphagenome](third_party/K-Dense-AI/scientific-agent-skills/skills/alphagenome/SKILL.md)|用 AlphaGenome 及其图谱中的预计算分数比较变异对基因调控的预测影响。|K-Dense AI|MIT|
|[alphagenome-atlas-website-links](third_party/google-deepmind/science-skills/skills/alphagenome_atlas_website_links/SKILL.md)|生成指向 AlphaGenome Atlas 中指定区域或变异的网页链接。|DeepMind Science|Apache-2.0|
|[alphagenome-single-variant-analysis](third_party/google-deepmind/science-skills/skills/alphagenome_single_variant_analysis/SKILL.md)|用 AlphaGenome 比较单个变异的参考与替代等位基因对应的表达和染色质信号预测。|DeepMind Science|Apache-2.0|
|[arboreto](third_party/K-Dense-AI/scientific-agent-skills/skills/arboreto/SKILL.md)|从表达矩阵推断转录因子与靶基因的调控网络。|K-Dense AI|BSD-3-Clause|
|[gi-chromatin](third_party/ClawBio/ClawBio/skills/gi-chromatin/SKILL.md)|预测 DNA 序列对应的染色质状态和调控特征。|ClawBio|MIT|
|[gi-enhancer](third_party/ClawBio/ClawBio/skills/gi-enhancer/SKILL.md)|分析给定序列的增强子活性预测结果。|ClawBio|MIT|
|[gi-promoter](third_party/ClawBio/ClawBio/skills/gi-promoter/SKILL.md)|评估 DNA 模型给出的启动子特征。|ClawBio|MIT|
|[jaspar-database](third_party/google-deepmind/science-skills/skills/jaspar_database/SKILL.md)|检索 JASPAR 转录因子结合基序和位置矩阵。|DeepMind Science|Apache-2.0|
|[tooluniverse-epigenomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-epigenomics/SKILL.md)|综合甲基化、染色质可及性、组蛋白修饰和其他组学数据。|ToolUniverse|Apache-2.0|
|[tooluniverse-epigenomics-chromatin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-epigenomics-chromatin/SKILL.md)|检索染色质状态、组蛋白修饰、开放区域及转录因子结合证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-gene-regulatory-networks](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-regulatory-networks/SKILL.md)|构建或解读转录因子与靶基因的调控网络。|ToolUniverse|Apache-2.0|
|[tooluniverse-regulatory-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-regulatory-genomics/SKILL.md)|检索转录因子结合位点、调控元件和染色质注释。|ToolUniverse|Apache-2.0|
|[unibind-database](third_party/google-deepmind/science-skills/skills/unibind_database/SKILL.md)|查询 UniBind 中的转录因子与 DNA 结合证据。|DeepMind Science|Apache-2.0|

</details>

<details>
<summary><strong>甲基化</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[claw-methylation-cycle](third_party/ClawBio/ClawBio/skills/claw-methylation-cycle/SKILL.md)|汇总甲基化循环相关酶及代谢状态指标。|ClawBio|MIT|
|[methylation-clock](third_party/ClawBio/ClawBio/skills/methylation-clock/SKILL.md)|从甲基化数据估算表观遗传年龄。|ClawBio|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=transcriptomics) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=transcriptomics&rank=stars)

<a name="area-cells"></a>

## 单细胞与空间组

<details>
<summary><strong>单细胞质控与整合</strong> (20)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[anndata](third_party/K-Dense-AI/scientific-agent-skills/skills/anndata/SKILL.md)|用 AnnData 组织单细胞矩阵、注释和多维结果。|K-Dense AI|BSD-3-Clause|
|[cellxgene-census](third_party/K-Dense-AI/scientific-agent-skills/skills/cellxgene-census/SKILL.md)|查询 CELLxGENE Census 单细胞表达矩阵和组织、细胞注释。|K-Dense AI|MIT|
|[cellxgene-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cellxgene-skill/SKILL.md) ↗|检索单细胞图谱的项目、样本与组织注释。|Life Sciences Research|授权未明确|
|[cellxgene-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cellxgene-skill/SKILL.md) ↗|检索单细胞图谱的项目、样本与组织注释。|Life Sciences Databases|提供方条款|
|[nfcore-scrnaseq-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-scrnaseq-wrapper/SKILL.md)|组织 nf-core/scrnaseq 单细胞 RNA 测序分析任务。|ClawBio|MIT|
|[ngs-scrna-seq](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-scrna-seq/SKILL.md) ↗|整理单细胞 RNA 测序的分析和数据整合任务。|NGS Analysis|授权未明确|
|[scanpy](third_party/K-Dense-AI/scientific-agent-skills/skills/scanpy/SKILL.md)|处理单细胞表达矩阵，完成质控、降维、聚类和标志基因分析。|K-Dense AI|BSD-3-Clause|
|[scrna-embedding](third_party/ClawBio/ClawBio/skills/scrna-embedding/SKILL.md)|为单细胞表达矩阵构建低维表示。|ClawBio|MIT|
|[scrna-embedding-audit](third_party/ClawBio/ClawBio/skills/scrna-embedding-audit/SKILL.md)|根据细胞注释等信息比较单细胞嵌入表示的质量。|ClawBio|MIT|
|[scrna-orchestrator](third_party/ClawBio/ClawBio/skills/scrna-orchestrator/SKILL.md)|协调单细胞的质控、整合、可视化和细胞注释。|ClawBio|MIT|
|[scrna-seq-pipeline](third_party/awslabs/hcls-agent-skills/skills/scrna-seq-pipeline/SKILL.md)|用 Scanpy 评估单细胞 RNA 测序质量，识别细胞群和标志基因。|AWS HCLS|MIT-0|
|[scrna-seq-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/scrna-seq-qc/SKILL.md) ↗|检查单细胞 RNA 数据的测序质量和细胞质量。|NGS Analysis|授权未明确|
|[scvelo](third_party/K-Dense-AI/scientific-agent-skills/skills/scvelo/SKILL.md)|基于 RNA 剪接信息估计细胞状态变化方向和速度。|K-Dense AI|BSD-3-Clause|
|[scvi-tools](third_party/K-Dense-AI/scientific-agent-skills/skills/scvi-tools/SKILL.md)|用 scVI、scANVI 等模型整合单细胞数据，进行批次校正和细胞注释。|K-Dense AI|BSD-3-Clause|
|[scvi-tools](third_party/anthropics/knowledge-work-plugins/bio-research/skills/scvi-tools/SKILL.md)|用 scVI、scANVI 等模型整合单细胞数据，进行批次校正和细胞注释。|Anthropic|Apache-2.0|
|[single-cell-rna-qc](third_party/anthropics/knowledge-work-plugins/bio-research/skills/single-cell-rna-qc/SKILL.md)|检查单细胞 RNA 数据的检测基因数、计数和线粒体比例。|Anthropic|Apache-2.0|
|[single-cell-rnaseq](third_party/ssinder/bioinformatics-agent-skills/skills/single-cell-rnaseq/SKILL.md)|评估单细胞计数质量，进行细胞聚类并标注细胞类型。|Bioinformatics Agent|MIT|
|[tooluniverse-scvi-tools](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-scvi-tools/SKILL.md)|用 scVI、scANVI 等模型整合单细胞数据，进行批次校正和细胞注释。|ToolUniverse|Apache-2.0|
|[tooluniverse-single-cell](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-single-cell/SKILL.md)|读取 h5ad 数据，用 Scanpy 或 AnnData 完成单细胞质控与分析。|ToolUniverse|Apache-2.0|
|[trajectory-analysis](third_party/awslabs/hcls-agent-skills/skills/trajectory-analysis/SKILL.md)|从单细胞数据推断发育轨迹和状态转换。|AWS HCLS|MIT-0|

</details>

<details>
<summary><strong>聚类与细胞注释</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cell-type-annotation](third_party/awslabs/hcls-agent-skills/skills/cell-type-annotation/SKILL.md)|使用参考图谱、标志基因或分类器注释单细胞聚类。|AWS HCLS|MIT-0|

</details>

[发育轨迹与 RNA 速率](https://llm4bio.github.io/skills/?tag=traj) · 2 条相关记录归在其他主要任务下。

[细胞通讯](https://llm4bio.github.io/skills/?tag=talk) · 1 条相关记录归在其他主要任务下。

<details>
<summary><strong>空间组学</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[deepspot-m](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/deepspot-m/SKILL.md) ↗|用 DeepSpot-M 从 H&amp;E 染色组织图像预测基因表达的空间分布。|K-Dense AI|非商业|
|[deepspot-m](third_party/ClawBio/ClawBio/skills/deepspot-m/SKILL.md)|用 DeepSpot-M 从 H&amp;E 染色组织图像预测基因表达的空间分布。|ClawBio|MIT|
|[marker-dominance-mapper](third_party/ClawBio/ClawBio/skills/marker-dominance-mapper/SKILL.md)|依据空间表达点位的标志物丰度划分组织区域。|ClawBio|MIT|
|[spatial-transcriptomics](third_party/ClawBio/ClawBio/skills/spatial-transcriptomics/SKILL.md)|将空间表达数据映射到组织位置，分析空间域和区域差异。|ClawBio|MIT|
|[tooluniverse-spatial-omics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-spatial-omics-analysis/SKILL.md)|将空间表达或蛋白信号与组织区域及邻域结构关联。|ToolUniverse|Apache-2.0|
|[tooluniverse-spatial-transcriptomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-spatial-transcriptomics/SKILL.md)|在组织坐标上识别空间变异基因、区域和细胞间相互作用。|ToolUniverse|Apache-2.0|

</details>

[单细胞多组学](https://llm4bio.github.io/skills/?tag=scmulti) · 3 条相关记录归在其他主要任务下。

<details>
<summary><strong>流式细胞分析</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[flowio](third_party/K-Dense-AI/scientific-agent-skills/skills/flowio/SKILL.md)|读写流式细胞术 FCS 文件和测量元数据。|K-Dense AI|BSD-3-Clause|
|[flowkit](third_party/K-Dense-AI/scientific-agent-skills/skills/flowkit/SKILL.md)|进行流式细胞数据变换、补偿、门控和结果展示。|K-Dense AI|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=cells) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=cells&rank=stars)

<a name="area-omics"></a>

## 蛋白组与代谢组

<details>
<summary><strong>蛋白质组学</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[affinity-proteomics](third_party/ClawBio/ClawBio/skills/affinity-proteomics/SKILL.md)|分析 Olink 等亲和捕获蛋白组平台的数据。|ClawBio|MIT|
|[pride-fetch](third_party/ClawBio/ClawBio/skills/pride-fetch/SKILL.md)|检索 PRIDE 中的蛋白组及质谱项目文件。|ClawBio|MIT|
|[pride-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pride-skill/SKILL.md) ↗|在 PRIDE 检索蛋白质组质谱项目、文件和实验注释。|Life Sciences Research|授权未明确|
|[pride-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pride-skill/SKILL.md) ↗|在 PRIDE 检索蛋白质组质谱项目、文件和实验注释。|Life Sciences Databases|提供方条款|
|[proteomexchange-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/proteomexchange-skill/SKILL.md) ↗|查询 ProteomeXchange 的蛋白组项目及数据集标识。|Life Sciences Research|授权未明确|
|[proteomexchange-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/proteomexchange-skill/SKILL.md) ↗|查询 ProteomeXchange 的蛋白组项目及数据集标识。|Life Sciences Databases|提供方条款|
|[proteomics-clock](third_party/ClawBio/ClawBio/skills/proteomics-clock/SKILL.md)|从蛋白丰度数据估算生物年龄。|ClawBio|MIT|
|[proteomics-de](third_party/ClawBio/ClawBio/skills/proteomics-de/SKILL.md)|从 MaxQuant 或 DIA-NN 输出分析差异蛋白和缺失值。|ClawBio|MIT|
|[pyopenms](third_party/K-Dense-AI/scientific-agent-skills/skills/pyopenms/SKILL.md)|读取质谱数据，执行谱峰、肽段和蛋白质组分析。|K-Dense AI|BSD-3-Clause|
|[quantitative-proteomics](third_party/awslabs/hcls-agent-skills/skills/quantitative-proteomics/SKILL.md)|从定量蛋白组数据比较蛋白丰度差异。|AWS HCLS|MIT-0|
|[tooluniverse-proteomics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-proteomics-analysis/SKILL.md)|对质谱蛋白质组数据进行定量、质控和差异蛋白分析。|ToolUniverse|Apache-2.0|
|[tooluniverse-proteomics-data-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-proteomics-data-retrieval/SKILL.md)|查找蛋白质组数据集、样本说明和实验元数据。|ToolUniverse|Apache-2.0|
|[ukb-ppp-region-fetch](third_party/ClawBio/ClawBio/skills/ukb-ppp-region-fetch/SKILL.md)|提取 UK Biobank 血浆蛋白组项目的区域关联数据。|ClawBio|MIT|

</details>

<details>
<summary><strong>质谱与谱图</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[matchms](third_party/K-Dense-AI/scientific-agent-skills/skills/matchms/SKILL.md)|处理并比较质谱峰表，计算谱图相似性。|K-Dense AI|Apache-2.0|

</details>

<details>
<summary><strong>翻译后修饰与糖组</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[tooluniverse-glycobiology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-glycobiology/SKILL.md)|研究糖链组成、糖基化修饰及相关生物学功能。|ToolUniverse|Apache-2.0|
|[tooluniverse-protein-modification-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-modification-analysis/SKILL.md)|将蛋白翻译后修饰位点与序列、结构和功能注释关联。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>代谢组与脂质组</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[hmdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/hmdb-skill/SKILL.md) ↗|查询人类代谢组数据库中的代谢物记录。|Life Sciences Research|授权未明确|
|[metabolights-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/metabolights-skill/SKILL.md) ↗|检索 MetaboLights 代谢组学研究、样本和数据文件。|Life Sciences Research|授权未明确|
|[metabolights-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/metabolights-skill/SKILL.md) ↗|检索 MetaboLights 代谢组学研究、样本和数据文件。|Life Sciences Databases|提供方条款|
|[tooluniverse-lipidomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-lipidomics/SKILL.md)|处理脂质组学数据，比较脂质类别和差异丰度。|ToolUniverse|Apache-2.0|
|[tooluniverse-metabolomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metabolomics/SKILL.md)|检索代谢物标识及代谢组学研究数据。|ToolUniverse|Apache-2.0|
|[tooluniverse-metabolomics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metabolomics-analysis/SKILL.md)|处理代谢特征矩阵，比较组间差异并分析相关通路。|ToolUniverse|Apache-2.0|
|[tooluniverse-metabolomics-pathway](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metabolomics-pathway/SKILL.md)|将代谢物变化映射到代谢通路并分析富集。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>代谢网络与通量</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[13c-metabolic-flux](third_party/K-Dense-AI/scientific-agent-skills/skills/13c-metabolic-flux/SKILL.md)|用 mfapy 将代谢模型拟合到碳-13 示踪测量结果，估算细胞内代谢通量。|K-Dense AI|MIT|
|[cobrapy](third_party/K-Dense-AI/scientific-agent-skills/skills/cobrapy/SKILL.md)|用 COBRApy 根据代谢网络及约束条件估算可行的稳态代谢通量。|K-Dense AI|GPL-2.0|

</details>

<details>
<summary><strong>代谢物鉴定</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[tooluniverse-natural-product-dereplication](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-natural-product-dereplication/SKILL.md)|通过化学结构、质量和数据库记录识别已知天然产物。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>核磁共振波谱</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[characterization-curation](third_party/ESRShbb/MedChemSkills/skills/characterization-curation/SKILL.md)|按样品和批次整理核磁、红外、高分辨质谱与色谱证据。|MedChemSkills|MIT|
|[nmr-processing](third_party/ESRShbb/MedChemSkills/skills/nmr-processing/SKILL.md)|整理核磁共振数据，核对一维谱图、处理记录与解析依据。|MedChemSkills|MIT|
|[nmrglue](third_party/K-Dense-AI/scientific-agent-skills/skills/nmrglue/SKILL.md)|用 nmrglue 将一维核磁共振信号转换为相位校正后的谱图，检查谱峰与积分。|K-Dense AI|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=omics) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=omics&rank=stars)

<a name="area-ecology"></a>

## 微生物与生态

<details>
<summary><strong>微生物基因组</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[pathogen-variant-surveillance](THIRD_PARTY_NOTICES.md#source-register) ↗|微生物基因组 · pathogen variant surveillance|K-Dense AI|MIT|
|[tooluniverse-microbial-genome-characterization](THIRD_PARTY_NOTICES.md#source-register) ↗|微生物基因组 · microbial genome characterization|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>宏基因组与微生物组</strong> (10)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[claw-metagenomics](third_party/ClawBio/ClawBio/skills/claw-metagenomics/SKILL.md)|分析宏基因组数据的分类和群落构成。|ClawBio|MIT|
|[mgnify-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/mgnify-skill/SKILL.md) ↗|检索 MGnify 中的微生物组项目和分析结果。|Life Sciences Research|授权未明确|
|[mgnify-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/mgnify-skill/SKILL.md) ↗|检索 MGnify 中的微生物组项目和分析结果。|Life Sciences Databases|提供方条款|
|[microbiome-disease-research](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/microbiome-disease-research/SKILL.md) ↗|整理微生物组与疾病关联研究。|Patsnap|授权未明确|
|[ngs-amplicon-microbiome](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-amplicon-microbiome/SKILL.md) ↗|整理扩增子测序与微生物群落分析任务。|NGS Analysis|授权未明确|
|[ngs-shotgun-metagenomics](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-shotgun-metagenomics/SKILL.md) ↗|汇总鸟枪法宏基因组数据与群落组成分析。|NGS Analysis|授权未明确|
|[qiime2-amplicon](third_party/K-Dense-AI/scientific-agent-skills/skills/qiime2-amplicon/SKILL.md)|用 QIIME 2 分析扩增子数据和微生物群落多样性。|K-Dense AI|MIT|
|[tooluniverse-metagenomics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metagenomics-analysis/SKILL.md)|分析宏基因组样本的群落构成和功能谱。|ToolUniverse|Apache-2.0|
|[tooluniverse-microbiome-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-microbiome-research/SKILL.md)|结合群落组成、多样性与研究证据解读微生物组数据。|ToolUniverse|Apache-2.0|
|[waypoint-bio](third_party/K-Dense-AI/scientific-agent-skills/skills/waypoint-bio/SKILL.md)|查询和使用 Waypoint 微生物组基础模型、语料和基准。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>扩增子与 16S</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[claw-amplicon-qc](third_party/ClawBio/ClawBio/skills/claw-amplicon-qc/SKILL.md)|检查 16S 和 18S 扩增子测序数据质量。|ClawBio|MIT|

</details>

<details>
<summary><strong>生态与生物多样性</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[tooluniverse-ecology-biodiversity](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-ecology-biodiversity/SKILL.md)|检索物种分布及生态记录，分析群落多样性。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>植物与模式生物</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[tooluniverse-model-organism-genetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-model-organism-genetics/SKILL.md)|利用模式生物数据库比较基因、同源关系和表型。|ToolUniverse|Apache-2.0|
|[tooluniverse-plant-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-plant-genomics/SKILL.md)|调查植物基因组、基因注释与性状关联。|ToolUniverse|Apache-2.0|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=ecology) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=ecology&rank=stars)

<a name="area-systems"></a>

## 系统与功能生物学

<details>
<summary><strong>通路与富集</strong> (9)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[kegg_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/kegg_database/SKILL.md) ↗|查找 KEGG 基因、代谢通路及相关数据库条目。|VenusFactory2|VenusFactory 非商业|
|[pathway-enricher](third_party/ClawBio/ClawBio/skills/pathway-enricher/SKILL.md)|对基因列表进行通路富集并展示生物学主题。|ClawBio|MIT|
|[pathway-enrichment](third_party/K-Dense-AI/scientific-agent-skills/skills/pathway-enrichment/SKILL.md)|对输入基因集执行通路富集并汇总显著性与命中基因。|K-Dense AI|MIT|
|[reactome-database](third_party/google-deepmind/science-skills/skills/reactome_database/SKILL.md)|查询 Reactome 通路和基因集富集信息。|DeepMind Science|Apache-2.0|
|[reactome-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/reactome-skill/SKILL.md) ↗|查询 Reactome 通路、反应和参与分子。|Life Sciences Research|授权未明确|
|[reactome-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/reactome-skill/SKILL.md) ↗|查询 Reactome 通路、反应和参与分子。|Life Sciences Databases|提供方条款|
|[tooluniverse-gene-enrichment](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-enrichment/SKILL.md)|对基因列表进行 GO、通路及相关功能集的富集分析。|ToolUniverse|Apache-2.0|
|[tooluniverse-pathway-disease-genetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pathway-disease-genetics/SKILL.md)|将疾病关联基因映射至功能通路并比较遗传证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-systems-biology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-systems-biology/SKILL.md)|研究生物系统内的相互作用网络与功能通路。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>网络与知识图谱</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ncats-arax](third_party/K-Dense-AI/scientific-agent-skills/skills/ncats-arax/SKILL.md)|使用 ARAX 查询生物医学知识图谱中的实体和关联证据。|K-Dense AI|MIT|
|[ncats-arax](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/ncats-arax/SKILL.md)|使用 ARAX 查询生物医学知识图谱中的实体和关联证据。|K-Dense · Drug Discovery|MIT|
|[networkx](third_party/K-Dense-AI/scientific-agent-skills/skills/networkx/SKILL.md)|建立和分析图网络、连通性及中心性指标。|K-Dense AI|BSD-3-Clause|
|[primekg](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/primekg/SKILL.md) ↗|查询疾病、基因、药物和表型的 PrimeKG 知识图谱。|K-Dense AI|授权未明确|
|[primekg](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/primekg/SKILL.md)|查询疾病、基因、药物和表型的 PrimeKG 知识图谱。|K-Dense · Drug Discovery|MIT|
|[tooluniverse-network-pharmacology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-network-pharmacology/SKILL.md)|分析药物、靶点、疾病及通路之间的网络关系。|ToolUniverse|Apache-2.0|
|[turingdb-graph](third_party/ClawBio/ClawBio/skills/turingdb-graph/SKILL.md)|使用 TuringDB 建立和分析生物医学知识图谱。|ClawBio|MIT|

</details>

<details>
<summary><strong>多组学整合</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[multi-omics-integration](third_party/awslabs/hcls-agent-skills/skills/multi-omics-integration/SKILL.md)|关联不同组学层面的数据，检查样本对应和共同变化。|AWS HCLS|MIT-0|
|[multi-omics-pipeline](third_party/awslabs/hcls-agent-skills/skills/multi-omics-pipeline/SKILL.md)|整合多种组学数据并组织可复现的分析流程。|AWS HCLS|MIT-0|
|[omics-target-evidence-mapper](third_party/ClawBio/ClawBio/skills/omics-target-evidence-mapper/SKILL.md)|联合多组学和转化研究证据评价候选靶点。|ClawBio|MIT|
|[tooluniverse-data-integration-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-data-integration-analysis/SKILL.md)|为差异基因、GWAS 信号和统计结果补充功能与通路证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-multi-omics-integration](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-multi-omics-integration/SKILL.md)|关联不同组学层面的数据，检查样本对应和共同变化。|ToolUniverse|Apache-2.0|
|[tooluniverse-multiomic-disease-characterization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-multiomic-disease-characterization/SKILL.md)|联合不同组学证据描述疾病的分子特征。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>功能筛选与 CRISPR</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[crispr-screen-triage](third_party/ClawBio/ClawBio/skills/crispr-screen-triage/SKILL.md)|根据质控和效应证据对 CRISPR 筛选结果进行初步分组。|ClawBio|MIT|
|[depmap](third_party/K-Dense-AI/scientific-agent-skills/skills/depmap/SKILL.md)|检索肿瘤细胞系的基因依赖性、分子特征和药物反应。|K-Dense AI|CC BY 4.0|
|[depmap](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/depmap/SKILL.md)|检索肿瘤细胞系的基因依赖性、分子特征和药物反应。|K-Dense · Drug Discovery|MIT|
|[mageck](third_party/K-Dense-AI/scientific-agent-skills/skills/mageck/SKILL.md)|分析 CRISPR 筛选计数和基因富集结果。|K-Dense AI|MIT|
|[tooluniverse-crispr-screen-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-crispr-screen-analysis/SKILL.md)|汇总功能筛选数据，评估候选基因与表型的关联。|ToolUniverse|Apache-2.0|
|[tooluniverse-functional-genomics-screens](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-functional-genomics-screens/SKILL.md)|解释功能基因组筛选数据与基因依赖性结果。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>免疫组库与 HLA</strong> (8)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[hla-typing](third_party/ClawBio/ClawBio/skills/hla-typing/SKILL.md)|识别和整理 HLA 等位基因分型结果。|ClawBio|MIT|
|[ipd-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ipd-skill/SKILL.md) ↗|查询免疫多态性数据库中的 HLA 及相关等位基因。|Life Sciences Research|授权未明确|
|[ipd-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ipd-skill/SKILL.md) ↗|查询免疫多态性数据库中的 HLA 及相关等位基因。|Life Sciences Databases|提供方条款|
|[tooluniverse-hla-immunogenomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-hla-immunogenomics/SKILL.md)|解读 HLA 等位基因与免疫基因组学证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-immune-repertoire-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-immune-repertoire-analysis/SKILL.md)|分析 BCR 或 TCR 免疫组库的克隆型与多样性。|ToolUniverse|Apache-2.0|
|[tooluniverse-immunology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-immunology/SKILL.md)|梳理免疫细胞、信号通路和免疫反应的相关证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-immunotherapy-response-prediction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-immunotherapy-response-prediction/SKILL.md)|评估免疫治疗应答相关的分子标志物和证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-vaccine-design](THIRD_PARTY_NOTICES.md#source-register) ↗|免疫组库与 HLA · vaccine design|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>细胞模型与类器官</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[tooluniverse-cell-line-profiling](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cell-line-profiling/SKILL.md)|按组织、遗传背景和功能数据比较细胞系。|ToolUniverse|Apache-2.0|
|[tooluniverse-stem-cell-organoid](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-stem-cell-organoid/SKILL.md)|检索干细胞、类器官及相关疾病模型研究。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>合成生物学与核酸设计</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[primer-design](THIRD_PARTY_NOTICES.md#source-register) ↗|合成生物学与核酸设计 · primer design|K-Dense AI|MIT|
|[tooluniverse-molecular-cloning](THIRD_PARTY_NOTICES.md#source-register) ↗|合成生物学与核酸设计 · molecular cloning|ToolUniverse|Apache-2.0|
|[tooluniverse-primer-design](THIRD_PARTY_NOTICES.md#source-register) ↗|合成生物学与核酸设计 · primer design|ToolUniverse|Apache-2.0|
|[tooluniverse-synthetic-biology-parts](THIRD_PARTY_NOTICES.md#source-register) ↗|合成生物学与核酸设计 · synthetic biology parts|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>实验平台与自动化</strong> (13)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[benchling-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/benchling-integration/SKILL.md)|通过 Benchling API 管理实验记录和样本实体。|K-Dense AI|MIT|
|[ginkgo-cloud-lab](THIRD_PARTY_NOTICES.md#source-register) ↗|实验平台与自动化 · ginkgo cloud lab|K-Dense AI|MIT|
|[instrument-data-to-allotrope](third_party/anthropics/knowledge-work-plugins/bio-research/skills/instrument-data-to-allotrope/SKILL.md)|将常见实验仪器导出文件转换为 Allotrope 模型或二维 CSV。|Anthropic|Apache-2.0|
|[lab-hardware-cad](third_party/K-Dense-AI/scientific-agent-skills/skills/lab-hardware-cad/SKILL.md)|建立实验室设备的参数化 CAD 模型和可制造文件。|K-Dense AI|MIT|
|[labarchive-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/labarchive-integration/SKILL.md)|对接 LabArchives 电子实验记录及附件。|K-Dense AI|MIT|
|[labstep](third_party/ClawBio/ClawBio/skills/labstep/SKILL.md)|对接 Labstep 实验管理平台并查询记录。|ClawBio|MIT|
|[opentrons-integration](THIRD_PARTY_NOTICES.md#source-register) ↗|实验平台与自动化 · opentrons integration|K-Dense AI|MIT|
|[protocols-io](THIRD_PARTY_NOTICES.md#source-register) ↗|实验平台与自动化 · protocols io|ClawBio|MIT|
|[protocolsio-integration](THIRD_PARTY_NOTICES.md#source-register) ↗|实验平台与自动化 · protocolsio integration|K-Dense AI|MIT|
|[pylabrobot](THIRD_PARTY_NOTICES.md#source-register) ↗|实验平台与自动化 · pylabrobot|K-Dense AI|MIT|
|[relsa-severity-assessment](third_party/K-Dense-AI/scientific-agent-skills/skills/relsa-severity-assessment/SKILL.md)|用 RELSA 评估动物研究中的相对严重程度。|K-Dense AI|MIT|
|[tooluniverse-lab-data-standardization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-lab-data-standardization/SKILL.md)|统一实验室数据格式、字段名称和计量单位。|ToolUniverse|Apache-2.0|
|[tooluniverse-lab-protocols](THIRD_PARTY_NOTICES.md#source-register) ↗|实验平台与自动化 · lab protocols|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>反应动力学与动态模型</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cantera](third_party/K-Dense-AI/scientific-agent-skills/skills/cantera/SKILL.md)|用 Cantera 模拟均相反应器中的化学反应动力学，估算着火延迟时间。|K-Dense AI|MIT|
|[tellurium](third_party/K-Dense-AI/scientific-agent-skills/skills/tellurium/SKILL.md)|用 Tellurium 模拟 SBML 或 Antimony 反应网络，比较物质浓度随时间的变化。|K-Dense AI|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=systems) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=systems&rank=stars)

<a name="area-discovery"></a>

## 药物发现与药化

<details>
<summary><strong>靶点发现与验证</strong> (20)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[16_DGIdb](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/dgidb/SKILL.md) ↗|查询 DGIdb 的药物与基因相互作用及可成药性。|DrugClaw|授权未明确|
|[bindingdb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/bindingdb/SKILL.md) ↗|从 BindingDB 检索化合物与靶点的实测结合亲和力。|DrugClaw|授权未明确|
|[GDKD-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/gdkd/SKILL.md) ↗|从 GDKD 检索肿瘤特定变异的药物关联。|DrugClaw|授权未明确|
|[molecular-targets-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/molecular_targets/SKILL.md) ↗|查询 NCI 儿童肿瘤靶点、疾病和药物的对应关系。|DrugClaw|授权未明确|
|[NCI-DTP-MolTarget](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/molecular_targets_data/SKILL.md) ↗|查看 NCI-60 细胞系的蛋白表达和靶点数据。|DrugClaw|授权未明确|
|[open-targets](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/open-targets/SKILL.md)|整合 Open Targets 的遗传学、疾病与药物靶点证据。|K-Dense · Drug Discovery|MIT|
|[open-targets-platform](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/open_targets/SKILL.md) ↗|检索 Open Targets 的药物、靶点与疾病关联。|DrugClaw|授权未明确|
|[opentargets-database](third_party/google-deepmind/science-skills/skills/opentargets_database/SKILL.md)|查询 Open Targets 平台中的疾病关联与靶点信息。|DeepMind Science|Apache-2.0|
|[opentargets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/opentargets-skill/SKILL.md) ↗|查找 Open Targets 中的疾病、靶点及相关证据。|Life Sciences Research|授权未明确|
|[opentargets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/opentargets-skill/SKILL.md) ↗|查找 Open Targets 中的疾病、靶点及相关证据。|Life Sciences Databases|提供方条款|
|[stitch-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/stitch/SKILL.md) ↗|在 STITCH 查找化学物质和蛋白质之间的联系。|DrugClaw|授权未明确|
|[target-discovery](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-discovery/SKILL.md) ↗|按疾病和研究证据整理候选靶点。|Patsnap|授权未明确|
|[target-safety](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/target-safety/SKILL.md)|基于人体遗传学证据评估药物靶点的潜在安全风险。|K-Dense · Drug Discovery|MIT|
|[target-validation-scorer](third_party/ClawBio/ClawBio/skills/target-validation-scorer/SKILL.md)|根据多来源证据对候选药物靶点打分。|ClawBio|MIT|
|[TarKG](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/tarkg/SKILL.md) ↗|查询 TarKG 的药物、靶点和关系三元组。|DrugClaw|授权未明确|
|[tooluniverse-drug-target-validation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-target-validation/SKILL.md)|汇总遗传学、可成药性、安全性和临床证据，对候选靶点进行优先级评估。|ToolUniverse|Apache-2.0|
|[tooluniverse-gene-liability](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-liability/SKILL.md)|研究候选靶点的人类遗传约束、组织表达和潜在安全风险。|ToolUniverse|Apache-2.0|
|[tooluniverse-peptide-target-deorphanization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-peptide-target-deorphanization/SKILL.md)|从给定肽序列调查潜在蛋白靶点和脱靶证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-target-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-target-research/SKILL.md)|汇集靶点功能、疾病关联、表达、结构及已公开的药理证据。|ToolUniverse|Apache-2.0|
|[TTD](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/ttd/SKILL.md) ↗|检索 TTD 治疗靶点及相关药物和疾病记录。|DrugClaw|授权未明确|

</details>

<details>
<summary><strong>药物数据库与机制</strong> (24)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cpic](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/cpic/SKILL.md) ↗|检索 CPIC 的基因与药物配对、药物基因组学建议。|DrugClaw|授权未明确|
|[dailymed-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_labeling/dailymed/SKILL.md) ↗|查询 DailyMed 收录的药品说明书和标签。|DrugClaw|授权未明确|
|[drugbank-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/drugbank/SKILL.md) ↗|在本地 DrugBank 数据中检索药物、靶点和药理信息。|DrugClaw|授权未明确|
|[drugcentral-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/drugcentral/SKILL.md) ↗|查询 DrugCentral 的药物适应症、靶点和药理记录。|DrugClaw|授权未明确|
|[DrugComb](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_combination/drugcomb/SKILL.md) ↗|查询 DrugComb 的肿瘤细胞系药物联用、协同和敏感性数据。|DrugClaw|授权未明确|
|[drugcombdb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_combination/drugcombdb/SKILL.md) ↗|从 DrugCombDB 查找药物组合及其实验记录。|DrugClaw|授权未明确|
|[druglib-reviews](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_review/drugs_com_reviews/SKILL.md) ↗|检索 DrugLib 中患者提供的药物使用评价。|DrugClaw|授权未明确|
|[drugmechdb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_mechanism/drugmechdb/SKILL.md) ↗|从 DrugMechDB 追溯药物作用机制与疾病通路。|DrugClaw|授权未明确|
|[fda-orange-book-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/fda_orange_book/SKILL.md) ↗|查看 FDA 橙皮书中的批准产品及专利信息。|DrugClaw|授权未明确|
|[indication-dossier](third_party/HughYau/AcademicForge/skills/claude-science/indication-dossier/SKILL.md)|整理候选适应症的疾病、临床与研发证据。|AcademicForge|Apache-2.0|
|[iuphar-pharmacology](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/iuphar/SKILL.md) ↗|查询 IUPHAR 药理学数据库的靶点、配体和活性数据。|DrugClaw|授权未明确|
|[medlineplus-drug-info](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_labeling/medlineplus/SKILL.md) ↗|检索 MedlinePlus 面向公众的药品说明。|DrugClaw|授权未明确|
|[molclaw-drug-discovery-methodology](third_party/InternScience/MolClaw/skills/L3_methodology/molclaw-drug-discovery-methodology.md) · 方法|汇总 MolClaw 的药物发现方法、流程选择与证据评价原则。|MolClaw|MIT|
|[molclaw-drug-discovery-methodology-supplement-ch8](third_party/InternScience/MolClaw/skills/L3_methodology/molclaw-drug-discovery-methodology-supplement-ch8.md) · 方法|补充研究选题、自动化探索和技能整理方法。|MolClaw|MIT|
|[molclaw-problem-discovery-and-feasibility-triage](third_party/InternScience/MolClaw/skills/L2_workflows/00-problem-discovery-and-feasibility-triage.md) · 工作流|评估候选药物发现问题、可获得的数据和分析可行性。|MolClaw|MIT|
|[openfda-human-drug](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_labeling/openfda/SKILL.md) ↗|通过 openFDA 查询人用药标签和适应症信息。|DrugClaw|授权未明确|
|[pharmgkb-clinpgx](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/pharmacogenomics/pharmgkb/SKILL.md) ↗|从 ClinPGx、PharmGKB 与 CPIC 检索药物基因组学证据。|DrugClaw|授权未明确|
|[pharmkg-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/pharmkg/SKILL.md) ↗|查询 PharmKG 中药物、基因及疾病之间的关系。|DrugClaw|授权未明确|
|[tooluniverse-drug-mechanism-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-mechanism-research/SKILL.md)|从药物靶点和生物通路追踪作用机制。|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-research/SKILL.md)|汇总药物作用机制、相互作用、临床进展及安全性。|ToolUniverse|Apache-2.0|
|[tooluniverse-kegg-disease-drug](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-kegg-disease-drug/SKILL.md)|查询 KEGG 中疾病、药物和相关基因的联系。|ToolUniverse|Apache-2.0|
|[unid3](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/unid3/SKILL.md) ↗|用 UniD3 知识图谱查询药物与疾病匹配证据。|DrugClaw|授权未明确|
|[webmd-drug-reviews](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_review/webmd/SKILL.md) ↗|查看 WebMD 患者对药物效果和使用体验的评价。|DrugClaw|授权未明确|
|[WHO-EML-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/who_eml/SKILL.md) ↗|检索 WHO 基本药物示范目录。|DrugClaw|授权未明确|

</details>

<details>
<summary><strong>化学信息学与性质</strong> (56)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[analytical-method-validation](third_party/K-Dense-AI/scientific-agent-skills/skills/analytical-method-validation/SKILL.md)|检查分析方法的准确度、精密度和验证记录。|K-Dense AI|MIT|
|[chebi-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chebi-skill/SKILL.md) ↗|查询 ChEBI 化学实体、本体术语和结构信息。|Life Sciences Research|授权未明确|
|[chebi-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chebi-skill/SKILL.md) ↗|查询 ChEBI 化学实体、本体术语和结构信息。|Life Sciences Databases|提供方条款|
|[chembl](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/chembl/SKILL.md)|检索 ChEMBL 中化合物、活性、靶点及作用机制数据。|K-Dense · Drug Discovery|MIT|
|[chembl-database](third_party/google-deepmind/science-skills/skills/chembl_database/SKILL.md)|查询 ChEMBL 分子、靶点、实验活性和药物记录。|DeepMind Science|Apache-2.0|
|[chembl-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/chembl/SKILL.md) ↗|从 ChEMBL 检索化合物、靶点及实验测得的生物活性。|DrugClaw|授权未明确|
|[chembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chembl-skill/SKILL.md) ↗|检索 ChEMBL 中化合物、活性、靶点及作用机制数据。|Life Sciences Research|授权未明确|
|[chembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chembl-skill/SKILL.md) ↗|检索 ChEMBL 中化合物、活性、靶点及作用机制数据。|Life Sciences Databases|提供方条款|
|[chembl_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/chembl_database/SKILL.md) ↗|查询 ChEMBL 分子、靶点、实验活性和药物记录。|VenusFactory2|VenusFactory 非商业|
|[chemdraw-ole](third_party/ESRShbb/MedChemSkills/skills/chemdraw-ole/SKILL.md)|制作可编辑的 ChemDraw 结构、反应图和办公文档内嵌对象。|MedChemSkills|MIT|
|[chemical-space](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/chemical-space/SKILL.md)|用指纹、相似性和降维方法比较分子库的化学空间。|K-Dense · Drug Discovery|MIT|
|[cheminformatics](third_party/awslabs/hcls-agent-skills/skills/cheminformatics/SKILL.md)|处理分子结构、描述符、相似性和化学信息学分析。|AWS HCLS|MIT-0|
|[datamol](third_party/K-Dense-AI/scientific-agent-skills/skills/datamol/SKILL.md)|用 Datamol 处理分子结构、表征和常用化学信息学操作。|K-Dense AI|Apache-2.0|
|[datamol](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/datamol/SKILL.md)|用 Datamol 处理分子结构、表征和常用化学信息学操作。|K-Dense · Drug Discovery|MIT|
|[deepchem](third_party/K-Dense-AI/scientific-agent-skills/skills/deepchem/SKILL.md)|用 DeepChem 建立分子数据集、特征和机器学习评测。|K-Dense AI|MIT|
|[deepchem](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/deepchem/SKILL.md)|用 DeepChem 建立分子数据集、特征和机器学习评测。|K-Dense · Drug Discovery|MIT|
|[kermt-add-cmim-pretrain](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-add-cmim-pretrain/SKILL.md)|为 KERMT 预训练流程加入 CMIM 目标。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-continue-pretrain](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-continue-pretrain/SKILL.md)|从保存的参数继续 KERMT 分子模型预训练。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-embed](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-embed/SKILL.md)|用 KERMT 编码器把分子转换为向量表示。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-finetune](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-finetune/SKILL.md)|基于标记分子数据微调 KERMT 的性质预测任务。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-infer](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-infer/SKILL.md)|从 SMILES 表读取分子，用已微调的 KERMT 预测性质。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-pretrain-scratch](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-pretrain-scratch/SKILL.md)|准备分子语料并从头预训练 KERMT。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[medchem](third_party/K-Dense-AI/scientific-agent-skills/skills/medchem/SKILL.md)|用 MedChem 根据类药性规则和结构警示筛选化合物。|K-Dense AI|Apache-2.0|
|[medchem](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/medchem/SKILL.md)|用 MedChem 根据类药性规则和结构警示筛选化合物。|K-Dense · Drug Discovery|MIT|
|[molclaw-compound-retrieve](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-compound-retrieve/SKILL.md)|按化合物名称从 PubChem 等资源查找 SMILES。|MolClaw|MIT|
|[molclaw-drug-likeness](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-drug-likeness/SKILL.md)|按类药性规则检查候选化合物。|MolClaw|MIT|
|[molclaw-mol-basic-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-basic-metrics/SKILL.md)|计算分子量及常用分子组成描述符。|MolClaw|MIT|
|[molclaw-mol-charge-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-charge-metrics/SKILL.md)|计算小分子部分电荷及电荷分布相关指标。|MolClaw|MIT|
|[molclaw-mol-complexity-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-complexity-metrics/SKILL.md)|计算小分子结构复杂度指标。|MolClaw|MIT|
|[molclaw-mol-hbond-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-hbond-metrics/SKILL.md)|统计氢键供体、受体等与氢键相关的分子性质。|MolClaw|MIT|
|[molclaw-mol-hydrophobicity-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-hydrophobicity-metrics/SKILL.md)|计算疏水性及相关理化性质描述符。|MolClaw|MIT|
|[molclaw-mol-opt-physchem](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-opt-physchem/SKILL.md)|根据计算得到的理化性质提出分子结构调整思路。|MolClaw|MIT|
|[molclaw-mol-similarity](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-similarity/SKILL.md)|比较分子指纹与结构相似度。|MolClaw|MIT|
|[molclaw-mol-structure-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-structure-metrics/SKILL.md)|统计分子结构组成及其复杂度特征。|MolClaw|MIT|
|[molclaw-mol-topology-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-topology-metrics/SKILL.md)|计算分子图的拓扑描述符。|MolClaw|MIT|
|[molclaw-molecular-property-analysis-filtering](third_party/InternScience/MolClaw/skills/L2_workflows/03-molecular-property-analysis-filtering.md) · 工作流|依据分子性质、类药性及 ADMET 预测结果筛选化合物库。|MolClaw|MIT|
|[molclaw-smiles-fg-editor](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-smiles-fg-editor/SKILL.md)|编辑 SMILES 所表示分子中的官能团。|MolClaw|MIT|
|[molclaw-smiles-valid-check](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-smiles-valid-check/SKILL.md)|检查 SMILES 能否被解析为有效分子结构。|MolClaw|MIT|
|[molfeat](third_party/K-Dense-AI/scientific-agent-skills/skills/molfeat/SKILL.md)|计算分子指纹、描述符及学习得到的分子表示。|K-Dense AI|Apache-2.0|
|[molfeat](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/molfeat/SKILL.md)|计算分子指纹、描述符及学习得到的分子表示。|K-Dense · Drug Discovery|MIT|
|[nvmolkit-usage](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/nvmolkit-usage/SKILL.md)|用 nvMolKit 在 GPU 上计算分子指纹、检索相似分子和处理分子构象。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[openbabel](third_party/jinzhezenggroup/computational-chemistry-agent-skills/data-processing/openbabel/SKILL.md)|进行化学结构格式转换、分子处理及属性计算。|Computational Chemistry|LGPL-3.0-or-later|
|[pubchem-database](third_party/google-deepmind/science-skills/skills/pubchem_database/SKILL.md)|检索 PubChem 中化合物标识、结构和实验属性。|DeepMind Science|Apache-2.0|
|[pubchem-pug-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pubchem-pug-skill/SKILL.md) ↗|通过 PUG REST 查询 PubChem 化合物结构与性质。|Life Sciences Research|授权未明确|
|[pubchem-pug-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pubchem-pug-skill/SKILL.md) ↗|通过 PUG REST 查询 PubChem 化合物结构与性质。|Life Sciences Databases|提供方条款|
|[rdkit](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/rdkit/SKILL.md) ↗|读取 SMILES、SDF 等分子数据，计算性质和指纹，进行相似性与子结构检索。|VenusFactory2|VenusFactory 非商业|
|[rdkit](third_party/K-Dense-AI/scientific-agent-skills/skills/rdkit/SKILL.md)|读取 SMILES、SDF 等分子数据，计算性质和指纹，进行相似性与子结构检索。|K-Dense AI|BSD-3-Clause|
|[rdkit](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/rdkit/SKILL.md)|读取 SMILES、SDF 等分子数据，计算性质和指纹，进行相似性与子结构检索。|K-Dense · Drug Discovery|MIT|
|[rdkit-conf](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-conformer/rdkit-conf/SKILL.md)|用 RDKit 生成并比较三维分子构象。|Computational Chemistry|LGPL-3.0|
|[rdkit-repr](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-representation/rdkit-repr/SKILL.md)|用 RDKit 处理分子表示、结构编码和指纹。|Computational Chemistry|LGPL-3.0|
|[search-species](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/search-species/SKILL.md)|按化学名称查询 SMILES、分子式、质量和结构图。|Computational Chemistry|LGPL-3.0-or-later|
|[tooluniverse-chemical-compound-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-chemical-compound-retrieval/SKILL.md)|解析化合物名称与编号，查询结构和理化属性。|ToolUniverse|Apache-2.0|
|[tooluniverse-chemical-sourcing](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-chemical-sourcing/SKILL.md)|核对化合物身份并查询商业供应商收录情况。|ToolUniverse|Apache-2.0|
|[tooluniverse-small-molecule-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-small-molecule-discovery/SKILL.md)|跨数据库检索化合物身份、实测活性、ADMET 预测和供应信息。|ToolUniverse|Apache-2.0|
|[torchdrug](third_party/K-Dense-AI/scientific-agent-skills/skills/torchdrug/SKILL.md)|使用 TorchDrug 进行分子图学习、性质预测、分子生成与逆合成分析。|K-Dense AI|Apache-2.0|
|[unimol](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-representation/unimol/SKILL.md)|用 Uni-Mol 提取分子表征，训练或评估分类与回归模型。|Computational Chemistry|LGPL-3.0-or-later|

</details>

<details>
<summary><strong>小分子生成与优化</strong> (19)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[boltz-small-molecule-design](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-design/SKILL.md)|根据目标和约束组织 Boltz 小分子设计任务。|Boltz API CLI|MIT|
|[drug-discovery-pipeline](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/drug-discovery-pipeline/SKILL.md)|在 BioNeMo 流程中分别查看 GenMol 生成的分子、DiffDock 预测的结合姿势和 Boltz-2 估算的亲和力。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[generative-design](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/generative-design/SKILL.md)|使用 REINVENT 4 生成和优化小分子候选。|K-Dense · Drug Discovery|MIT|
|[genmol-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/genmol-nim/SKILL.md)|基于 GenMol 进行小分子生成、骨架修饰与先导化合物优化。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[medchem-atom-walk](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-atom-walk/SKILL.md)|系统比较分子上不同位置的原子或取代基变化。|MedChem Design|MIT|
|[medchem-bioisostere](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-bioisostere/SKILL.md)|为给定结构枚举经典与现代生物电子等排替换。|MedChem Design|MIT|
|[medchem-cyclization](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-cyclization/SKILL.md)|枚举分子内成环与构象限制方案。|MedChem Design|MIT|
|[medchem-deconstruct](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-deconstruct/SKILL.md)|通过删减片段定位关键结构和可延伸的连接点。|MedChem Design|MIT|
|[medchem-design](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-design/SKILL.md)|组织小分子类似物设计、骨架跃迁和性质优化思路。|MedChem Design|MIT|
|[medchem-fragment-hopping](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-fragment-hopping/SKILL.md)|使用 BRICS 拆分及替换片段，探索替代骨架。|MedChem Design|MIT|
|[medchem-linker-design](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-linker-design/SKILL.md)|识别并调整分子片段间的连接基团。|MedChem Design|MIT|
|[medchem-ring-morph](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-ring-morph/SKILL.md)|比较环扩张、缩小、饱和度和环系替换方案。|MedChem Design|MIT|
|[molclaw-denovo-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-denovo-sampling/SKILL.md)|用分子生成模型采样新的小分子候选。|MolClaw|MIT|
|[molclaw-generative-molecular-design](third_party/InternScience/MolClaw/skills/L2_workflows/04-generative-molecular-design.md) · 工作流|汇总 REINVENT4 的分子生成、骨架修饰、连接基团与多肽生成任务。|MolClaw|MIT|
|[molclaw-iterative-molecular-optimization](third_party/InternScience/MolClaw/skills/L2_workflows/05-iterative-molecular-optimization.md) · 工作流|比较多轮小分子修改后的性质与评分。|MolClaw|MIT|
|[molclaw-linker-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-linker-sampling/SKILL.md)|在给定片段之间生成候选连接基团。|MolClaw|MIT|
|[molclaw-mol2mol-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol2mol-sampling/SKILL.md)|从给定结构出发生成相关的候选类似物。|MolClaw|MIT|
|[molclaw-rgroup-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-rgroup-sampling/SKILL.md)|给定分子骨架，探索不同 R 基取代形式。|MolClaw|MIT|
|[molmim-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/molmim-nim/SKILL.md)|利用 MolMIM 在潜在空间中生成和优化小分子。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|

</details>

<details>
<summary><strong>配体对接与虚拟筛选</strong> (16)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[autodock-vina](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/autodock-vina/SKILL.md)|通过 Meeko 和 AutoDock Vina 准备对接体系并评价结合姿势。|K-Dense · Drug Discovery|MIT|
|[boltz-small-molecule-screen](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-screen/SKILL.md)|用 Boltz 针对单个靶点筛选小分子库，对比候选分子排名与 ADME 预测。|Boltz API CLI|MIT|
|[diffdock](third_party/K-Dense-AI/scientific-agent-skills/skills/diffdock/SKILL.md)|预测小分子与蛋白质的对接构象，并检查姿势排序。|K-Dense AI|MIT|
|[diffdock](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/diffdock/SKILL.md)|预测小分子与蛋白质的对接构象，并检查姿势排序。|K-Dense · Drug Discovery|MIT|
|[diffdock-ligand](third_party/devxia/pie-protein-design-skills/skills/diffdock-ligand/SKILL.md)|用 DiffDock 评估候选配体在蛋白上的结合姿势。|PIE Protein Design|MIT|
|[diffdock-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/diffdock-nim/SKILL.md)|通过 NVIDIA DiffDock NIM 预测配体在蛋白上的结合姿势。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[molclaw-diffdock-auto](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-diffdock-auto/SKILL.md)|用 DiffDock 预测蛋白与配体的对接姿势。|MolClaw|MIT|
|[molclaw-docking-screening](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-docking-screening/SKILL.md)|对候选化合物进行批量分子对接和筛选。|MolClaw|MIT|
|[molclaw-equiscore-docking](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-equiscore-docking/SKILL.md)|使用 EquiScore 对已对接分子的结合姿势评分并排序。|MolClaw|MIT|
|[molclaw-karmadock-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-karmadock-tool/SKILL.md)|用 KarmaDock 进行蛋白配体对接和姿势评价。|MolClaw|MIT|
|[molclaw-molecular-docking-screening](third_party/InternScience/MolClaw/skills/L2_workflows/02-molecular-docking-screening.md) · 工作流|组织批量对接、打分和虚拟筛选结果。|MolClaw|MIT|
|[molclaw-multi-target-selectivity-assessment](third_party/InternScience/MolClaw/skills/L2_workflows/11-multi-target-selectivity-assessment.md) · 工作流|比较同一分子在多个靶点上的预测选择性。|MolClaw|MIT|
|[molclaw-quickvina-docking](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-quickvina-docking/SKILL.md)|通过 QuickVina 计算小分子对接姿势及得分。|MolClaw|MIT|
|[molecular-docking](third_party/awslabs/hcls-agent-skills/skills/molecular-docking/SKILL.md)|用 AutoDock Vina 进行蛋白与小分子对接分析。|AWS HCLS|MIT-0|
|[structure-based-drug-design](third_party/awslabs/hcls-agent-skills/skills/structure-based-drug-design/SKILL.md)|依据靶点结构、口袋和配体结合信息开展药物设计分析。|AWS HCLS|MIT-0|
|[tooluniverse-binder-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-binder-discovery/SKILL.md)|针对蛋白靶点寻找小分子配体，综合相似性、成药性与筛选证据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>活性数据与构效关系</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bindingdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bindingdb-skill/SKILL.md) ↗|检索 BindingDB 的靶点、配体和实测亲和力。|Life Sciences Research|授权未明确|
|[bindingdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bindingdb-skill/SKILL.md) ↗|检索 BindingDB 的靶点、配体和实测亲和力。|Life Sciences Databases|提供方条款|
|[gdsc](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_molecular_property/gdsc/SKILL.md) ↗|从 GDSC 查询癌细胞系的药物敏感性及基因组特征。|DrugClaw|授权未明确|
|[medchem-sar-analysis](third_party/ESRShbb/MedChemSkills/skills/medchem-sar-analysis/SKILL.md)|对比成对取代与活性差异，识别活性悬崖和效应反转，回查实验记录。|MedChemSkills|MIT|
|[prism-ic50-analysis](third_party/ESRShbb/MedChemSkills/skills/prism-ic50-analysis/SKILL.md)|从 Prism 的 PZFX 表提取剂量反应数据，整理重复测定和 IC₅₀ 拟合结果。|MedChemSkills|MIT|
|[tooluniverse-dose-response](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-dose-response/SKILL.md)|拟合浓度或剂量与响应的关系，估算 IC50、EC50 和最大效应等指标。|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-synergy](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-synergy/SKILL.md)|比较药物联用的协同、相加或拮抗效应。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>ADMET 与毒理</strong> (11)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[48_LTKB](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/dilirank/SKILL.md) ↗|从 FDA 肝毒性知识库和 DILIrank 查找肝损伤风险分级。|DrugClaw|授权未明确|
|[admet-prediction](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/admet-prediction/SKILL.md)|评估候选化合物的吸收、分布、代谢、排泄及毒性风险。|K-Dense · Drug Discovery|MIT|
|[boltz-small-molecule-adme](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-adme/SKILL.md)|根据 SMILES 预测小分子的 ADME 或 ADMET 性质。|Boltz API CLI|MIT|
|[dili](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/dili/SKILL.md) ↗|检索药物性肝损伤证据并核对随附数据。|DrugClaw|授权未明确|
|[livertox](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/livertox/SKILL.md) ↗|在附带的 LiverTox 数据中查看药物相关肝损伤记录。|DrugClaw|授权未明确|
|[molclaw-admet](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-admet/SKILL.md)|预测小分子的吸收、分布、代谢、排泄与毒性指标。|MolClaw|MIT|
|[tooluniverse-admet-prediction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-admet-prediction/SKILL.md)|评估候选化合物的吸收、分布、代谢、排泄及毒性风险。|ToolUniverse|Apache-2.0|
|[tooluniverse-adverse-outcome-pathway](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-adverse-outcome-pathway/SKILL.md)|整理分子起始事件、关键事件和不良结局之间的证据链。|ToolUniverse|Apache-2.0|
|[tooluniverse-chemical-safety](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-chemical-safety/SKILL.md)|汇集毒理实验、危害分类和计算预测，评估化学品安全性。|ToolUniverse|Apache-2.0|
|[tooluniverse-toxicology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-toxicology/SKILL.md)|汇总毒理试验、毒性终点和风险证据。|ToolUniverse|Apache-2.0|
|[unitox-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/unitox/SKILL.md) ↗|检索 UniTox 的器官系统毒性评级。|DrugClaw|授权未明确|

</details>

<details>
<summary><strong>药代与药效</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[admiral-adpc](third_party/RConsortium/pharma-skills/admiral/admiral-adpc/SKILL.md)|构建药物浓度分析集，支持药代动力学分析。|R Consortium|MIT|
|[pkpd-modeling](third_party/K-Dense-AI/scientific-agent-skills/skills/pkpd-modeling/SKILL.md)|建立药代动力学和药效学模型，解释暴露与效应关系。|K-Dense AI|MIT|
|[pkpd-translation](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/pkpd-translation/SKILL.md)|基于体外活性与动物药代数据建立暴露量转化假设。|K-Dense · Drug Discovery|MIT|
|[tooluniverse-computational-biophysics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-computational-biophysics/SKILL.md)|计算药代动力学、酶动力学、流行病学及相关生物物理问题中的定量指标。|ToolUniverse|Apache-2.0|
|[tooluniverse-pharmacokinetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pharmacokinetics/SKILL.md)|整理药物吸收、分布、清除和暴露数据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>药物重定位与联用</strong> (14)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[DDInter](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/ddi/ddinter/SKILL.md) ↗|检索 DDInter 中的药物相互作用及风险分级。|DrugClaw|授权未明确|
|[drkg-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/drkg/SKILL.md) ↗|使用 DRKG 追踪药物、基因与疾病的关联。|DrugClaw|授权未明确|
|[drug-combination-synergy](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/drug-combination-synergy/SKILL.md) ↗|查找联合用药和协同效应证据。|Patsnap|授权未明确|
|[drug-repurposing](third_party/awslabs/hcls-agent-skills/skills/drug-repurposing/SKILL.md)|利用药物、靶点和疾病之间的关联寻找已知药物的新适应症。|AWS HCLS|MIT-0|
|[Drug-Repurposing-Hub](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/repurposing_hub/SKILL.md) ↗|按名称、靶点、机制或结构标识检索 Broad 药物重定位库。|DrugClaw|授权未明确|
|[drug-repurposing-screen](third_party/ClawBio/ClawBio/skills/drug-repurposing-screen/SKILL.md)|评估细胞活性筛选的质量、命中及选择性。|ClawBio|MIT|
|[DrugRepoBank-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/drugrepobank/SKILL.md) ↗|在 DrugRepoBank 检索药物重定位证据。|DrugClaw|授权未明确|
|[kegg_drug](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/ddi/kegg_drug/SKILL.md) ↗|查询 KEGG DRUG 的药品记录和相互作用。|DrugClaw|授权未明确|
|[mecddi-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/ddi/mecddi/SKILL.md) ↗|查询药物相互作用涉及的药代及药效机制。|DrugClaw|授权未明确|
|[oregano-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/oregano/SKILL.md) ↗|查询 OREGANO 知识图谱的药物重定位关系。|DrugClaw|授权未明确|
|[repodb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/repodb/SKILL.md) ↗|检索 RepoDB 已批准或测试过的药物与适应症组合。|DrugClaw|授权未明确|
|[RepurposeDrugs-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/repurposedrugs/SKILL.md) ↗|检索 RepurposeDrugs 的单药新用途记录。|DrugClaw|授权未明确|
|[tooluniverse-drug-drug-interaction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-drug-interaction/SKILL.md)|查询药物相互作用、潜在机制和证据来源。|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-repurposing](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-repurposing/SKILL.md)|利用药物、靶点和疾病之间的关联寻找已知药物的新适应症。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>合成规划与反应</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[retrosynthesis](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/retrosynthesis/SKILL.md)|从目标分子回溯可能的合成路线与起始原料。|K-Dense · Drug Discovery|MIT|
|[tooluniverse-organic-chemistry](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-organic-chemistry/SKILL.md)|整理有机化合物的结构、反应及合成信息。|ToolUniverse|Apache-2.0|
|[tooluniverse-reaction-engineering](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-reaction-engineering/SKILL.md)|研究化学反应的动力学和工程参数。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>专利与研发管线</strong> (63)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[adc-landscape-monitoring](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/adc-landscape-monitoring/SKILL.md) ↗|追踪抗体偶联药物的研发格局。|Patsnap|授权未明确|
|[adc-patent-monitoring](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/adc-patent-monitoring/SKILL.md) ↗|监测 ADC 专利的新增公开记录。|Patsnap|授权未明确|
|[adc-patent-weekly-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/adc-patent-weekly-report/SKILL.md) ↗|整理一周内的 ADC 专利动态。|Patsnap|授权未明确|
|[antibody-sequence-fto](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/antibody-sequence-fto/SKILL.md) ↗|核对抗体序列相关的专利权利要求。|Patsnap|授权未明确|
|[assess-target-drug-bd-opportunities-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-target-drug-bd-opportunities-ls/SKILL.md) ↗|汇总靶点生物学、药物管线、专利和交易证据，评估合作机会。|Patsnap|授权未明确|
|[biopharma-asset-valuation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biopharma-asset-valuation/SKILL.md) ↗|汇总生物医药资产估值依据。|Patsnap|授权未明确|
|[biopharma-fto-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biopharma-fto-analysis/SKILL.md) ↗|分析生物医药产品的专利实施风险。|Patsnap|授权未明确|
|[biopharma-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biopharma-patent-landscape/SKILL.md) ↗|梳理生物医药专利分布及申请主体。|Patsnap|授权未明确|
|[biotech-pipeline-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biotech-pipeline-landscape/SKILL.md) ↗|比较生物技术企业在研项目。|Patsnap|授权未明确|
|[cn-biopharma-patent-drafting](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/cn-biopharma-patent-drafting/SKILL.md) ↗|组织中国生物医药专利申请材料。|Patsnap|授权未明确|
|[create-life-sciences-patent-report-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-life-sciences-patent-report-ls/SKILL.md) ↗|生成带证据来源的生命科学专利分析 HTML 报告。|Patsnap|授权未明确|
|[degraders](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/degraders/SKILL.md)|分析双功能降解剂和分子胶的三元复合物与活性证据。|K-Dense · Drug Discovery|MIT|
|[drug-lifecycle-evaluation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/drug-lifecycle-evaluation/SKILL.md) ↗|分析药物生命周期和专利到期节点。|Patsnap|授权未明确|
|[drug-potential-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/drug-potential-assessment/SKILL.md) ↗|综合临床与竞争情报评估药物前景。|Patsnap|授权未明确|
|[generic-drug-scout](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/generic-drug-scout/SKILL.md) ↗|查询仿制药机会与相关市场信息。|Patsnap|授权未明确|
|[generic-fto-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/generic-fto-report/SKILL.md) ↗|整理仿制药专利实施风险报告。|Patsnap|授权未明确|
|[mab-fto-check](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/mab-fto-check/SKILL.md) ↗|检查单克隆抗体相关专利的保护范围。|Patsnap|授权未明确|
|[map-small-rna-patent-landscape-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/map-small-rna-patent-landscape-ls/SKILL.md) ↗|分析小 RNA 药物的专利组合、申请主体和技术布局。|Patsnap|授权未明确|
|[monitor-adc-patents-weekly-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-adc-patents-weekly-ls/SKILL.md) ↗|汇总一周内公开的抗体偶联药物专利申请。|Patsnap|授权未明确|
|[patent-landscape](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/patent-landscape/SKILL.md)|核查化学系列的专利公开记录和相关化合物。|K-Dense · Drug Discovery|MIT|
|[patsnap-lifescience-biomarker-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-biomarker-analysis/SKILL.md)|比较生物标志物、伴随诊断与疗效分层证据。|Patsnap|MIT|
|[patsnap-lifescience-biomarker-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-biomarker-analysis-zhcn/SKILL.md)|比较生物标志物、伴随诊断与疗效分层证据。|Patsnap|MIT|
|[patsnap-lifescience-catalyst-events](third_party/patsnap/skills/life-sciences/patsnap-lifescience-catalyst-events/SKILL.md)|跟踪临床数据披露、申报和监管节点。|Patsnap|MIT|
|[patsnap-lifescience-catalyst-events-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-catalyst-events-zhcn/SKILL.md)|跟踪临床数据披露、申报和监管节点。|Patsnap|MIT|
|[patsnap-lifescience-clinical-outcome-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-clinical-outcome-analysis/SKILL.md)|比较临床试验终点、安全性和亚组结果。|Patsnap|MIT|
|[patsnap-lifescience-clinical-outcome-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-clinical-outcome-analysis-zhcn/SKILL.md)|比较临床试验终点、安全性和亚组结果。|Patsnap|MIT|
|[patsnap-lifescience-commercial-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-commercial-analysis/SKILL.md)|汇总药品市场、定价和支付证据。|Patsnap|MIT|
|[patsnap-lifescience-commercial-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-commercial-analysis-zhcn/SKILL.md)|汇总药品市场、定价和支付证据。|Patsnap|MIT|
|[patsnap-lifescience-company-profiling](third_party/patsnap/skills/life-sciences/patsnap-lifescience-company-profiling/SKILL.md)|分析医药企业的研发管线、平台及合作。|Patsnap|MIT|
|[patsnap-lifescience-company-profiling-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-company-profiling-zhcn/SKILL.md)|分析医药企业的研发管线、平台及合作。|Patsnap|MIT|
|[patsnap-lifescience-deal-intelligence](third_party/patsnap/skills/life-sciences/patsnap-lifescience-deal-intelligence/SKILL.md)|追踪生物医药交易、授权条款及里程碑。|Patsnap|MIT|
|[patsnap-lifescience-deal-intelligence-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-deal-intelligence-zhcn/SKILL.md)|追踪生物医药交易、授权条款及里程碑。|Patsnap|MIT|
|[patsnap-lifescience-disease-investigation](third_party/patsnap/skills/life-sciences/patsnap-lifescience-disease-investigation/SKILL.md)|梳理疾病机制、治疗现状和未满足需求。|Patsnap|MIT|
|[patsnap-lifescience-disease-investigation-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-disease-investigation-zhcn/SKILL.md)|梳理疾病机制、治疗现状和未满足需求。|Patsnap|MIT|
|[patsnap-lifescience-drug-development-pathway](third_party/patsnap/skills/life-sciences/patsnap-lifescience-drug-development-pathway/SKILL.md)|梳理药物开发历程、关键研究与审批进度。|Patsnap|MIT|
|[patsnap-lifescience-drug-development-pathway-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-drug-development-pathway-zhcn/SKILL.md)|梳理药物开发历程、关键研究与审批进度。|Patsnap|MIT|
|[patsnap-lifescience-epidemiology-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-epidemiology-analysis/SKILL.md)|比较疾病负担、发病率与患病率。|Patsnap|MIT|
|[patsnap-lifescience-epidemiology-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-epidemiology-analysis-zhcn/SKILL.md)|比较疾病负担、发病率与患病率。|Patsnap|MIT|
|[patsnap-lifescience-gwas-target-discovery](third_party/patsnap/skills/life-sciences/patsnap-lifescience-gwas-target-discovery/SKILL.md)|从全基因组关联研究中梳理候选靶点证据。|Patsnap|MIT|
|[patsnap-lifescience-gwas-target-discovery-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-gwas-target-discovery-zhcn/SKILL.md)|从全基因组关联研究中梳理候选靶点证据。|Patsnap|MIT|
|[patsnap-lifescience-patent-intelligence](third_party/patsnap/skills/life-sciences/patsnap-lifescience-patent-intelligence/SKILL.md)|汇总药品专利、到期时间和独占期。|Patsnap|MIT|
|[patsnap-lifescience-patent-intelligence-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-patent-intelligence-zhcn/SKILL.md)|汇总药品专利、到期时间和独占期。|Patsnap|MIT|
|[patsnap-lifescience-pharmaceuticals-exploration](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmaceuticals-exploration/SKILL.md)|查询药物作用机制、研发进度与药理特征。|Patsnap|MIT|
|[patsnap-lifescience-pharmaceuticals-exploration-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmaceuticals-exploration-zhcn/SKILL.md)|查询药物作用机制、研发进度与药理特征。|Patsnap|MIT|
|[patsnap-lifescience-pharmacovigilance](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmacovigilance/SKILL.md)|比较药物警戒报告与安全信号。|Patsnap|MIT|
|[patsnap-lifescience-pharmacovigilance-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmacovigilance-zhcn/SKILL.md)|比较药物警戒报告与安全信号。|Patsnap|MIT|
|[patsnap-lifescience-precision-oncology](third_party/patsnap/skills/life-sciences/patsnap-lifescience-precision-oncology/SKILL.md)|关联肿瘤分子分型与治疗研究证据。|Patsnap|MIT|
|[patsnap-lifescience-precision-oncology-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-precision-oncology-zhcn/SKILL.md)|关联肿瘤分子分型与治疗研究证据。|Patsnap|MIT|
|[patsnap-lifescience-regulatory-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-regulatory-analysis/SKILL.md)|汇总治疗产品的监管申报和批准状态。|Patsnap|MIT|
|[patsnap-lifescience-regulatory-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-regulatory-analysis-zhcn/SKILL.md)|汇总治疗产品的监管申报和批准状态。|Patsnap|MIT|
|[patsnap-lifescience-target-intelligence](third_party/patsnap/skills/life-sciences/patsnap-lifescience-target-intelligence/SKILL.md)|核对靶点生物学、疾病关联与竞争管线。|Patsnap|MIT|
|[patsnap-lifescience-target-intelligence-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-target-intelligence-zhcn/SKILL.md)|核对靶点生物学、疾病关联与竞争管线。|Patsnap|MIT|
|[pharma-company-intelligence](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-company-intelligence/SKILL.md) ↗|汇总制药公司研发和业务动态。|Patsnap|授权未明确|
|[pharma-conference-insight-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-conference-insight-report/SKILL.md) ↗|提炼医药会议数据和项目进展。|Patsnap|授权未明确|
|[pharma-intelligence-brief](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-intelligence-brief/SKILL.md) ↗|编制医药研发与市场情报简报。|Patsnap|授权未明确|
|[pharma-project-initiation-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-project-initiation-report/SKILL.md) ↗|汇总新药研发立项证据。|Patsnap|授权未明确|
|[prioritize-drug-targets-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/prioritize-drug-targets-ls/SKILL.md) ↗|根据小分子结构提出候选靶点假设并排序。|Patsnap|授权未明确|
|[screen-mab-fto-risk-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/screen-mab-fto-risk-ls/SKILL.md) ↗|梳理单抗、双抗和 ADC 在目标市场的专利实施风险。|Patsnap|授权未明确|
|[small-molecule-rd-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/small-molecule-rd-analysis/SKILL.md) ↗|分析小分子研发进度及竞争格局。|Patsnap|授权未明确|
|[small-rna-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/small-rna-patent-landscape/SKILL.md) ↗|比较小 RNA 药物的专利组合。|Patsnap|授权未明确|
|[target-drug-asset-bp](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-drug-asset-bp/SKILL.md) ↗|组织靶点与药物资产的商业计划。|Patsnap|授权未明确|
|[target-drug-bd-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-drug-bd-assessment/SKILL.md) ↗|评估靶点与候选药物的合作开发机会。|Patsnap|授权未明确|
|[target-drug-evidence-evaluation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-drug-evidence-evaluation/SKILL.md) ↗|核对靶点、疾病与药物之间的证据。|Patsnap|授权未明确|

</details>

<details>
<summary><strong>结合姿势检查与重评分</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[molclaw-equiscore-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-equiscore-tool/SKILL.md)|使用 EquiScore 提取口袋并对结合姿势重新评分，也可同时进行对接和评分。|MolClaw|MIT|
|[molclaw-post-docking-evaluation](third_party/InternScience/MolClaw/skills/L2_workflows/08-post-docking-evaluation.md) · 工作流|对已有对接姿势重新评分，总结分子间接触并比较构效趋势。|MolClaw|MIT|
|[molclaw-prolif-docking](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-docking/SKILL.md)|用 ProLIF 从已有对接姿势提取蛋白与配体的相互作用指纹。|MolClaw|MIT|
|[posebusters](skills/posebusters/SKILL.md)|使用 PoseBusters 检查已有配体与环肽结合姿势的几何合理性、空间冲突及与蛋白的重叠。|LLM4Bio|MIT|

</details>

<details>
<summary><strong>结合亲和力预测</strong> (1)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[molclaw-boltz2-affinity](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-boltz2-affinity/SKILL.md)|使用 Boltz-2 根据蛋白质序列和配体 SMILES 估算小分子的结合亲和力。|MolClaw|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=discovery) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=discovery&rank=stars)

<a name="area-chemistry"></a>

## 分子模拟与计算化学

<details>
<summary><strong>分子动力学</strong> (21)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cupotential-openmm](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-openmm/SKILL.md)|在 OpenMM 中使用 cuPotential 力项进行分子动力学模拟。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[lammps-deepmd](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-dynamics/lammps-deepmd/SKILL.md)|在 LAMMPS 中使用 DeePMD-kit 提供的机器学习势进行分子动力学模拟。|Computational Chemistry|LGPL-3.0-or-later|
|[lammps-reaxff](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-dynamics/lammps-reaxff/SKILL.md)|用 LAMMPS 和 ReaxFF 反应力场进行反应分子动力学模拟。|Computational Chemistry|LGPL-3.0-or-later|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/md/SKILL.md)|ase-workflows · 准备分子动力学任务和运行输入。|Computational Chemistry / ase-workflows|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/md/SKILL.md)|dft-abinit · 准备分子动力学任务和运行输入。|Computational Chemistry / dft-abinit|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/md/SKILL.md)|dft-cp2k · 准备分子动力学任务和运行输入。|Computational Chemistry / dft-cp2k|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/md/SKILL.md)|dft-siesta · 准备分子动力学任务和运行输入。|Computational Chemistry / dft-siesta|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/md/SKILL.md)|dftbplus · 准备分子动力学任务和运行输入。|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[md-abfe](third_party/matsunagalab/mdclaw/skills/md-abfe/SKILL.md)|通过双解耦计算蛋白与单个中性非共价配体的绝对结合自由能。|MDClaw|MIT|
|[md-equilibration](third_party/matsunagalab/mdclaw/skills/md-equilibration/SKILL.md)|检查体系最小化和平衡过程，确认状态后转入生产模拟。|MDClaw|MIT|
|[md-fep](third_party/matsunagalab/mdclaw/skills/md-fep/SKILL.md)|用自由能微扰比较蛋白单点突变引起的折叠稳定性变化。|MDClaw|MIT|
|[md-production](third_party/matsunagalab/mdclaw/skills/md-production/SKILL.md)|组织 OpenMM 生产模拟，记录运行状态、轨迹与恢复点。|MDClaw|MIT|
|[md-study](third_party/matsunagalab/mdclaw/skills/md-study/SKILL.md)|组织多个分子动力学任务，跟踪输入输出和阶段状态。|MDClaw|MIT|
|[md-we](third_party/matsunagalab/mdclaw/skills/md-we/SKILL.md)|使用加权系综模拟研究动力学速率及平均首次到达时间。|MDClaw|MIT|
|[molclaw-goca-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-goca-tool/SKILL.md)|整理 GoCa 粗粒化蛋白动力学模拟及其输出。|MolClaw|MIT|
|[molclaw-openawsem-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-openawsem-tool/SKILL.md)|整理 OpenAWSEM 粗粒化蛋白模拟任务。|MolClaw|MIT|
|[molclaw-protein-openmm](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-openmm/SKILL.md)|用 OpenMM 对蛋白质进行分子动力学模拟，从轨迹中提取结构。|MolClaw|MIT|
|[molecular-dynamics](third_party/K-Dense-AI/scientific-agent-skills/skills/molecular-dynamics/SKILL.md)|OpenMM 模拟分子运动，MDAnalysis 分析模拟轨迹中各帧的变化。|K-Dense AI|MIT|
|[molecular-dynamics](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/molecular-dynamics/SKILL.md)|OpenMM 模拟分子运动，MDAnalysis 分析模拟轨迹中各帧的变化。|K-Dense · Drug Discovery|MIT|
|[openmm](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/SKILL.md) ↗|用 OpenMM 管理分子模拟、力场、积分器与计算平台。|OpenMM · AREX|多种许可|
|[simulation-workflows](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/simulation-workflows/SKILL.md) ↗|组织 OpenMM 的模拟准备、运行和结果分析。|OpenMM · AREX|多种许可|

</details>

<details>
<summary><strong>构象与轨迹分析</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[md-analyze](third_party/matsunagalab/mdclaw/skills/md-analyze/SKILL.md)|使用 MDClaw 分析已有的分子动力学轨迹并汇总结构变化。|MDClaw|MIT|
|[molclaw-conformational-sampling-analysis](third_party/InternScience/MolClaw/skills/L2_workflows/07-conformational-sampling-analysis.md) · 工作流|汇总分子构象采样和分布分析结果。|MolClaw|MIT|
|[molecular-dynamics](third_party/ssinder/bioinformatics-agent-skills/skills/molecular-dynamics/SKILL.md)|分析已有分子动力学轨迹中的波动、构象分群及结构描述量。|Bioinformatics Agent|MIT|
|[reacnetgenerator](third_party/jinzhezenggroup/computational-chemistry-agent-skills/analysis/reacnetgenerator/SKILL.md)|用 ReacNetGenerator 从反应分子动力学轨迹提取化学反应网络。|Computational Chemistry|LGPL-3.0-or-later|

</details>

<details>
<summary><strong>自由能计算</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[free-energy-perturbation](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/free-energy-perturbation/SKILL.md)|通过 OpenFE 计算相对或绝对结合自由能并评估不确定性。|K-Dense · Drug Discovery|MIT|
|[molclaw-binding-free-energy-calculation](third_party/InternScience/MolClaw/skills/L2_workflows/06-binding-free-energy-calculation.md) · 工作流|通过分子动力学估算复合物的结合自由能，分析模拟轨迹及残基贡献。|MolClaw|MIT|
|[molclaw-mmpbsa-toolkit](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mmpbsa-toolkit/SKILL.md)|用 MM/PBSA 或 MM/GBSA 评估结合自由能，也可对蛋白质复合物进行分子动力学模拟。|MolClaw|MIT|
|[molclaw-protein-ligand-mmpbsa](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-ligand-mmpbsa/SKILL.md)|使用 MM/PBSA 分析蛋白与小分子配体的结合能。|MolClaw|MIT|
|[molclaw-protein-protein-mmpbsa](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-protein-mmpbsa/SKILL.md)|通过分子动力学与 MM/PBSA 或 MM/GBSA 估算蛋白质之间的结合自由能。|MolClaw|MIT|

</details>

<details>
<summary><strong>力场与参数化</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[antechamber](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-dynamics/antechamber/SKILL.md)|为分子模拟整理小分子的原子类型、电荷与力场参数。|Computational Chemistry|LGPL-3.0-or-later|
|[cupotential-benchmark](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-benchmark/SKILL.md)|测量并比较不同体系下势能计算的速度和资源开销。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cupotential-custom-potentials](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-custom-potentials/SKILL.md)|在 cuPotential 中实现并测试自定义相互作用势。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cupotential-validate](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-validate/SKILL.md)|核对模拟势能、力及其数值一致性。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[custom-forces-integrators](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/custom-forces-integrators/SKILL.md) ↗|组织 OpenMM 自定义力及积分器的实现与检查。|OpenMM · AREX|多种许可|
|[force-fields-modeling](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/force-fields-modeling/SKILL.md) ↗|用 OpenMM 组织分子建模、力场选择及参数设置。|OpenMM · AREX|多种许可|

</details>

<details>
<summary><strong>量子化学与材料</strong> (56)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alloy-composition-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/alloy-composition-search/SKILL.md) ↗|查询合金组分、性质和文献。|Patsnap|授权未明确|
|[alloy-composition-search-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/alloy-composition-search-zhcn/SKILL.md) ↗|查询合金组分、性质和文献。|Patsnap|授权未明确|
|[ase](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/SKILL.md)|根据计算任务选择 ASE 工作流和计算器后端。|Computational Chemistry|MIT|
|[ase-calculators](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-calculators/SKILL.md)|为 ASE 配置能量与力的计算器后端。|Computational Chemistry|MIT|
|[ase-workflows](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/SKILL.md)|组织 ASE 的单点、优化、动力学与反应路径任务。|Computational Chemistry|MIT|
|[band](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/band/SKILL.md)|dft-gpaw · 分析能带结构。|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[band](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/band/SKILL.md)|dft-vasp · 分析能带结构。|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[dft-abinit](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/SKILL.md)|使用 ABINIT 组织密度泛函理论计算。|Computational Chemistry|MIT|
|[dft-cp2k](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/SKILL.md)|准备和分析 CP2K 电子结构及原子模拟任务。|Computational Chemistry|MIT|
|[dft-gpaw](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/SKILL.md)|使用 GPAW 进行密度泛函理论计算。|Computational Chemistry|LGPL-3.0-or-later|
|[dft-qe](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-qe/SKILL.md)|整理 Quantum ESPRESSO 的电子结构计算任务。|Computational Chemistry|LGPL-3.0-or-later|
|[dft-siesta](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/SKILL.md)|组织 SIESTA 的原子结构与电子性质计算。|Computational Chemistry|MIT|
|[dft-vasp](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/SKILL.md)|准备和分析 VASP 第一性原理计算任务。|Computational Chemistry|LGPL-3.0-or-later|
|[dftbplus](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/SKILL.md)|整理 DFTB+ 紧束缚近似计算和结果。|Computational Chemistry|LGPL-3.0-or-later|
|[dos](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/dos/SKILL.md)|dft-gpaw · 计算电子态密度。|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[dos](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/dos/SKILL.md)|dft-vasp · 计算电子态密度。|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/electronic/SKILL.md)|dft-abinit · 进行电子结构计算与结果分析。|Computational Chemistry / dft-abinit|MIT|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/electronic/SKILL.md)|dft-cp2k · 进行电子结构计算与结果分析。|Computational Chemistry / dft-cp2k|MIT|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/electronic/SKILL.md)|dft-siesta · 进行电子结构计算与结果分析。|Computational Chemistry / dft-siesta|MIT|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/electronic/SKILL.md)|dftbplus · 进行电子结构计算与结果分析。|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[gjf-flux](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/gjf-flux/SKILL.md)|组装和提取 Gaussian 作业输入文件中的计算与分子信息。|Computational Chemistry|LGPL-3.0-or-later|
|[gpaw](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-calculators/gpaw/SKILL.md)|配置 ASE 中的 GPAW 电子结构计算器。|Computational Chemistry|MIT|
|[neb](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/neb/SKILL.md)|通过 ASE 的弹性带方法研究两种结构之间的反应路径。|Computational Chemistry|MIT|
|[phonopy](third_party/jinzhezenggroup/computational-chemistry-agent-skills/analysis/phonopy/SKILL.md)|利用 Phonopy 分析声子谱及晶格振动性质。|Computational Chemistry|LGPL-3.0-or-later|
|[pycalphad](third_party/K-Dense-AI/scientific-agent-skills/skills/pycalphad/SKILL.md)|计算多组分材料的热力学平衡与相图。|K-Dense AI|MIT|
|[pymatgen](third_party/K-Dense-AI/scientific-agent-skills/skills/pymatgen/SKILL.md)|分析和转换晶体结构及材料计算数据。|K-Dense AI|MIT|
|[pymatgen-structure](third_party/jinzhezenggroup/computational-chemistry-agent-skills/data-processing/pymatgen-structure/SKILL.md)|用 pymatgen 读写、分析和操作原子与晶体结构。|Computational Chemistry|LGPL-3.0-or-later|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/relax/SKILL.md)|ase-workflows · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / ase-workflows|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/relax/SKILL.md)|dft-abinit · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / dft-abinit|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/relax/SKILL.md)|dft-cp2k · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / dft-cp2k|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/relax/SKILL.md)|dft-gpaw · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/relax/SKILL.md)|dft-siesta · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / dft-siesta|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/relax/SKILL.md)|dft-vasp · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/relax/SKILL.md)|dftbplus · 优化给定结构的几何构型，检查弛豫结果。|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[rowan](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/rowan/SKILL.md) ↗|通过 Rowan 查询构象、pKa、对接、MSA、复合物共折叠和分子模拟任务。|K-Dense AI|专有|
|[rowan](https://github.com/K-Dense-AI/drug-discovery-agent-skills/blob/bad5374b43ee2f76692fcb01f182f4440218909a/skills/rowan/SKILL.md) ↗|通过 Rowan 查询构象、pKa、对接、MSA、复合物共折叠和分子模拟任务。|K-Dense · Drug Discovery|专有|
|[run-gauss](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/run-gauss/SKILL.md)|整理 Gaussian 运行环境和计算任务的提交方式。|Computational Chemistry|LGPL-3.0-or-later|
|[scout-tech-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/scout-tech-landscape/SKILL.md) ↗|比较材料技术路线和研究趋势。|Patsnap|授权未明确|
|[scout-tech-landscape-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/scout-tech-landscape-zhcn/SKILL.md) ↗|比较材料技术路线和研究趋势。|Patsnap|授权未明确|
|[solve-tech-problems](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/solve-tech-problems/SKILL.md) ↗|结合组成、工艺与性能分析材料问题。|Patsnap|授权未明确|
|[solve-tech-problems-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/solve-tech-problems-zhcn/SKILL.md) ↗|结合组成、工艺与性能分析材料问题。|Patsnap|授权未明确|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/static/SKILL.md)|ase-workflows · 设置固定几何构型的单点计算。|Computational Chemistry / ase-workflows|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/static/SKILL.md)|dft-abinit · 设置固定几何构型的单点计算。|Computational Chemistry / dft-abinit|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/static/SKILL.md)|dft-cp2k · 设置固定几何构型的单点计算。|Computational Chemistry / dft-cp2k|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/static/SKILL.md)|dft-gpaw · 设置固定几何构型的单点计算。|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/static/SKILL.md)|dft-siesta · 设置固定几何构型的单点计算。|Computational Chemistry / dft-siesta|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/static/SKILL.md)|dft-vasp · 设置固定几何构型的单点计算。|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/static/SKILL.md)|dftbplus · 设置固定几何构型的单点计算。|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[tech-to-product](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/tech-to-product/SKILL.md) ↗|分析新材料的产品应用方向。|Patsnap|授权未明确|
|[tech-to-product-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/tech-to-product-zhcn/SKILL.md) ↗|分析新材料的产品应用方向。|Patsnap|授权未明确|
|[tooluniverse-inorganic-physical-chemistry](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-inorganic-physical-chemistry/SKILL.md)|分析晶体结构、配位几何、热力学和电子结构。|ToolUniverse|Apache-2.0|
|[understand-technology](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/understand-technology/SKILL.md) ↗|解释材料结构、加工与性能的关系。|Patsnap|授权未明确|
|[understand-technology-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/understand-technology-zhcn/SKILL.md) ↗|解释材料结构、加工与性能的关系。|Patsnap|授权未明确|
|[xtb](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/xtb/SKILL.md)|使用 xTB 进行半经验量子化学计算。|Computational Chemistry|LGPL-3.0-or-later|
|[xtbloom-integrate-ase-dpdata](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/xtbloom-integrate-ase-dpdata/SKILL.md)|将 xTBloom 计算接入 ASE 和 dpdata。|Computational Chemistry|LGPL-3.0|
|[xtbloom-run-python-inference](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/xtbloom-run-python-inference/SKILL.md)|用 Python 调用 xTBloom 模型进行推理。|Computational Chemistry|LGPL-3.0|

</details>

<details>
<summary><strong>机器学习势能面</strong> (7)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[deepmd-finetune-dpa3](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/deepmd-finetune-dpa3/SKILL.md)|在 DeePMD-kit 中微调 DPA3 预训练势能模型。|Computational Chemistry|LGPL-3.0-or-later|
|[deepmd-python-inference](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/deepmd-python-inference/SKILL.md)|从 Python 调用 DeepMD 模型预测能量和原子受力。|Computational Chemistry|LGPL-3.0-or-later|
|[deepmd-train](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/deepmd-train/SKILL.md)|配置和检查 DeepMD 势能模型训练任务。|Computational Chemistry|LGPL-3.0-or-later|
|[dpdata-driver](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdata-driver/SKILL.md)|在 dpdata 中配置计算驱动程序并管理结构标注。|Computational Chemistry|LGPL-3.0-or-later|
|[dpdata-minimizer](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdata-minimizer/SKILL.md)|用 dpdata 优化结构的几何构型。|Computational Chemistry|LGPL-3.0|
|[dpgen-simplify](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/dpgen-simplify/SKILL.md)|从重复的 DeepMD 数据集中筛选代表性构型。|Computational Chemistry|LGPL-3.0-or-later|
|[mace](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-calculators/mace/SKILL.md)|在 ASE 中将 MACE 机器学习原子间势配置为计算器。|Computational Chemistry|MIT|

</details>

<details>
<summary><strong>蛋白质构象集合采样</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[alphaflow-ensemble](third_party/devxia/pie-protein-design-skills/skills/alphaflow-ensemble/SKILL.md)|用 AlphaFlow 或 ESMFlow 生成模型对同一蛋白质的多种构象进行采样。|PIE Protein Design|MIT|
|[bioemu-ensemble](third_party/devxia/pie-protein-design-skills/skills/bioemu-ensemble/SKILL.md)|用 BioEmu 从蛋白质序列直接采样平衡态构象集合。|PIE Protein Design|MIT|
|[bioemu-sample](third_party/matsunagalab/mdclaw/skills/bioemu-sample/SKILL.md)|用 BioEmu 采样单体蛋白构象，作为后续分子动力学研究的候选初始结构。|MDClaw|MIT|
|[molclaw-run-bioemu](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-run-bioemu/SKILL.md)|用 BioEmu 从蛋白质序列采样多种构象并提取结构用于分析。|MolClaw|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=chemistry) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=chemistry&rank=stars)

<a name="area-clinical"></a>

## 疾病与临床转化

<details>
<summary><strong>疾病与表型研究</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[sematyp](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_disease/sematyp/SKILL.md) ↗|使用 SemaTyP 图谱查找药物与疾病的关系及重定位线索。|DrugClaw|授权未明确|
|[tooluniverse-aging-senescence](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-aging-senescence/SKILL.md)|检索衰老与细胞衰老相关基因、表型及机制证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-disease-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-disease-research/SKILL.md)|汇总疾病的遗传、机制、通路、药物和临床证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-infectious-disease](THIRD_PARTY_NOTICES.md#source-register) ↗|疾病与表型研究 · infectious disease|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>肿瘤与精准医学</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cbioportal-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cbioportal-skill/SKILL.md) ↗|检索肿瘤队列的体细胞变异、拷贝数和相关临床信息。|Life Sciences Research|授权未明确|
|[cbioportal-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cbioportal-skill/SKILL.md) ↗|检索肿瘤队列的体细胞变异、拷贝数和相关临床信息。|Life Sciences Databases|提供方条款|
|[tooluniverse-cancer-classification](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cancer-classification/SKILL.md)|整理肿瘤类型、分子亚型及相应分类证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-cancer-genomics-tcga](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cancer-genomics-tcga/SKILL.md)|检索 TCGA 癌症队列，分析基因组改变与临床特征。|ToolUniverse|Apache-2.0|
|[tooluniverse-precision-oncology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-precision-oncology/SKILL.md)|整合肿瘤分子改变、靶向药物与临床研究证据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>生物标志物与诊断</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[biomarker-discovery](third_party/awslabs/hcls-agent-skills/skills/biomarker-discovery/SKILL.md)|从组学和临床数据中查找并评估候选生物标志物。|AWS HCLS|MIT-0|
|[organ-aging-studio](third_party/ClawBio/ClawBio/skills/organ-aging-studio/SKILL.md)|分析蛋白组年龄时钟中的器官差异与蛋白贡献。|ClawBio|MIT|
|[tooluniverse-diagnostic-test-evaluation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-diagnostic-test-evaluation/SKILL.md)|计算诊断试验的灵敏度、特异度和预测性能。|ToolUniverse|Apache-2.0|
|[tooluniverse-precision-medicine-stratification](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-precision-medicine-stratification/SKILL.md)|根据分子和临床证据划分研究人群。|ToolUniverse|Apache-2.0|
|[translational-research](third_party/awslabs/hcls-agent-skills/skills/translational-research/SKILL.md)|关联基础研究、临床表型及生物标志物证据。|AWS HCLS|MIT-0|

</details>

<details>
<summary><strong>临床试验与研究设计</strong> (15)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cdisc-compliance](third_party/awslabs/hcls-agent-skills/skills/cdisc-compliance/SKILL.md)|校验临床研究数据与 CDISC 标准的一致性。|AWS HCLS|MIT-0|
|[clinical-data-standards](third_party/awslabs/hcls-agent-skills/skills/clinical-data-standards/SKILL.md)|对照临床试验数据标准检查字段和数据结构。|AWS HCLS|MIT-0|
|[clinical-trial-finder](third_party/ClawBio/ClawBio/skills/clinical-trial-finder/SKILL.md)|根据基因、变异或疾病检索美国与欧洲的临床试验记录。|ClawBio|MIT|
|[clinical-trial-ipd-sim](third_party/RConsortium/pharma-skills/clinical-trial-ipd-sim/SKILL.md)|按注册试验信息模拟个体级临床研究数据。|R Consortium|MIT|
|[clinical-trials-database](third_party/google-deepmind/science-skills/skills/clinical_trials_database/SKILL.md)|按疾病、药物、阶段和地区检索 ClinicalTrials.gov 注册研究。|DeepMind Science|Apache-2.0|
|[clinicaltrials](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/clinicaltrials/SKILL.md)|通过 ClinicalTrials.gov v2 查询试验记录、状态和研究字段。|K-Dense · Drug Discovery|MIT|
|[clinicaltrials-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinicaltrials-skill/SKILL.md) ↗|通过 ClinicalTrials.gov v2 查询试验记录、状态和研究字段。|Life Sciences Research|授权未明确|
|[clinicaltrials-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinicaltrials-skill/SKILL.md) ↗|通过 ClinicalTrials.gov v2 查询试验记录、状态和研究字段。|Life Sciences Databases|提供方条款|
|[dose-response](third_party/RConsortium/pharma-skills/dose-response/SKILL.md)|依据临床试验分析方案，使用方差分析或协方差分析评估剂量与反应的关系。|R Consortium|MIT|
|[edc-data-validation](third_party/awslabs/hcls-agent-skills/skills/edc-data-validation/SKILL.md)|检查临床电子数据采集系统中的缺失、异常和逻辑冲突。|AWS HCLS|MIT-0|
|[gsdose](third_party/RConsortium/pharma-skills/gsdose/SKILL.md)|设计和分析含剂量选择的自适应 II/III 期试验。|R Consortium|MIT|
|[paperclip](third_party/K-Dense-AI/scientific-agent-skills/skills/paperclip/SKILL.md)|查询生物医学论文、监管文件、临床试验和蛋白记录。|K-Dense AI|MIT|
|[tooluniverse-clinical-trial-design](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-trial-design/SKILL.md)|结合终点、对照、人群和可行性评估试验设计。|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-trial-matching](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-trial-matching/SKILL.md)|根据研究条件和入排标准筛选相关临床试验。|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-trial-protocol](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-trial-protocol/SKILL.md)|整理临床试验的研究目的、终点、人群和方案文档。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>真实世界与流行病学</strong> (5)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[pharmacoepidemiology](third_party/awslabs/hcls-agent-skills/skills/pharmacoepidemiology/SKILL.md)|利用人群数据研究用药模式、临床结局与安全性。|AWS HCLS|MIT-0|
|[rwd-cohort-analysis](third_party/awslabs/hcls-agent-skills/skills/rwd-cohort-analysis/SKILL.md)|利用真实世界数据建立研究队列并比较结局。|AWS HCLS|MIT-0|
|[tooluniverse-clinical-data-integration](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-data-integration/SKILL.md)|统一临床数据中的字段、编码及不同来源的记录。|ToolUniverse|Apache-2.0|
|[tooluniverse-cost-effectiveness](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cost-effectiveness/SKILL.md)|评估医疗方案的成本、结局和增量成本效果。|ToolUniverse|Apache-2.0|
|[tooluniverse-epidemiological-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-epidemiological-analysis/SKILL.md)|分析人群健康数据中的发病、暴露和风险关联。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>临床信息与决策</strong> (21)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[claims-analytics](third_party/awslabs/hcls-agent-skills/skills/claims-analytics/SKILL.md)|分析医疗理赔数据中的服务使用和费用。|AWS HCLS|MIT-0|
|[claims-billing-rules](third_party/awslabs/hcls-agent-skills/skills/claims-billing-rules/SKILL.md)|核对理赔记录、医疗服务编码与计费规则。|AWS HCLS|MIT-0|
|[clinical-decision-support](third_party/K-Dense-AI/scientific-agent-skills/skills/clinical-decision-support/SKILL.md)|整理临床研究证据与决策支持资料。|K-Dense AI|MIT|
|[clinical-reports](third_party/K-Dense-AI/scientific-agent-skills/skills/clinical-reports/SKILL.md)|生成并核查病例、诊断、试验和安全报告的文档结构。|K-Dense AI|MIT|
|[coordination-of-benefits](third_party/awslabs/hcls-agent-skills/skills/coordination-of-benefits/SKILL.md)|整理多重医保保障下的支付顺序及理赔规则。|AWS HCLS|MIT-0|
|[ehr-data-parsing](third_party/awslabs/hcls-agent-skills/skills/ehr-data-parsing/SKILL.md)|从电子病历记录解析结构化临床字段。|AWS HCLS|MIT-0|
|[hedis-measure-specification](third_party/awslabs/hcls-agent-skills/skills/hedis-measure-specification/SKILL.md)|查询 HEDIS 医疗质量指标的定义及计算口径。|AWS HCLS|MIT-0|
|[ncbi-clinicaltables-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-clinicaltables-skill/SKILL.md) ↗|查找标准临床术语与医学编码。|Life Sciences Research|授权未明确|
|[ncbi-clinicaltables-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-clinicaltables-skill/SKILL.md) ↗|查找标准临床术语与医学编码。|Life Sciences Databases|提供方条款|
|[pa-clinical-policy](third_party/awslabs/hcls-agent-skills/skills/pa-clinical-policy/SKILL.md)|分析医保事先授权的临床政策与适用条件。|AWS HCLS|MIT-0|
|[pa-decision-automation](third_party/awslabs/hcls-agent-skills/skills/pa-decision-automation/SKILL.md)|组织医疗服务事先授权规则和判定流程。|AWS HCLS|MIT-0|
|[provider-denial-workup](third_party/awslabs/hcls-agent-skills/skills/provider-denial-workup/SKILL.md)|梳理医疗理赔拒付原因和复核所需证据。|AWS HCLS|MIT-0|
|[pyhealth](third_party/K-Dense-AI/scientific-agent-skills/skills/pyhealth/SKILL.md)|通过 PyHealth 组织电子病历数据及预测任务。|K-Dense AI|MIT|
|[quality-measures](third_party/awslabs/hcls-agent-skills/skills/quality-measures/SKILL.md)|整理医疗质量指标的定义、计算和报告。|AWS HCLS|MIT-0|
|[risk-adjustment](third_party/awslabs/hcls-agent-skills/skills/risk-adjustment/SKILL.md)|处理医疗编码和人群风险调整评分。|AWS HCLS|MIT-0|
|[risk-adjustment-strategy](third_party/awslabs/hcls-agent-skills/skills/risk-adjustment-strategy/SKILL.md)|评估医疗人群风险调整方法及应用策略。|AWS HCLS|MIT-0|
|[risk-stratification-indices](third_party/awslabs/hcls-agent-skills/skills/risk-stratification-indices/SKILL.md)|比较临床和行政数据常用的风险分层指数。|AWS HCLS|MIT-0|
|[tooluniverse-clinical-guidelines](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-guidelines/SKILL.md)|查找临床指南、适用人群和推荐依据。|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-risk-scoring](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-risk-scoring/SKILL.md)|整理临床量表的适用条件、风险评分和解释。|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-terminology-lookup](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-terminology-lookup/SKILL.md)|查找临床术语、标准编码与对应关系。|ToolUniverse|Apache-2.0|
|[treatment-plans](third_party/K-Dense-AI/scientific-agent-skills/skills/treatment-plans/SKILL.md)|将已确认的临床决策整理成结构化治疗计划文档。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>监管与药物警戒</strong> (20)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[admiral](third_party/RConsortium/pharma-skills/admiral/SKILL.md)|说明如何用 R 的 admiral 系列包派生 ADaM 分析数据集。|R Consortium|MIT|
|[admiral-adae](third_party/RConsortium/pharma-skills/admiral/admiral-adae/SKILL.md)|从临床试验数据派生 ADaM 不良事件分析集。|R Consortium|MIT|
|[admiral-adrs](third_party/RConsortium/pharma-skills/admiral/admiral-adrs/SKILL.md)|构建肿瘤疗效和应答分析数据集。|R Consortium|MIT|
|[admiral-adsl](third_party/RConsortium/pharma-skills/admiral/admiral-adsl/SKILL.md)|构建受试者层面的 ADaM 分析数据集。|R Consortium|MIT|
|[admiral-adtte](third_party/RConsortium/pharma-skills/admiral/admiral-adtte/SKILL.md)|构建事件发生时间及删失分析数据集。|R Consortium|MIT|
|[admiral-bds](third_party/RConsortium/pharma-skills/admiral/admiral-bds/SKILL.md)|按 ADaM 基本数据结构整理实验室指标和生命体征。|R Consortium|MIT|
|[ADReCS-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/adrecs/SKILL.md) ↗|查询 ADReCS 药物不良反应分类、术语及对应药物。|DrugClaw|授权未明确|
|[faers-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/faers/SKILL.md) ↗|从 FDA 自发报告系统查找可疑药物与不良事件记录。|DrugClaw|授权未明确|
|[fda](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/fda/SKILL.md) ↗|检索 openFDA 的药品、器械、不良事件、召回及注册信息。|VenusFactory2|VenusFactory 非商业|
|[medical-device-software-compliance](third_party/awslabs/hcls-agent-skills/skills/medical-device-software-compliance/SKILL.md)|对照监管要求审查医疗器械软件资料。|AWS HCLS|MIT-0|
|[nsides-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/nsides/SKILL.md) ↗|对照 nSIDES 系列数据库中的药物副作用记录。|DrugClaw|授权未明确|
|[openfda](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/openfda/SKILL.md)|查询 FDA 药品上市后不良事件、批准历史和标签资料。|K-Dense · Drug Discovery|MIT|
|[openfda-database](third_party/google-deepmind/science-skills/skills/openfda_database/SKILL.md)|查询 openFDA 的药物、器械、食品等监管和安全数据。|DeepMind Science|Apache-2.0|
|[sdtm-oak](third_party/RConsortium/pharma-skills/sdtm-oak/SKILL.md)|将原始临床数据映射到 CDISC SDTM 数据域。|R Consortium|MIT|
|[sider](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/sider/SKILL.md) ↗|从 SIDER 检索上市药物记录的副作用。|DrugClaw|授权未明确|
|[submission-reviewability](third_party/RConsortium/pharma-skills/submission-reviewability/SKILL.md)|检查使用 R 编制的申报分析包能否被复现和审阅。|R Consortium|MIT|
|[tooluniverse-adverse-event-detection](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-adverse-event-detection/SKILL.md)|查找并评估药物不良事件报告中的统计信号。|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-regulatory](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-regulatory/SKILL.md)|检索药物审批、标签及监管信息。|ToolUniverse|Apache-2.0|
|[tooluniverse-pharmacovigilance](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pharmacovigilance/SKILL.md)|整合药物不良反应记录、标签与监管证据，核对安全信号。|ToolUniverse|Apache-2.0|
|[tooluniverse-product-safety-surveillance](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-product-safety-surveillance/SKILL.md)|归纳产品上市后的安全事件、报告与警戒信号。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>健康与营养</strong> (2)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[profile-report](third_party/ClawBio/ClawBio/skills/profile-report/SKILL.md)|将多项基因组分析结果整合为个人遗传信息报告。|ClawBio|MIT|
|[tooluniverse-nutrition-food-composition](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-nutrition-food-composition/SKILL.md)|查询食物成分和营养素含量。|ToolUniverse|Apache-2.0|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=clinical) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=clinical&rank=stars)

<a name="area-imaging"></a>

## 成像与神经科学

<details>
<summary><strong>显微与细胞图像</strong> (4)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[cell-detection](third_party/ClawBio/ClawBio/skills/cell-detection/SKILL.md)|在荧光显微图像中分割细胞并统计形态特征。|ClawBio|MIT|
|[cellprofiler](third_party/K-Dense-AI/scientific-agent-skills/skills/cellprofiler/SKILL.md)|组织显微图像的细胞分割、定量和形态学分析。|K-Dense AI|MIT|
|[omero-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/omero-integration/SKILL.md)|管理 OMERO 中的显微图像、标注和元数据。|K-Dense AI|MIT|
|[tooluniverse-image-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-image-analysis/SKILL.md)|分析生物图像，量化图像中的结构及表型。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>数字病理</strong> (3)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[digital-pathology](third_party/awslabs/hcls-agent-skills/skills/digital-pathology/SKILL.md)|分析数字病理切片和组织图像。|AWS HCLS|MIT-0|
|[histolab](third_party/K-Dense-AI/scientific-agent-skills/skills/histolab/SKILL.md)|读取组织病理全切片图像并提取组织图块。|K-Dense AI|Apache-2.0|
|[pathml](third_party/K-Dense-AI/scientific-agent-skills/skills/pathml/SKILL.md)|处理和分析病理切片及组织图像。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>医学影像</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[dicom-processing](third_party/awslabs/hcls-agent-skills/skills/dicom-processing/SKILL.md)|读取医学影像 DICOM 文件及其元数据。|AWS HCLS|MIT-0|
|[imaging-data-commons](third_party/K-Dense-AI/scientific-agent-skills/skills/imaging-data-commons/SKILL.md)|检索 NCI 影像数据共享平台中的病例与医学图像。|K-Dense AI|MIT|
|[imaging-study-design](third_party/awslabs/hcls-agent-skills/skills/imaging-study-design/SKILL.md)|规划医学影像研究的人群、标注和评价指标。|AWS HCLS|MIT-0|
|[pydicom](third_party/K-Dense-AI/scientific-agent-skills/skills/pydicom/SKILL.md)|读取、修改和检查 DICOM 图像与元数据。|K-Dense AI|MIT|
|[radiology-preprocessing](third_party/awslabs/hcls-agent-skills/skills/radiology-preprocessing/SKILL.md)|整理放射影像数据的预处理和质量检查。|AWS HCLS|MIT-0|
|[tooluniverse-medical-imaging-radiology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-medical-imaging-radiology/SKILL.md)|整理医学影像及放射学数据的分析和解读任务。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>神经科学与电生理</strong> (6)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bids](third_party/K-Dense-AI/scientific-agent-skills/skills/bids/SKILL.md)|按 BIDS 标准组织和检查神经影像数据。|K-Dense AI|CC BY 4.0|
|[neurokit2](third_party/K-Dense-AI/scientific-agent-skills/skills/neurokit2/SKILL.md)|处理心电、皮电等生理信号并提取特征。|K-Dense AI|MIT|
|[neuropixels-analysis](third_party/K-Dense-AI/scientific-agent-skills/skills/neuropixels-analysis/SKILL.md)|处理 Neuropixels 神经电生理记录及神经元放电数据。|K-Dense AI|MIT|
|[nwb-conversion](third_party/K-Dense-AI/scientific-agent-skills/skills/nwb-conversion/SKILL.md)|将神经科学采集数据转换为 NWB 并核查时间轴及元数据。|K-Dense AI|MIT|
|[tooluniverse-neuroscience](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-neuroscience/SKILL.md)|检索神经科学数据和脑区、细胞及功能关联。|ToolUniverse|Apache-2.0|
|[tooluniverse-neurosynth-meta-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-neurosynth-meta-analysis/SKILL.md)|用 Neurosynth 汇总脑成像研究中的术语与脑区关联。|ToolUniverse|Apache-2.0|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=imaging) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=imaging&rank=stars)

<a name="area-methods"></a>

## 数据与研究方法

<details>
<summary><strong>数据资源与本体</strong> (27)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[27_ATC_DDD](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/atc/SKILL.md) ↗|查询 WHO ATC 药物分类编码与限定日剂量。|DrugClaw|授权未明确|
|[52_NDF_RT](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/ndfrt/SKILL.md) ↗|查找 NDF-RT 药物机制、生理效应和术语关系。|DrugClaw|授权未明确|
|[bio-database-fetch](third_party/ssinder/bioinformatics-agent-skills/skills/bio-database-fetch/SKILL.md)|按化合物或基因标识整理数据库属性和交叉引用。|Bioinformatics Agent|MIT|
|[bioproject-search](third_party/ssinder/bioinformatics-agent-skills/skills/bioproject-search/SKILL.md)|查询 NCBI BioProject 项目说明、物种和关联数据。|Bioinformatics Agent|MIT|
|[bioservices](third_party/K-Dense-AI/scientific-agent-skills/skills/bioservices/SKILL.md)|从 Python 访问多种生命科学数据库及网络服务。|K-Dense AI|GPL-3.0|
|[biostudies-fetch](third_party/ClawBio/ClawBio/skills/biostudies-fetch/SKILL.md)|查询并获取 BioStudies 研究资料及其文件。|ClawBio|MIT|
|[chebi-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/chebi/SKILL.md) ↗|在 ChEBI 核对化学实体及本体编号。|DrugClaw|授权未明确|
|[database-lookup](third_party/K-Dense-AI/scientific-agent-skills/skills/database-lookup/SKILL.md)|在科研数据库中查找实体、标识符和关联记录。|K-Dense AI|MIT|
|[datalad](third_party/K-Dense-AI/scientific-agent-skills/skills/datalad/SKILL.md)|跟踪科研数据集、文件版本及分析来源。|K-Dense AI|MIT|
|[efo-ontology-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/efo-ontology-skill/SKILL.md) ↗|检索 EFO 实验因素本体的术语和层级。|Life Sciences Research|授权未明确|
|[efo-ontology-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/efo-ontology-skill/SKILL.md) ↗|检索 EFO 实验因素本体的术语和层级。|Life Sciences Databases|提供方条款|
|[embl-ebi-ols](third_party/google-deepmind/science-skills/skills/embl_ebi_ols/SKILL.md)|使用 EBI OLS 查找生物医学本体、术语和关系。|DeepMind Science|Apache-2.0|
|[ena-download](third_party/ssinder/bioinformatics-agent-skills/skills/ena-download/SKILL.md)|从 ENA 获取测序数据的下载信息与校验值。|Bioinformatics Agent|MIT|
|[ena-fetch](third_party/ClawBio/ClawBio/skills/ena-fetch/SKILL.md)|检索欧洲核苷酸档案库的测序数据与元数据。|ClawBio|MIT|
|[hugging-science](third_party/K-Dense-AI/scientific-agent-skills/skills/hugging-science/SKILL.md)|检索 Hugging Face 平台上的科学数据集与模型资源。|K-Dense AI|MIT|
|[lamindb](third_party/K-Dense-AI/scientific-agent-skills/skills/lamindb/SKILL.md)|组织生物数据、元数据、版本和分析来源。|K-Dense AI|Apache-2.0|
|[ncbi-entrez-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) ↗|通过 Entrez 检索 NCBI 的文献和生物医学数据库记录。|Life Sciences Research|授权未明确|
|[ncbi-entrez-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) ↗|通过 Entrez 检索 NCBI 的文献和生物医学数据库记录。|Life Sciences Databases|提供方条款|
|[ncbi-entrez-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) ↗|通过 Entrez 检索 NCBI 的文献和生物医学数据库记录。|Life Sciences Literature|提供方条款|
|[ontology-term-resolution](third_party/K-Dense-AI/scientific-agent-skills/skills/ontology-term-resolution/SKILL.md)|解析生物医学术语，获取标准本体编号及同义词。|K-Dense AI|MIT|
|[pytdc](third_party/K-Dense-AI/scientific-agent-skills/skills/pytdc/SKILL.md)|读取 Therapeutics Data Commons 数据集，按具体任务的数据划分和评测指标比较模型。|K-Dense AI|MIT|
|[pytdc](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/pytdc/SKILL.md)|读取 Therapeutics Data Commons 数据集，按具体任务的数据划分和评测指标比较模型。|K-Dense · Drug Discovery|MIT|
|[roda-open-data](third_party/awslabs/hcls-agent-skills/skills/roda-open-data/SKILL.md)|在 AWS 开放数据登记库查找科研数据集。|AWS HCLS|MIT-0|
|[rxnorm-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/rxnorm/SKILL.md) ↗|在 RxNorm 中规范化药名并查找对应编码。|DrugClaw|授权未明确|
|[tiledbvcf](third_party/K-Dense-AI/scientific-agent-skills/skills/tiledbvcf/SKILL.md)|用 TileDB-VCF 存储和检索已有的基因组变异记录。|K-Dense AI|MIT|
|[tooluniverse-bioinformatics-resource-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-bioinformatics-resource-discovery/SKILL.md)|根据分析任务寻找可用的软件、数据库、API 或教学资料。|ToolUniverse|Apache-2.0|
|[tooluniverse-dataset-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-dataset-discovery/SKILL.md)|根据研究问题定位公开数据集并核对其元数据。|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>分析流程与复现</strong> (24)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[bio-orchestrator](third_party/ClawBio/ClawBio/skills/bio-orchestrator/SKILL.md)|识别生信数据类型，并将研究问题分配到相关分析技能。|ClawBio|MIT|
|[bioconductor-bridge](third_party/ClawBio/ClawBio/skills/bioconductor-bridge/SKILL.md)|查找 Bioconductor 包、分析方案及其运行环境。|ClawBio|MIT|
|[bioinformatics-on-healthomics](third_party/awslabs/hcls-agent-skills/skills/bioinformatics-on-healthomics/SKILL.md)|规划在 AWS HealthOmics 上进行的生信分析和计算流程。|AWS HCLS|MIT-0|
|[design-ngs-analysis](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|根据研究问题与现有数据规划测序分析。|NGS Analysis Workbench|提供方条款|
|[dnanexus-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/dnanexus-integration/SKILL.md)|管理 DNAnexus 云端的数据与分析流程。|K-Dense AI|MIT|
|[flow-bio](third_party/ClawBio/ClawBio/skills/flow-bio/SKILL.md)|查询 Flow.bio 平台上的项目、样本和分析流程。|ClawBio|MIT|
|[galaxy-bridge](third_party/ClawBio/ClawBio/skills/galaxy-bridge/SKILL.md)|按分析任务检索 Galaxy 工具和工作流。|ClawBio|MIT|
|[illumina-bridge](third_party/ClawBio/ClawBio/skills/illumina-bridge/SKILL.md)|导入 Illumina DRAGEN 输出，衔接本地分析。|ClawBio|MIT|
|[latchbio-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/latchbio-integration/SKILL.md)|在 Latch 平台管理可复现的生信工作流和数据。|K-Dense AI|MIT|
|[next-steps](third_party/devxia/pie-protein-design-skills/skills/next-steps/SKILL.md)|按设计流程当前进度识别后续任务。|PIE Protein Design|MIT|
|[nextflow](third_party/K-Dense-AI/scientific-agent-skills/skills/nextflow/SKILL.md)|编写、运行和排查 Nextflow 分析流程。|K-Dense AI|Apache-2.0|
|[nextflow-development](third_party/anthropics/knowledge-work-plugins/bio-research/skills/nextflow-development/SKILL.md)|选择并运行 nf-core 流程，检查输入、运行状态和输出。|Anthropic|Apache-2.0|
|[ngs-analysis-router](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-analysis-router/SKILL.md) ↗|根据输入文件和研究问题匹配相应的测序分析流程。|NGS Analysis|授权未明确|
|[ngs-analysis-workbench](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|在 NGS 分析工作台选择数据解读、方案设计或运行任务。|NGS Analysis Workbench|提供方条款|
|[periodic-summary](third_party/devxia/pie-protein-design-skills/skills/periodic-summary/SKILL.md)|汇总设计任务阶段进度与阶段性结果。|PIE Protein Design|MIT|
|[quickstart-guide](third_party/devxia/pie-protein-design-skills/skills/quickstart-guide/SKILL.md)|浏览 PIE 的蛋白设计入门流程。|PIE Protein Design|MIT|
|[repro-enforcer](third_party/ClawBio/ClawBio/skills/repro-enforcer/SKILL.md)|将分析环境、流程与依赖整理成可复现的计算包。|ClawBio|MIT|
|[rfd4-proteina-campaign](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-campaign/SKILL.md)|汇总多轮 RFD4-Proteina 设计、预测和指标的来源记录。|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-proteina-package](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-package/SKILL.md)|汇集设计结构、回折结果、筛选条件和评分，打包为归档文件。|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[run-ngs-analysis](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|检查计算环境与测序流程的匹配情况并管理分析任务。|NGS Analysis Workbench|提供方条款|
|[tooluniverse-data-wrangling](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-data-wrangling/SKILL.md)|对科研数据表做字段整理、转换、合并和质量检查。|ToolUniverse|Apache-2.0|
|[tooluniverse-nfcore-pipelines](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-nfcore-pipelines/SKILL.md)|查找 nf-core 生信流程，整理输入要求与结果。|ToolUniverse|Apache-2.0|
|[understand-ngs-data](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|识别测序文件、参考、样本元数据及其分析阶段。|NGS Analysis Workbench|提供方条款|
|[understand-ngs-results](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|解读测序结果与质量指标，整理结论及其适用范围。|NGS Analysis Workbench|提供方条款|

</details>

<details>
<summary><strong>生物统计与实验设计</strong> (15)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[clinical-trial-simulation](third_party/RConsortium/pharma-skills/clinical-trial-simulation/SKILL.md)|用 TrialSimulator 设计和模拟试验并核对统计假设。|R Consortium|MIT|
|[experimental-design](third_party/K-Dense-AI/scientific-agent-skills/skills/experimental-design/SKILL.md)|梳理可检验假设、对照、重复和实验评价指标。|K-Dense AI|MIT|
|[exploratory-data-analysis](third_party/K-Dense-AI/scientific-agent-skills/skills/exploratory-data-analysis/SKILL.md)|探索数据分布、缺失值、异常和变量间关系。|K-Dense AI|MIT|
|[group-sequential-design](third_party/RConsortium/pharma-skills/group-sequential-design/SKILL.md)|设计带有期中分析的组序贯临床试验。|R Consortium|MIT|
|[km-digitizer](third_party/RConsortium/pharma-skills/km-digitizer/SKILL.md)|从生存曲线图提取坐标、估计个体时间数据并整理生存统计。|R Consortium|MIT|
|[pymc](third_party/K-Dense-AI/scientific-agent-skills/skills/pymc/SKILL.md)|建立贝叶斯模型并分析采样诊断和后验分布。|K-Dense AI|Apache-2.0|
|[rounding](third_party/RConsortium/pharma-skills/rounding/SKILL.md)|核对临床报告统计值的 R 与 SAS 舍入规则。|R Consortium|MIT|
|[scikit-survival](third_party/K-Dense-AI/scientific-agent-skills/skills/scikit-survival/SKILL.md)|研究生存时间、删失数据和风险预测性能。|K-Dense AI|MIT|
|[statistical-analysis](third_party/K-Dense-AI/scientific-agent-skills/skills/statistical-analysis/SKILL.md)|选择统计检验，检查假设并解释效应量与不确定性。|K-Dense AI|MIT|
|[statistical-power](third_party/K-Dense-AI/scientific-agent-skills/skills/statistical-power/SKILL.md)|评估统计功效、所需样本量和可检测效应。|K-Dense AI|MIT|
|[statistical-reviewer](https://github.com/RConsortium/pharma-skills/blob/48a5a3b4cb58bec76d0df601d300802585242c00/statistical-reviewer/SKILL.md) ↗|从独立统计审评角度检查临床研究申报资料。|R Consortium|授权未明确|
|[statsmodels](third_party/K-Dense-AI/scientific-agent-skills/skills/statsmodels/SKILL.md)|进行回归、统计推断与时间序列建模。|K-Dense AI|BSD-3-Clause|
|[tooluniverse-meta-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-meta-analysis/SKILL.md)|合并研究效应量，评估异质性和证据稳定性。|ToolUniverse|Apache-2.0|
|[tooluniverse-statistical-modeling](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-statistical-modeling/SKILL.md)|根据数据类型选择统计模型并评估拟合结果。|ToolUniverse|Apache-2.0|
|[uncertainty-and-units](third_party/K-Dense-AI/scientific-agent-skills/skills/uncertainty-and-units/SKILL.md)|核对物理量单位、有效数字和误差传播。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>机器学习与模型评测</strong> (19)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[aeon](third_party/K-Dense-AI/scientific-agent-skills/skills/aeon/SKILL.md)|用 aeon 分析时间序列，处理分类、聚类和预测任务。|K-Dense AI|BSD-3-Clause|
|[arbor](third_party/K-Dense-AI/scientific-agent-skills/skills/arbor/SKILL.md)|用 Arbor 假设树记录研究假设，按统一指标比较多轮实验。|K-Dense AI|MIT|
|[cuequivariance](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cuequivariance/SKILL.md)|使用 NVIDIA 的等变运算库表示和计算分子模型中的张量。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cuequivariance-jax](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cuequivariance-jax/SKILL.md)|在 JAX 中使用 NVIDIA 等变张量计算库构建模型。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cuequivariance-torch](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cuequivariance-torch/SKILL.md)|将 NVIDIA 等变张量计算模块接入 PyTorch 模型。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[geomaster](third_party/K-Dense-AI/scientific-agent-skills/skills/geomaster/SKILL.md)|分析遥感、地理信息和空间统计数据。|K-Dense AI|MIT|
|[ml-researcher](third_party/awslabs/hcls-agent-skills/skills/ml-researcher/SKILL.md)|为医疗和生命科学数据设计机器学习实验与评测。|AWS HCLS|MIT-0|
|[protenix-training](third_party/devxia/pie-protein-design-skills/skills/protenix-training/SKILL.md)|训练或微调 Protenix 结构预测模型。|PIE Protein Design|MIT|
|[pufferlib](third_party/K-Dense-AI/scientific-agent-skills/skills/pufferlib/SKILL.md)|使用 PufferLib 管理强化学习环境与训练评估。|K-Dense AI|MIT|
|[pymoo](third_party/K-Dense-AI/scientific-agent-skills/skills/pymoo/SKILL.md)|进行单目标或多目标优化与帕累托解分析。|K-Dense AI|Apache-2.0|
|[pytorch-lightning](third_party/K-Dense-AI/scientific-agent-skills/skills/pytorch-lightning/SKILL.md)|组织深度学习模型训练、验证和检查点。|K-Dense AI|Apache-2.0|
|[scikit-learn](third_party/K-Dense-AI/scientific-agent-skills/skills/scikit-learn/SKILL.md)|用 scikit-learn 构建数据预处理、分类、回归和评估流程。|K-Dense AI|BSD-3-Clause|
|[shap](third_party/K-Dense-AI/scientific-agent-skills/skills/shap/SKILL.md)|用 SHAP 解释模型预测及特征贡献。|K-Dense AI|MIT|
|[stable-baselines3](third_party/K-Dense-AI/scientific-agent-skills/skills/stable-baselines3/SKILL.md)|使用 Stable-Baselines3 训练和评估强化学习模型。|K-Dense AI|MIT|
|[timesfm-forecasting](third_party/K-Dense-AI/scientific-agent-skills/skills/timesfm-forecasting/SKILL.md)|用 TimesFM 基础模型预测时间序列。|K-Dense AI|Apache-2.0|
|[tooluniverse-ml-inference-utility](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-ml-inference-utility/SKILL.md)|调用 Hugging Face 托管模型完成文本、表征或图像推理。|ToolUniverse|Apache-2.0|
|[torch-geometric](third_party/K-Dense-AI/scientific-agent-skills/skills/torch-geometric/SKILL.md)|用 PyTorch Geometric 构建和评估图神经网络。|K-Dense AI|MIT|
|[transformers](third_party/K-Dense-AI/scientific-agent-skills/skills/transformers/SKILL.md)|使用 Transformers 加载模型，组织推理、微调和评估。|K-Dense AI|Apache-2.0|
|[umap-learn](third_party/K-Dense-AI/scientific-agent-skills/skills/umap-learn/SKILL.md)|使用 UMAP 降维，展示高维数据中的样本结构。|K-Dense AI|BSD-3-Clause|

</details>

<details>
<summary><strong>模型部署与计算环境</strong> (103)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[agent-taskboard-manifest](third_party/jinzhezenggroup/computational-chemistry-agent-skills/agent-workflow/agent-taskboard-manifest/SKILL.md)|定义复杂科研任务的步骤、依赖及执行记录结构。|Computational Chemistry|LGPL-3.0-or-later|
|[batch-submission](third_party/devxia/pie-protein-design-skills/skills/batch-submission/SKILL.md)|提交和管理蛋白设计的批量计算任务。|PIE Protein Design|MIT|
|[boltz-check-status](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-check-status/SKILL.md)|查询 Boltz 计算任务进度及输出状态。|Boltz API CLI|MIT|
|[boltz-cli-setup](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-cli-setup/SKILL.md)|准备 Boltz 命令行工具和服务连接。|Boltz API CLI|MIT|
|[codonfm-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-setup/SKILL.md)|准备并验证 CodonFM 模型、依赖和计算环境。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-setup/SKILL.md)|配置用于 Proteina-Complexa 计算的本地模型和环境。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[config-management](third_party/devxia/pie-protein-design-skills/skills/config-management/SKILL.md)|维护蛋白设计工作流的配置和参数。|PIE Protein Design|MIT|
|[credentials](third_party/google-deepmind/science-skills/skills/credentials/SKILL.md)|核对科研服务所需的访问配置及其可用状态。|DeepMind Science|Apache-2.0|
|[cupotential-install](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-install/SKILL.md)|配置 cuPotential 和所需的计算环境。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[dpdisp-submit](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdisp-submit/SKILL.md)|用 DPDispatcher 在本地计算机或集群上提交并跟踪计算任务。|Computational Chemistry|LGPL-3.0-or-later|
|[error-recovery](third_party/devxia/pie-protein-design-skills/skills/error-recovery/SKILL.md)|诊断蛋白设计任务的失败原因和可恢复步骤。|PIE Protein Design|MIT|
|[get-available-resources](third_party/K-Dense-AI/scientific-agent-skills/skills/get-available-resources/SKILL.md)|检查可用 CPU、GPU、内存与存储资源。|K-Dense AI|MIT|
|[host-and-share-remote-tool](third_party/mims-harvard/ToolUniverse/skills/host-and-share-remote-tool/SKILL.md)|配置 ToolUniverse 远程工具的托管与共享。|ToolUniverse|Apache-2.0|
|[hpc-run](third_party/matsunagalab/mdclaw/skills/hpc-run/SKILL.md)|使用 Slurm 管理 MDClaw 集群计算任务和状态。|MDClaw|MIT|
|[install-guide](third_party/devxia/pie-protein-design-skills/skills/install-guide/SKILL.md)|查询蛋白设计工具的安装要求及环境准备说明。|PIE Protein Design|MIT|
|[kermt-monitor](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-monitor/SKILL.md)|检查 KERMT 预训练与微调作业的运行状态。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-setup/SKILL.md)|配置 KERMT 的依赖、模型与运行环境。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[modal](third_party/K-Dense-AI/scientific-agent-skills/skills/modal/SKILL.md)|管理 Modal 云端计算环境、函数和任务资源。|K-Dense AI|Apache-2.0|
|[ngs-runtime-env](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-runtime-env/SKILL.md) ↗|检查测序分析所需的计算环境与依赖。|NGS Analysis|授权未明确|
|[optimize-for-gpu](third_party/K-Dense-AI/scientific-agent-skills/skills/optimize-for-gpu/SKILL.md)|评估计算任务的 GPU 适配与性能优化方式。|K-Dense AI|MIT|
|[platforms-performance](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/platforms-performance/SKILL.md) ↗|比较 OpenMM 的计算平台与模拟性能。|OpenMM · AREX|多种许可|
|[pyrosetta-setup](third_party/ekko8600/enzyme_design_harness/src/enzyme_core/skills/utilities/pyrosetta-setup/SKILL.md)|检查 PyRosetta 的安装、授权和初始化状态，排查运行环境问题。|Enzyme Design Harness|Apache-2.0|
|[research-router-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/research-router-skill/SKILL.md) ↗|识别生命科学研究问题并匹配所需的检索及分析技能。|Life Sciences Research|授权未明确|
|[rfd4-proteina-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-setup/SKILL.md)|准备 RFD4-Proteina 及其依赖、权重和运行环境。|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-studio-chat](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-studio-chat/SKILL.md)|接收 RFD4 Studio 保存的任务，跟踪远程模型运行并收集输出。|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[setup](third_party/Mistletoe-git/protein-binder-design-skills/skills/setup/SKILL.md)|检查案例所需的 Python 解释器和本地科学软件。|Protein Binder Design|MIT|
|[setup](third_party/adaptyvbio/protein-design-skills/skills/setup/SKILL.md)|检查本机蛋白设计工具的安装配置和依赖。|Proteinbase|MIT|
|[setup-af2ig-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-af2ig-remote-tool/SKILL.md)|配置和检查 AlphaFold 2 initial-guess (dl_binder_design) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-af3_jax-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-af3_jax-remote-tool/SKILL.md)|配置和检查 AlphaFold 3 (JAX fork) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-af3_torch-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-af3_torch-remote-tool/SKILL.md)|配置和检查 AF3-torch 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-apnovo-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-apnovo-remote-tool/SKILL.md)|配置和检查 AlphaProtein Novo (de novo enzyme design) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-atlasfold-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-atlasfold-remote-tool/SKILL.md)|配置和检查 AtlasFold 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-bioemu2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-bioemu2-remote-tool/SKILL.md)|配置和检查 BioEmu-2 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-boltz-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-boltz-remote-tool/SKILL.md)|配置和检查 Boltz-2 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-boltzgen-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-boltzgen-remote-tool/SKILL.md)|配置和检查 BoltzGen 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-borzoi-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-borzoi-remote-tool/SKILL.md)|配置和检查 Borzoi 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-borzoi_calico-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-borzoi_calico-remote-tool/SKILL.md)|配置和检查 calico/borzoi variant-scoring (SAD/logSAD/D2/logD2) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-carbonx-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-carbonx-remote-tool/SKILL.md)|配置和检查 Carbon-X 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-cell2location-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-cell2location-remote-tool/SKILL.md)|配置和检查 cell2location 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-cellrank-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-cellrank-remote-tool/SKILL.md)|配置和检查 CellRank 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-celltypist-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-celltypist-remote-tool/SKILL.md)|配置和检查 CellTypist 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-chai1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-chai1-remote-tool/SKILL.md)|配置和检查 Chai-1 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-chrombpnet-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-chrombpnet-remote-tool/SKILL.md)|配置和检查 ChromBPNet 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-colabdesign-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-colabdesign-remote-tool/SKILL.md)|配置和检查 ColabDesign (BindCraft binder design) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-colabfold-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-colabfold-remote-tool/SKILL.md)|配置和检查 ColabFold (AlphaFold2-Multimer) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-complexa-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-complexa-remote-tool/SKILL.md)|配置和检查 Proteina-Complexa 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-depmap-24q2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-depmap-24q2-remote-tool/SKILL.md)|配置和检查 DepMap 24Q2 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-e1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-e1-remote-tool/SKILL.md)|配置和检查 Profluent E1 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-ef2inv-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-ef2inv-remote-tool/SKILL.md)|配置和检查 ESMFold2-binder-design 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-enformer-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-enformer-remote-tool/SKILL.md)|配置和检查 Enformer 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-enformer_deepmind-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-enformer_deepmind-remote-tool/SKILL.md)|配置和检查 enformer_deepmind 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-esm-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esm-remote-tool/SKILL.md)|配置和检查 ESM 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-esm_if1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esm_if1-remote-tool/SKILL.md)|配置和检查 ESM-IF1 inverse-folding 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-esmc-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esmc-remote-tool/SKILL.md)|配置和检查 ESM Cambrian 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-esmfold2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esmfold2-remote-tool/SKILL.md)|配置和检查 ESMFold2 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-evo2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-evo2-remote-tool/SKILL.md)|配置和检查 Evo 2 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-expert-feedback-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-expert-feedback-remote-tool/SKILL.md)|配置和检查 Human expert feedback 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-genie3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-genie3-remote-tool/SKILL.md)|配置和检查 Genie 3 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-gpnstar-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-gpnstar-remote-tool/SKILL.md)|配置和检查 GPN-Star 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-harmony-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-harmony-remote-tool/SKILL.md)|配置和检查 Harmony 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-immune-compass-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-immune-compass-remote-tool/SKILL.md)|配置和检查 immune COMPASS 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-ldsc-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-ldsc-remote-tool/SKILL.md)|配置和检查 LDSC 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-liana-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-liana-remote-tool/SKILL.md)|配置和检查 LIANA 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-macs3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-macs3-remote-tool/SKILL.md)|配置和检查 MACS3 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-milo-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-milo-remote-tool/SKILL.md)|配置和检查 Milo 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-mofa-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-mofa-remote-tool/SKILL.md)|配置和检查 MOFA+ 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-monocle3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-monocle3-remote-tool/SKILL.md)|配置和检查 Monocle 3 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-mosaic-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-mosaic-remote-tool/SKILL.md)|配置和检查 mosaic (Boltz-2 binder hallucination) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-opendde-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-opendde-remote-tool/SKILL.md)|配置和检查 OpenDDE 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-openfold3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-openfold3-remote-tool/SKILL.md)|配置和检查 OpenFold3 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-openfold3_ob0-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-openfold3_ob0-remote-tool/SKILL.md)|配置和检查 OpenFold3 OpenBind-0 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-paga-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-paga-remote-tool/SKILL.md)|配置和检查 PAGA 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-pinnacle-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-pinnacle-remote-tool/SKILL.md)|配置和检查 PINNACLE 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-progen2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-progen2-remote-tool/SKILL.md)|配置和检查 ProGen2 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-proteinmpnn-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-proteinmpnn-remote-tool/SKILL.md)|配置和检查 proteinmpnn 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-protenix_v1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-protenix_v1-remote-tool/SKILL.md)|配置和检查 Protenix 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-rfd4_proteina-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rfd4_proteina-remote-tool/SKILL.md)|配置和检查 RFD4-Proteina 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-rfdiffusion3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rfdiffusion3-remote-tool/SKILL.md)|配置和检查 RFdiffusion3 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-rosettafold3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rosettafold3-remote-tool/SKILL.md)|配置和检查 RoseTTAFold3 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-rxn-sandbox-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rxn-sandbox-remote-tool/SKILL.md)|配置和检查 IBM RXN (rxn-sandbox) 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-scanvi-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scanvi-remote-tool/SKILL.md)|配置和检查 scANVI 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-scrublet-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scrublet-remote-tool/SKILL.md)|配置和检查 Scrublet 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-scvelo-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scvelo-remote-tool/SKILL.md)|配置和检查 scVelo 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-scvi-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scvi-remote-tool/SKILL.md)|配置和检查 scVI 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-singler-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-singler-remote-tool/SKILL.md)|配置和检查 SingleR 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-slingshot-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-slingshot-remote-tool/SKILL.md)|配置和检查 Slingshot 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-squidpy-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-squidpy-remote-tool/SKILL.md)|配置和检查 Squidpy 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-tangram-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-tangram-remote-tool/SKILL.md)|配置和检查 Tangram 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-tooluniverse](third_party/mims-harvard/ToolUniverse/skills/setup-tooluniverse/SKILL.md)|检查 ToolUniverse 运行环境、依赖和工具接入配置。|ToolUniverse|Apache-2.0|
|[setup-transcriptformer-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-transcriptformer-remote-tool/SKILL.md)|配置和检查 TranscriptFormer 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[setup-uspto-downloader-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-uspto-downloader-remote-tool/SKILL.md)|配置和检查 USPTO downloader 的远程工具服务，供 ToolUniverse 连接与调用。|ToolUniverse|Apache-2.0|
|[start](third_party/anthropics/knowledge-work-plugins/bio-research/skills/start/SKILL.md)|检查 Bio-Research 研究插件所需的环境和可用工具。|Anthropic / bio-research|Apache-2.0|
|[tamarind](third_party/K-Dense-AI/scientific-agent-skills/skills/tamarind/SKILL.md)|通过 Tamarind Bio 云平台检索和调用结构预测、MSA、蛋白与抗体设计、对接及模拟工具。|K-Dense AI|MIT|
|[tamarind](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/tamarind/SKILL.md)|通过 Tamarind Bio 云平台检索和调用结构预测、MSA、蛋白与抗体设计、对接及模拟工具。|K-Dense · Drug Discovery|MIT|
|[tooluniverse](third_party/mims-harvard/ToolUniverse/skills/tooluniverse/SKILL.md)|依据研究问题查找、组合并调用 ToolUniverse 的生命科学工具。|ToolUniverse|Apache-2.0|
|[tooluniverse-connect](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-connect/SKILL.md)|说明如何使用托管版 ToolUniverse Connect 服务。|ToolUniverse|Apache-2.0|
|[tooluniverse-cs-setup](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cs-setup/SKILL.md)|在 Claude Science 环境中安装或更新 ToolUniverse 及其工作流。|ToolUniverse|Apache-2.0|
|[tooluniverse-database-logins](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-database-logins/SKILL.md)|管理 ToolUniverse 数据库连接所需的访问配置。|ToolUniverse|Apache-2.0|
|[tooluniverse-publish-tool](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-publish-tool/SKILL.md)|整理已有科研工具的 ToolUniverse 发布配置。|ToolUniverse|Apache-2.0|
|[tooluniverse-sdk](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-sdk/SKILL.md)|通过 ToolUniverse Python SDK 检索和调用科研工具。|ToolUniverse|Apache-2.0|
|[tooluniverse-share-computer](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-share-computer/SKILL.md)|管理本机科学计算工具的 ToolUniverse 共享设置。|ToolUniverse|Apache-2.0|
|[tooluniverse-use-shared-computer](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-use-shared-computer/SKILL.md)|通过 ToolUniverse 使用已共享的远程科研工具。|ToolUniverse|Apache-2.0|
|[troubleshooting](third_party/devxia/pie-protein-design-skills/skills/troubleshooting/SKILL.md)|排查蛋白设计软件和计算环境的常见问题。|PIE Protein Design|MIT|

</details>

<details>
<summary><strong>文献与证据检索</strong> (45)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ade_corpus](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/ade_corpus/SKILL.md) ↗|检索 ADE 标注语料中的药物与不良事件关系。|DrugClaw|授权未明确|
|[article-data-fetcher](third_party/ClawBio/ClawBio/skills/article-data-fetcher/SKILL.md)|根据 DOI 或 PMID 定位论文公开的组学数据文件。|ClawBio|MIT|
|[arxiv](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/arxiv/SKILL.md) ↗|查找 arXiv 预印本及其 PDF、网页或源文件。|VenusFactory2|VenusFactory 非商业|
|[bgpt-mcp](third_party/ClawBio/ClawBio/skills/bgpt-mcp/SKILL.md)|通过 BGPT 服务检索论文与结构化研究证据。|ClawBio|MIT|
|[bgpt-paper-search](third_party/K-Dense-AI/scientific-agent-skills/skills/bgpt-paper-search/SKILL.md)|检索 BGPT 收录的科研论文及实验结果。|K-Dense AI|MIT|
|[biorxiv](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/biorxiv/SKILL.md) ↗|检索 bioRxiv 与 medRxiv 预印本，核对版本、DOI 和发表信息。|VenusFactory2|VenusFactory 非商业|
|[biorxiv-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biorxiv-skill/SKILL.md) ↗|检索 bioRxiv 与 medRxiv 预印本，核对版本、DOI 和发表信息。|Life Sciences Research|授权未明确|
|[biorxiv-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biorxiv-skill/SKILL.md) ↗|检索 bioRxiv 与 medRxiv 预印本，核对版本、DOI 和发表信息。|Life Sciences Literature|提供方条款|
|[cadec-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/cadec/SKILL.md) ↗|查询 CADEC 不良用药事件语料及标注。|DrugClaw|授权未明确|
|[citation-management](third_party/K-Dense-AI/scientific-agent-skills/skills/citation-management/SKILL.md)|管理参考文献、题录元数据和论文引用格式。|K-Dense AI|MIT|
|[claw-semantic-sim](third_party/ClawBio/ClawBio/skills/claw-semantic-sim/SKILL.md)|用 PubMedBERT 计算疾病研究文献的语义相似度。|ClawBio|MIT|
|[ddi_corpus](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/ddi_corpus/SKILL.md) ↗|查看 DDI 语料库的药物实体及相互作用标注。|DrugClaw|授权未明确|
|[deep-research](third_party/InternScience/MolClaw/skills/LR_research/workflows/deep-research.md) · 工作流|组织多轮检索和资料核对，生成主题研究综述。|MolClaw|MIT|
|[drugprot](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/drugprot/SKILL.md) ↗|检索 DrugProt 的化学物、基因、蛋白及关系标注。|DrugClaw|授权未明确|
|[exa-search](third_party/K-Dense-AI/scientific-agent-skills/skills/exa-search/SKILL.md)|通过 Exa 查找网页、文献及相关来源。|K-Dense AI|MIT|
|[lit-synthesizer](third_party/ClawBio/ClawBio/skills/lit-synthesizer/SKILL.md)|综合 PubMed 和 bioRxiv 的研究结果并整理文献报告。|ClawBio|MIT|
|[literature-review](third_party/K-Dense-AI/scientific-agent-skills/skills/literature-review/SKILL.md)|系统检索、筛选和综合相关文献，整理可追溯引用。|K-Dense AI|MIT|
|[literature-review](third_party/HughYau/AcademicForge/skills/claude-science/literature-review/SKILL.md)|系统检索、筛选和综合相关文献，整理可追溯引用。|AcademicForge|Apache-2.0|
|[literature-search](third_party/ssinder/bioinformatics-agent-skills/skills/literature-search/SKILL.md)|检索文献并整理题录和文献标识符。|Bioinformatics Agent|MIT|
|[literature-search-arxiv](third_party/google-deepmind/science-skills/skills/literature_search_arxiv/SKILL.md)|在 arXiv 搜索预印本并整理题录。|DeepMind Science|Apache-2.0|
|[literature-search-biorxiv](third_party/google-deepmind/science-skills/skills/literature_search_biorxiv/SKILL.md)|检索 bioRxiv 的生命科学预印本和版本信息。|DeepMind Science|Apache-2.0|
|[literature-search-europepmc](third_party/google-deepmind/science-skills/skills/literature_search_europepmc/SKILL.md)|检索 Europe PMC 文献、摘要及可用全文。|DeepMind Science|Apache-2.0|
|[literature-search-openalex](third_party/google-deepmind/science-skills/skills/literature_search_openalex/SKILL.md)|通过 OpenAlex 检索文献、作者、机构和资助信息。|DeepMind Science|Apache-2.0|
|[medchem-journal-seminar](third_party/ESRShbb/MedChemSkills/skills/medchem-journal-seminar/SKILL.md)|提炼药物化学文献的研究逻辑、构效关系和组会汇报内容。|MedChemSkills|MIT|
|[multi-search-engine](third_party/InternScience/MolClaw/skills/LR_research/tools/multi-search-engine/SKILL.md)|跨多个搜索引擎查找资料来源。|MolClaw|MIT|
|[ncbi-pmc-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-pmc-skill/SKILL.md) ↗|获取 PubMed Central 论文的元数据与可用全文。|Life Sciences Research|授权未明确|
|[ncbi-pmc-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-pmc-skill/SKILL.md) ↗|获取 PubMed Central 论文的元数据与可用全文。|Life Sciences Literature|提供方条款|
|[openalex](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/openalex/SKILL.md) ↗|按主题、作者和文献标识符查找 OpenAlex 学术记录。|VenusFactory2|VenusFactory 非商业|
|[paper-fulltext-extract](third_party/ssinder/bioinformatics-agent-skills/skills/paper-fulltext-extract/SKILL.md)|从论文全文中提取章节、表格和图注。|Bioinformatics Agent|MIT|
|[paper-lookup](third_party/K-Dense-AI/scientific-agent-skills/skills/paper-lookup/SKILL.md)|按 DOI、题名或其他标识查找论文及出版信息。|K-Dense AI|MIT|
|[parallel-web](third_party/K-Dense-AI/scientific-agent-skills/skills/parallel-web/SKILL.md)|通过 Parallel 检索网页、提取内容和研究来源。|K-Dense AI|MIT|
|[pdf-explore](third_party/HughYau/AcademicForge/skills/claude-science/pdf-explore/SKILL.md)|探索 PDF 文献中的正文、图表和证据位置。|AcademicForge|Apache-2.0|
|[phee-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/phee/SKILL.md) ↗|查询 PHEE 药物警戒事件抽取数据集。|DrugClaw|授权未明确|
|[psytar-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/psytar/SKILL.md) ↗|检索精神科药物相关的患者不良反应语料。|DrugClaw|授权未明确|
|[pubmed](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/pubmed/SKILL.md) ↗|检索 PubMed 生物医学文献与摘要。|VenusFactory2|VenusFactory 非商业|
|[pubmed-database](third_party/google-deepmind/science-skills/skills/pubmed_database/SKILL.md)|通过 NCBI 检索 PubMed 题录、摘要和文献编号。|DeepMind Science|Apache-2.0|
|[pubmed-search](third_party/InternScience/MolClaw/skills/LR_research/tools/pubmed-search/SKILL.md)|检索和汇总 PubMed 生物医学文献。|MolClaw|MIT|
|[pubmed-summariser](third_party/ClawBio/ClawBio/skills/pubmed-summariser/SKILL.md)|从 PubMed 文献整理主要研究发现和来源。|ClawBio|MIT|
|[pyzotero](third_party/K-Dense-AI/scientific-agent-skills/skills/pyzotero/SKILL.md)|通过 Python 查询和维护 Zotero 文献库。|K-Dense AI|MIT|
|[research-lookup](third_party/K-Dense-AI/scientific-agent-skills/skills/research-lookup/SKILL.md)|为论文与研究简报查找最新学术证据和引文。|K-Dense AI|MIT|
|[tac2017-adr](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/tac2017/SKILL.md) ↗|检索 TAC 2017 药品说明书中的不良反应标注。|DrugClaw|授权未明确|
|[tooluniverse-biomedical-fact-lookup](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-biomedical-fact-lookup/SKILL.md)|检索生物医学事实，核对数据库记录及可引用证据。|ToolUniverse|Apache-2.0|
|[tooluniverse-literature-deep-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-literature-deep-research/SKILL.md)|围绕研究问题跨库检索文献并汇总证据。|ToolUniverse|Apache-2.0|
|[wikipedia-search](third_party/InternScience/MolClaw/skills/LR_research/tools/wikipedia-search/SKILL.md)|通过 MediaWiki 查找百科条目和结构化资料。|MolClaw|MIT|
|[Zotero](https://openai.com/business/plugins/zotero/) ↗|管理 Zotero 文献记录、分类和引用。|Zotero|提供方条款|

</details>

<details>
<summary><strong>科研写作与同行评审</strong> (20)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[hypogenic](third_party/K-Dense-AI/scientific-agent-skills/skills/hypogenic/SKILL.md)|规划并核查由标注数据驱动的假设生成和评价任务。|K-Dense AI|MIT|
|[hypothesis-generation](third_party/K-Dense-AI/scientific-agent-skills/skills/hypothesis-generation/SKILL.md)|依据现有证据提出研究假设及可检验的预测。|K-Dense AI|MIT|
|[md-report](third_party/matsunagalab/mdclaw/skills/md-report/SKILL.md)|汇总已有 MDClaw 结果，记录计算历史并编写方法说明或准备数据存档。|MDClaw|MIT|
|[nature_polishing](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/nature_polishing/SKILL.md) ↗|润色科研英文，核对论文表达和段落衔接。|VenusFactory2|VenusFactory 非商业|
|[nature_writing](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/nature_writing/SKILL.md) ↗|按研究论文的叙述结构组织科学问题、结果与讨论。|VenusFactory2|VenusFactory 非商业|
|[paper-narrative](third_party/HughYau/AcademicForge/skills/claude-science/paper-narrative/SKILL.md)|组织科研论文的研究问题、证据顺序和结论。|AcademicForge|Apache-2.0|
|[paperzilla](third_party/K-Dense-AI/scientific-agent-skills/skills/paperzilla/SKILL.md)|获取 Paperzilla 的项目文献流和推荐论文。|K-Dense AI|MIT|
|[peer-review](third_party/K-Dense-AI/scientific-agent-skills/skills/peer-review/SKILL.md)|结构化审阅论文的方法学、统计和结论。|K-Dense AI|MIT|
|[research-grants](third_party/K-Dense-AI/scientific-agent-skills/skills/research-grants/SKILL.md)|梳理科研项目申请的研究目标、方案和资助要求。|K-Dense AI|MIT|
|[scholar-evaluation](third_party/K-Dense-AI/scientific-agent-skills/skills/scholar-evaluation/SKILL.md)|按科研评价维度审阅学术工作并整理依据。|K-Dense AI|MIT|
|[scientific-brainstorming](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-brainstorming/SKILL.md)|探索科研问题、方法选择与潜在研究方向。|K-Dense AI|MIT|
|[scientific-critical-thinking](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-critical-thinking/SKILL.md)|审查科学论断、研究设计、偏倚和证据局限。|K-Dense AI|MIT|
|[scientific-problem-selection](third_party/anthropics/knowledge-work-plugins/bio-research/skills/scientific-problem-selection/SKILL.md)|梳理候选科研问题，比较研究价值、可行性和证据缺口。|Anthropic|Apache-2.0|
|[scientific-slides](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-slides/SKILL.md)|组织科研汇报的内容、图表与演示文稿。|K-Dense AI|MIT|
|[scientific-writing](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-writing/SKILL.md)|组织论文结构、科学表述和文献证据。|K-Dense AI|MIT|
|[tooluniverse-nih-funding-landscape](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-nih-funding-landscape/SKILL.md)|查询 NIH 资助项目，分析主题布局和研究机构。|ToolUniverse|Apache-2.0|
|[tooluniverse-scientific-peer-review](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-scientific-peer-review/SKILL.md)|从方法、证据和论证角度审阅科研稿件。|ToolUniverse|Apache-2.0|
|[tooluniverse-scientific-problem-selection](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-scientific-problem-selection/SKILL.md)|梳理候选科研问题，比较研究价值、可行性和证据缺口。|ToolUniverse|Apache-2.0|
|[venue-templates](third_party/K-Dense-AI/scientific-agent-skills/skills/venue-templates/SKILL.md)|查找指定期刊或学术会议的投稿模板和格式要求。|K-Dense AI|MIT|
|[what-if-oracle](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/what-if-oracle/SKILL.md) ↗|分析假设变化对研究结果和备选情景的影响。|K-Dense AI|CC BY-NC-SA 4.0|

</details>

<details>
<summary><strong>科学绘图与报告</strong> (17)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[figure-composer](third_party/HughYau/AcademicForge/skills/claude-science/figure-composer/SKILL.md)|将多组数据或现有图形组装成一张多面板科研图。|AcademicForge|Apache-2.0|
|[figure-style](third_party/HughYau/AcademicForge/skills/claude-science/figure-style/SKILL.md)|检查科研图的可读性、配色、尺寸及数据表达。|AcademicForge|Apache-2.0|
|[illustrator-scientific-figure](third_party/ESRShbb/MedChemSkills/skills/illustrator-scientific-figure/SKILL.md)|在 Illustrator 中拼排和核查可编辑的科研图件。|MedChemSkills|MIT|
|[infographics](third_party/K-Dense-AI/scientific-agent-skills/skills/infographics/SKILL.md)|将研究数据和结论组织为信息图。|K-Dense AI|MIT|
|[latex-posters](third_party/K-Dense-AI/scientific-agent-skills/skills/latex-posters/SKILL.md)|使用 LaTeX 制作学术会议海报。|K-Dense AI|MIT|
|[matplotlib](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/matplotlib/SKILL.md) ↗|使用 Matplotlib 绘制统计图、科研图及多面板图形。|VenusFactory2|VenusFactory 非商业|
|[matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/matplotlib/SKILL.md) ↗|使用 Matplotlib 绘制统计图、科研图及多面板图形。|K-Dense AI|单项条款|
|[nature_figure](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/nature_figure/SKILL.md) ↗|检查科研图的布局、字号与期刊投稿规格。|VenusFactory2|VenusFactory 非商业|
|[pptx-posters](third_party/K-Dense-AI/scientific-agent-skills/skills/pptx-posters/SKILL.md)|用可编辑的演示文稿组织科研海报。|K-Dense AI|MIT|
|[scientific-figure-format](third_party/ESRShbb/MedChemSkills/skills/scientific-figure-format/SKILL.md)|检查实验图、统计图和化学结构图的排版、标注及图像完整性。|MedChemSkills|MIT|
|[scientific-figures](third_party/ssinder/bioinformatics-agent-skills/skills/scientific-figures/SKILL.md)|将实验数据绘制成科研图表。|Bioinformatics Agent|MIT|
|[scientific-schematics](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-schematics/SKILL.md)|将科学机制和研究流程绘制为示意图。|K-Dense AI|MIT|
|[scientific-visualization](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-visualization/SKILL.md)|绘制可用于科研报告和论文的统计图与多面板图。|K-Dense AI|MIT|
|[scientific-visualization](third_party/HughYau/AcademicForge/skills/scientific-visualization/SKILL.md)|绘制可用于科研报告和论文的统计图与多面板图。|AcademicForge|MIT|
|[seaborn](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/seaborn/SKILL.md) ↗|用 Seaborn 绘制分布、分组比较、相关性与热图。|VenusFactory2|VenusFactory 非商业|
|[seaborn](third_party/K-Dense-AI/scientific-agent-skills/skills/seaborn/SKILL.md)|用 Seaborn 绘制分布、分组比较、相关性与热图。|K-Dense AI|BSD-3-Clause|
|[spectrum-atlas](third_party/ESRShbb/MedChemSkills/skills/spectrum-atlas/SKILL.md)|将已审核的波谱和色谱图编排成可编辑的 Word 图册。|MedChemSkills|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=methods) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=methods&rank=stars)

<a name="area-tools"></a>

## 通用与其他工具

<details>
<summary><strong>Agent 开发与配置</strong> (24)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[autoskill](third_party/K-Dense-AI/scientific-agent-skills/skills/autoskill/SKILL.md)|从重复操作中识别可复用的任务。|K-Dense AI|MIT|
|[aws-genai-ml-architect](third_party/awslabs/hcls-agent-skills/skills/aws-genai-ml-architect/SKILL.md)|规划 AWS 生成式 AI 与机器学习架构。|AWS HCLS|MIT-0|
|[benchmark-runner](third_party/RConsortium/pharma-skills/_automation/benchmark-runner/SKILL.md) · 辅助|运行技能基准评估。|R Consortium|MIT|
|[benchmark-summary](https://github.com/RConsortium/pharma-skills/blob/48a5a3b4cb58bec76d0df601d300802585242c00/_automation/benchmark-summary/SKILL.md) ↗ · 辅助|汇总技能测试结果和失败模式。|R Consortium|授权未明确|
|[clawpathy-autoresearch](third_party/ClawBio/ClawBio/skills/clawpathy-autoresearch/SKILL.md)|用评估结果改进技能。|ClawBio|MIT|
|[create-tooluniverse-skill](third_party/mims-harvard/ToolUniverse/skills/create-tooluniverse-skill/SKILL.md)|创建 ToolUniverse 技能。|ToolUniverse|Apache-2.0|
|[devtu-benchmark-harness](third_party/mims-harvard/ToolUniverse/skills/devtu-benchmark-harness/SKILL.md)|管理工具开发与评估用例。|ToolUniverse|Apache-2.0|
|[gen-docs](third_party/devxia/pie-protein-design-skills/.agents/skills/gen-docs/SKILL.md) · 辅助|生成项目文档。|PIE Protein Design|MIT|
|[issue-to-eval](third_party/RConsortium/pharma-skills/_automation/issue-to-eval/SKILL.md) · 辅助|把问题记录转换为评估案例。|R Consortium|MIT|
|[molclaw-draft-workflow-authoring](third_party/InternScience/MolClaw/skills/L2_workflows/13-draft-workflow-authoring.md) · 工作流|起草 MolClaw 工作流。|MolClaw|MIT|
|[molclaw-skill-crystallization](third_party/InternScience/MolClaw/skills/L2_workflows/12-skill-crystallization.md) · 工作流|从已有流程提炼可复用技能。|MolClaw|MIT|
|[molclaw-skill-template-writer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-skill-template-writer/SKILL.md)|编写 MolClaw 技能模板。|MolClaw|MIT|
|[pi-agent](third_party/K-Dense-AI/scientific-agent-skills/skills/pi-agent/SKILL.md)|使用 Pi 终端编程工具。|K-Dense AI|MIT|
|[skill-builder](third_party/ClawBio/ClawBio/skills/skill-builder/SKILL.md)|从规范创建 ClawBio 技能。|ClawBio|MIT|
|[sync-changelog](third_party/devxia/pie-protein-design-skills/.agents/skills/sync-changelog/SKILL.md) · 辅助|同步项目更新日志。|PIE Protein Design|MIT|
|[tooluniverse-antigravity-plugin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-antigravity-plugin/SKILL.md)|将 ToolUniverse 接入 Antigravity。|ToolUniverse|Apache-2.0|
|[tooluniverse-claude-code-plugin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-claude-code-plugin/SKILL.md)|将 ToolUniverse 接入 Claude Code。|ToolUniverse|Apache-2.0|
|[tooluniverse-codex-plugin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-codex-plugin/SKILL.md)|将 ToolUniverse 接入 Codex。|ToolUniverse|Apache-2.0|
|[tooluniverse-custom-tool](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-custom-tool/SKILL.md)|注册 ToolUniverse 自定义工具。|ToolUniverse|Apache-2.0|
|[tooluniverse-install-skills](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-install-skills/SKILL.md)|安装 ToolUniverse 技能。|ToolUniverse|Apache-2.0|
|[tooluniverse-self-review](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-self-review/SKILL.md)|检查 ToolUniverse 技能质量。|ToolUniverse|Apache-2.0|
|[translate-docs](third_party/devxia/pie-protein-design-skills/.agents/skills/translate-docs/SKILL.md) · 辅助|翻译项目文档。|PIE Protein Design|MIT|
|[weekly-summary](third_party/RConsortium/pharma-skills/_automation/weekly-summary/SKILL.md) · 辅助|汇总每周项目进展。|R Consortium|MIT|
|[workflow_skill_creator](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/workflow_skill_creator/SKILL.md) ↗|把常用流程整理为技能。|VenusFactory2|VenusFactory 非商业|

</details>

<details>
<summary><strong>通用数据处理</strong> (19)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[analyze](third_party/anthropics/knowledge-work-plugins/data/skills/analyze/SKILL.md)|分析数据并解释结果。|Anthropic|Apache-2.0|
|[bigquery-public](third_party/ClawBio/ClawBio/skills/bigquery-public/SKILL.md)|查询 BigQuery 公共数据。|ClawBio|MIT|
|[build-dashboard](third_party/anthropics/knowledge-work-plugins/data/skills/build-dashboard/SKILL.md)|制作数据仪表盘。|Anthropic|Apache-2.0|
|[create-viz](third_party/anthropics/knowledge-work-plugins/data/skills/create-viz/SKILL.md)|根据数据制作图表。|Anthropic|Apache-2.0|
|[dask](third_party/K-Dense-AI/scientific-agent-skills/skills/dask/SKILL.md)|用 Dask 并行处理大型数据。|K-Dense AI|BSD-3-Clause|
|[data-context-extractor](third_party/anthropics/knowledge-work-plugins/data/skills/data-context-extractor/SKILL.md)|提取数据结构与业务背景。|Anthropic|Apache-2.0|
|[data-extractor](third_party/ClawBio/ClawBio/skills/data-extractor/SKILL.md)|从科研图中提取数值。|ClawBio|MIT|
|[data-visualization](third_party/anthropics/knowledge-work-plugins/data/skills/data-visualization/SKILL.md)|将数据转换为图表。|Anthropic|Apache-2.0|
|[dpdata-cli](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdata-cli/SKILL.md)|用 dpdata 在不同原子模拟文件格式之间转换数据。|Computational Chemistry|LGPL-3.0|
|[explore-data](third_party/anthropics/knowledge-work-plugins/data/skills/explore-data/SKILL.md)|探索数据分布和异常。|Anthropic|Apache-2.0|
|[matlab](third_party/K-Dense-AI/scientific-agent-skills/skills/matlab/SKILL.md)|使用 MATLAB 进行数值计算。|K-Dense AI|MIT|
|[polars](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/polars/SKILL.md) ↗|用 Polars 查询与转换数据表。|K-Dense AI|单项条款|
|[sql-queries](third_party/anthropics/knowledge-work-plugins/data/skills/sql-queries/SKILL.md)|撰写 SQL 查询。|Anthropic|Apache-2.0|
|[statistical-analysis](third_party/anthropics/knowledge-work-plugins/data/skills/statistical-analysis/SKILL.md)|开展统计分析。|Anthropic|Apache-2.0|
|[sympy](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/sympy/SKILL.md) ↗|用 SymPy 进行符号计算。|K-Dense AI|单项条款|
|[vaex](third_party/K-Dense-AI/scientific-agent-skills/skills/vaex/SKILL.md)|用 Vaex 分析大型数据表。|K-Dense AI|MIT|
|[validate-data](third_party/anthropics/knowledge-work-plugins/data/skills/validate-data/SKILL.md)|检查数据质量。|Anthropic|Apache-2.0|
|[write-query](third_party/anthropics/knowledge-work-plugins/data/skills/write-query/SKILL.md)|按数据库方言编写和优化 SQL。|Anthropic|Apache-2.0|
|[zarr-python](third_party/K-Dense-AI/scientific-agent-skills/skills/zarr-python/SKILL.md)|用 Zarr 存储和读取分块数组。|K-Dense AI|MIT|

</details>

<details>
<summary><strong>通用专利与行业分析</strong> (189)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[ai-amazing-tech](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/ai-amazing-tech/SKILL.md) ↗|跟踪新兴 AI 技术。|Patsnap|授权未明确|
|[altshuller-perspective](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/altshuller-perspective/SKILL.md) ↗|用 TRIZ 理论分析技术问题。|Patsnap|授权未明确|
|[analyze-digital-construction-technologies-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-digital-construction-technologies-rd/SKILL.md) ↗|分析数字建造技术。|Patsnap|授权未明确|
|[analyze-patent-family-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-patent-family-ip/SKILL.md) ↗|梳理同族专利及地域分布。|Patsnap|授权未明确|
|[analyze-patent-search-results-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-patent-search-results-ip/SKILL.md) ↗|分析专利检索结果。|Patsnap|授权未明确|
|[analyze-technology-patent-trends-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-technology-patent-trends-ip/SKILL.md) ↗|对比技术主题的专利趋势。|Patsnap|授权未明确|
|[applicant-tech-patent-retrieval](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/applicant-tech-patent-retrieval/SKILL.md) ↗|按申请人和技术领域查专利。|Patsnap|授权未明确|
|[apply-altshuller-triz-thinking-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/apply-altshuller-triz-thinking-rd/SKILL.md) ↗|将 TRIZ 方法用于研发问题分析。|Patsnap|授权未明确|
|[assess-automotive-lighting-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-automotive-lighting-ip/SKILL.md) ↗|评估车灯相关专利。|Patsnap|授权未明确|
|[assess-high-value-patent-portfolio-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-high-value-patent-portfolio-ip/SKILL.md) ↗|评价高价值专利组合。|Patsnap|授权未明确|
|[assess-technology-market-and-patent-landscape-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-technology-market-and-patent-landscape-ip/SKILL.md) ↗|比较技术市场与专利布局。|Patsnap|授权未明确|
|[asset-dashboard-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/asset-dashboard-search/SKILL.md) ↗|查询专利资产看板。|Patsnap|授权未明确|
|[audit-catalyst-experimental-methods-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/audit-catalyst-experimental-methods-rd/SKILL.md) ↗|检查催化剂实验方法的证据。|Patsnap|授权未明确|
|[auto-industry-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/auto-industry-report/SKILL.md) ↗|编制汽车行业报告。|Patsnap|授权未明确|
|[auto-lamp-ip-advisor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/auto-lamp-ip-advisor/SKILL.md) ↗|梳理车灯技术的知识产权。|Patsnap|授权未明确|
|[automotive-patent-valuation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/automotive-patent-valuation/SKILL.md) ↗|分析汽车专利价值。|Patsnap|授权未明确|
|[base-station-antenna-monitor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/base-station-antenna-monitor/SKILL.md) ↗|追踪基站天线技术动态。|Patsnap|授权未明确|
|[build-oled-technology-intelligence-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/build-oled-technology-intelligence-rd/SKILL.md) ↗|整理 OLED 技术情报。|Patsnap|授权未明确|
|[build-patent-asset-dashboard-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/build-patent-asset-dashboard-ip/SKILL.md) ↗|构建专利资产看板。|Patsnap|授权未明确|
|[catalyst-method-auditor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/catalyst-method-auditor/SKILL.md) ↗|核查催化剂实验方法。|Patsnap|授权未明确|
|[ceae-skill](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/ceae-skill/SKILL.md) ↗|追溯硬件性能问题的原因。|Patsnap|授权未明确|
|[classify-technical-evidence-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/classify-technical-evidence-ip/SKILL.md) ↗|按证据类型整理技术文献。|Patsnap|授权未明确|
|[client-demo-portal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/client-demo-portal/SKILL.md) ↗|制作客户情报门户演示。|Patsnap|授权未明确|
|[cn-patent-oa-response](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/cn-patent-oa-response/SKILL.md) ↗|准备中国专利审查意见答复。|Patsnap|授权未明确|
|[company-innovation-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/company-innovation-assessment/SKILL.md) ↗|评估企业创新能力。|Patsnap|授权未明确|
|[company-tech-profile](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/company-tech-profile/SKILL.md) ↗|整理企业技术与专利画像。|Patsnap|授权未明确|
|[company-tech-profile-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/company-tech-profile-zhcn/SKILL.md) ↗|生成中文企业技术画像。|Patsnap|授权未明确|
|[competitive-intel-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitive-intel-report/SKILL.md) ↗|编制竞争情报报告。|Patsnap|授权未明确|
|[competitive-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/competitive-landscape/SKILL.md) ↗|比较竞争格局。|Patsnap|授权未明确|
|[competitive-landscape-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/competitive-landscape-zhcn/SKILL.md) ↗|用中文分析竞争格局。|Patsnap|授权未明确|
|[competitive-patent-analysis](third_party/patsnap/skills/ip/competitive-patent-analysis/SKILL.md)|对比竞争对手专利。|Patsnap|Apache-2.0|
|[competitive-patent-analysis-zhcn](third_party/patsnap/skills/ip/competitive-patent-analysis-zhcn/SKILL.md)|用中文分析竞争对手专利。|Patsnap|Apache-2.0|
|[competitive-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitive-patent-landscape/SKILL.md) ↗|梳理竞争性专利布局。|Patsnap|授权未明确|
|[competitor-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitor-patent-landscape/SKILL.md) ↗|按企业比较专利分布。|Patsnap|授权未明确|
|[competitor-skill](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitor-skill/SKILL.md) ↗|按检索式生成竞品专利分析。|Patsnap|授权未明确|
|[complete-invention-disclosures-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/complete-invention-disclosures-rd/SKILL.md) ↗|补充发明交底材料。|Patsnap|授权未明确|
|[conduct-patent-research-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/conduct-patent-research-ip/SKILL.md) ↗|开展专利专题检索。|Patsnap|授权未明确|
|[corp-innovation-brief](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/corp-innovation-brief/SKILL.md) ↗|汇总企业创新动向。|Patsnap|授权未明确|
|[cost-case-apps](third_party/patsnap/skills/engineering/cost-case-apps/SKILL.md)|查找产品降本案例。|Patsnap|Apache-2.0|
|[cost-case-apps-zhcn](third_party/patsnap/skills/engineering/cost-case-apps-zhcn/SKILL.md)|按零件或功能查找中文降本案例。|Patsnap|Apache-2.0|
|[create-company-patent-profile-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-company-patent-profile-ip/SKILL.md) ↗|编制企业专利画像。|Patsnap|授权未明确|
|[create-fto-screening-report-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-fto-screening-report-ip/SKILL.md) ↗|准备自由实施初筛报告。|Patsnap|授权未明确|
|[create-patent-based-rd-briefing-rd](third_party/patsnap/skills/open-platform/create-patent-based-rd-briefing-rd/SKILL.md)|从专利生成研发简报。|Patsnap|MIT|
|[create-patent-landscape-overview-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-patent-landscape-overview-ip/SKILL.md) ↗|概览专利分布。|Patsnap|授权未明确|
|[create-patent-search-report-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-patent-search-report-ip/SKILL.md) ↗|生成专利检索报告。|Patsnap|授权未明确|
|[create-technology-competitive-intelligence-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-technology-competitive-intelligence-rd/SKILL.md) ↗|编制技术竞争情报。|Patsnap|授权未明确|
|[create-technology-insight-report-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-technology-insight-report-rd/SKILL.md) ↗|撰写技术分析报告。|Patsnap|授权未明确|
|[create-technology-intelligence-briefing-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-technology-intelligence-briefing-ip/SKILL.md) ↗|按技术领域编制情报简报。|Patsnap|授权未明确|
|[cross-border-patent-risk-screen](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/cross-border-patent-risk-screen/SKILL.md) ↗|初筛跨境专利风险。|Patsnap|授权未明确|
|[deepcost-apps](third_party/patsnap/skills/engineering/deepcost-apps/SKILL.md)|从物料清单建立成本基线。|Patsnap|Apache-2.0|
|[deepcost-apps-zhcn](third_party/patsnap/skills/engineering/deepcost-apps-zhcn/SKILL.md)|用中文比较产品降本方案。|Patsnap|Apache-2.0|
|[design-around-multiple-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/design-around-multiple-patents-ip/SKILL.md) ↗|比较多件专利的规避设计。|Patsnap|授权未明确|
|[design-fto-search-mcp](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/ip-design-fto-search/SKILL.md) ↗|检索外观设计的自由实施风险。|Patsnap / EN|授权未明确|
|[design-fto-search-mcp](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/ip-design-fto-search-zhcn/SKILL.md) ↗|检索外观设计的自由实施风险。|Patsnap / ZH|授权未明确|
|[develop-patent-design-arounds-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/develop-patent-design-arounds-ip/SKILL.md) ↗|整理规避设计备选方案。|Patsnap|授权未明确|
|[diagnose-hardware-root-causes-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/diagnose-hardware-root-causes-rd/SKILL.md) ↗|追溯硬件故障原因。|Patsnap|授权未明确|
|[disclosure-completion-assistant](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/disclosure-completion-assistant/SKILL.md) ↗|检查发明交底材料缺项。|Patsnap|授权未明确|
|[discover-patent-white-space-opportunities](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/discover-patent-white-space-opportunities/SKILL.md) ↗|识别专利布局空白。|Patsnap|授权未明确|
|[enterprise-carbon-credit-rating](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/enterprise-carbon-credit-rating/SKILL.md) ↗|从企业资料评估碳信用。|Patsnap|授权未明确|
|[enterprise-patent-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/enterprise-patent-report/SKILL.md) ↗|编制企业专利报告。|Patsnap|授权未明确|
|[european-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/european-patent-claims-review/SKILL.md) ↗|审阅欧洲专利权利要求。|Patsnap|授权未明确|
|[evaluate-patent-transfer-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/evaluate-patent-transfer-ip/SKILL.md) ↗|评估专利转让机会。|Patsnap|授权未明确|
|[evidence-based-labeling](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/evidence-based-labeling/SKILL.md) ↗|为技术材料建立可追溯标签。|Patsnap|授权未明确|
|[experiment-dataset-costing](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/experiment-dataset-costing/SKILL.md) ↗|估算实验和数据集成本。|Patsnap|授权未明确|
|[external-tech-acquisition](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/external-tech-acquisition/SKILL.md) ↗|梳理外部技术获取渠道。|Patsnap|授权未明确|
|[feasibility-mcpapps](third_party/patsnap/skills/engineering/feasibility-mcpapps/SKILL.md)|检查设计是否满足目标。|Patsnap|Apache-2.0|
|[feasibility-mcpapps-zhcn](third_party/patsnap/skills/engineering/feasibility-mcpapps-zhcn/SKILL.md)|用中文出具设计可行性报告。|Patsnap|Apache-2.0|
|[feasibility-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/feasibility-review/SKILL.md) ↗|审查技术方案的可行性。|Patsnap|授权未明确|
|[find-cross-industry-functional-solutions-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/find-cross-industry-functional-solutions-rd/SKILL.md) ↗|跨行业查找相同功能的解决方案。|Patsnap|授权未明确|
|[free-patent-search-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/free-patent-search-zhcn/SKILL.md) ↗|用中文检索专利。|Patsnap|专有|
|[fto-report-quality](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/fto-report-quality/SKILL.md) ↗|检查自由实施报告质量。|Patsnap|授权未明确|
|[fto-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/fto-search/SKILL.md) ↗|查询自由实施相关专利。|Patsnap|授权未明确|
|[high-value-patent-package](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/high-value-patent-package/SKILL.md) ↗|整理高价值专利组合。|Patsnap|授权未明确|
|[identify-patent-commercialization-opportunities-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/identify-patent-commercialization-opportunities-ip/SKILL.md) ↗|查找专利转化机会。|Patsnap|授权未明确|
|[identify-patent-white-space-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/identify-patent-white-space-ip/SKILL.md) ↗|识别专利技术空白。|Patsnap|授权未明确|
|[identify-rd-directions-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/identify-rd-directions-rd/SKILL.md) ↗|筛选潜在研发方向。|Patsnap|授权未明确|
|[industry-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/industry-analysis/SKILL.md) ↗|分析行业格局。|Patsnap|授权未明确|
|[industry-chain-intelligence](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/industry-chain-intelligence/SKILL.md) ↗|梳理产业链和供应关系。|Patsnap|授权未明确|
|[innovation-radar](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/innovation-radar/SKILL.md) ↗|追踪新兴创新信号。|Patsnap|授权未明确|
|[inventor-resignation-monitor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/inventor-resignation-monitor/SKILL.md) ↗|关注发明人流动情况。|Patsnap|授权未明确|
|[ip-eou-investigation](third_party/patsnap/skills/ip/ip-eou-investigation/SKILL.md)|核对专利的实际使用证据。|Patsnap|Apache-2.0|
|[ip-eou-investigation-zhcn](third_party/patsnap/skills/ip/ip-eou-investigation-zhcn/SKILL.md)|用中文调查专利使用证据。|Patsnap|Apache-2.0|
|[ip-fto-search](third_party/patsnap/skills/ip/ip-fto-search/SKILL.md)|按技术方案检索自由实施风险。|Patsnap|Apache-2.0|
|[ip-fto-search-zhcn](third_party/patsnap/skills/ip/ip-fto-search-zhcn/SKILL.md)|用中文检索自由实施风险。|Patsnap|Apache-2.0|
|[ip-innovation-harvesting](third_party/patsnap/skills/ip/ip-innovation-harvesting/SKILL.md)|梳理可申请专利的创新点。|Patsnap|Apache-2.0|
|[ip-innovation-harvesting-zhcn](third_party/patsnap/skills/ip/ip-innovation-harvesting-zhcn/SKILL.md)|用中文整理发明线索。|Patsnap|Apache-2.0|
|[ip-novelty-search](third_party/patsnap/skills/ip/ip-novelty-search/SKILL.md)|检索新颖性相关文献。|Patsnap|Apache-2.0|
|[ip-novelty-search-zhcn](third_party/patsnap/skills/ip/ip-novelty-search-zhcn/SKILL.md)|用中文检索专利新颖性。|Patsnap|Apache-2.0|
|[ip-portfolio-analysis](third_party/patsnap/skills/ip/ip-portfolio-analysis/SKILL.md)|分析专利组合。|Patsnap|Apache-2.0|
|[ip-portfolio-analysis-zhcn](third_party/patsnap/skills/ip/ip-portfolio-analysis-zhcn/SKILL.md)|用中文分析专利组合。|Patsnap|Apache-2.0|
|[ip-stat-workflow](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/ip-stat-workflow/SKILL.md) ↗|汇总知识产权统计指标。|Patsnap|授权未明确|
|[j-patent-strategy-analyzer](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/j-patent-strategy-analyzer/SKILL.md) ↗|对照企业战略评估专利布局。|Patsnap|授权未明确|
|[jp-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/jp-patent-claims-review/SKILL.md) ↗|审阅日本专利权利要求。|Patsnap|授权未明确|
|[kr-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/kr-patent-claims-review/SKILL.md) ↗|审阅韩国专利权利要求。|Patsnap|授权未明确|
|[litigation-risk-monitor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/litigation-risk-monitor/SKILL.md) ↗|跟踪专利诉讼风险。|Patsnap|授权未明确|
|[manage-patent-portfolio-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/manage-patent-portfolio-ip/SKILL.md) ↗|整理和维护专利组合。|Patsnap|授权未明确|
|[map-competitive-patent-landscape-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/map-competitive-patent-landscape-ip/SKILL.md) ↗|绘制竞争对手专利分布。|Patsnap|授权未明确|
|[map-product-features-to-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/map-product-features-to-patents-ip/SKILL.md) ↗|把产品特征映射到专利。|Patsnap|授权未明确|
|[market-demand-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/market-demand-assessment/SKILL.md) ↗|梳理市场需求证据。|Patsnap|授权未明确|
|[match-technology-transfer-opportunities-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/match-technology-transfer-opportunities-ip/SKILL.md) ↗|匹配技术转移供需。|Patsnap|授权未明确|
|[mine-patentable-inventions-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/mine-patentable-inventions-ip/SKILL.md) ↗|从研发资料中提取发明点。|Patsnap|授权未明确|
|[monitor-competitor-patent-landscape-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-competitor-patent-landscape-ip/SKILL.md) ↗|跟踪竞争对手专利布局。|Patsnap|授权未明确|
|[monitor-inventor-mobility-signals-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-inventor-mobility-signals-rd/SKILL.md) ↗|分析发明人流动信号。|Patsnap|授权未明确|
|[monitor-patent-litigation-risk-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-patent-litigation-risk-ip/SKILL.md) ↗|监测专利诉讼动态。|Patsnap|授权未明确|
|[multi-patent-avoidance](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/multi-patent-avoidance/SKILL.md) ↗|整理多专利规避方案。|Patsnap|授权未明确|
|[nsfc-joint-fund-proposal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/nsfc-joint-fund-proposal/SKILL.md) ↗|起草自然科学基金联合基金申请。|Patsnap|授权未明确|
|[oled-intelligence-portal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/oled-intelligence-portal/SKILL.md) ↗|汇总 OLED 技术与专利动态。|Patsnap|授权未明确|
|[opportunities](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/opportunities/SKILL.md) ↗|评估细分技术的专利机会。|Patsnap|授权未明确|
|[overseas-patent-translation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/overseas-patent-translation/SKILL.md) ↗|翻译海外申请专利文件。|Patsnap|授权未明确|
|[park-investment-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/park-investment-report/SKILL.md) ↗|编制园区招商报告。|Patsnap|授权未明确|
|[patent-analysis-insights](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-analysis-insights/SKILL.md) ↗|分析专利数据中的趋势。|Patsnap|授权未明确|
|[patent-application-evaluation-assistant](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-application-evaluation-assistant/SKILL.md) ↗|评估专利申请材料。|Patsnap|授权未明确|
|[patent-asset-grading](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-asset-grading/SKILL.md) ↗|对专利资产分级。|Patsnap|授权未明确|
|[patent-avoidance-design](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-avoidance-design/SKILL.md) ↗|比较专利规避设计方案。|Patsnap|授权未明确|
|[patent-family-analyzer](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-family-analyzer/SKILL.md) ↗|分析同族专利。|Patsnap|授权未明确|
|[patent-infringement-watch](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-infringement-watch/SKILL.md) ↗|跟踪潜在侵权线索。|Patsnap|授权未明确|
|[patent-inventor-profile-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-inventor-profile-report/SKILL.md) ↗|整理发明人的专利与研究方向。|Patsnap|授权未明确|
|[patent-layout-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-layout-analysis/SKILL.md) ↗|分析专利布局。|Patsnap|授权未明确|
|[patent-lifecycle-agent](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-lifecycle-agent/SKILL.md) ↗|追踪专利生命周期。|Patsnap|授权未明确|
|[patent-management-system](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-management-system/SKILL.md) ↗|管理专利记录与状态。|Patsnap|授权未明确|
|[patent-mining-agent](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-mining-agent/SKILL.md) ↗|从技术资料识别发明点。|Patsnap|授权未明确|
|[patent-panorama-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-analysis/SKILL.md) ↗|按技术分支分析专利全景。|Patsnap|授权未明确|
|[patent-panorama-insights](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights/SKILL.md) ↗|整理专利全景研究发现。|Patsnap|授权未明确|
|[patent-panorama-insights-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-report/SKILL.md) ↗|撰写专利全景报告。|Patsnap|授权未明确|
|[patent-panorama-insights-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-search/SKILL.md) ↗|检索专利全景项目数据。|Patsnap|授权未明确|
|[patent-panorama-insights-stats](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-stats/SKILL.md) ↗|统计专利全景项目指标。|Patsnap|授权未明确|
|[patent-panorama-insights-tag](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-tag/SKILL.md) ↗|为专利全景项目标引分类。|Patsnap|授权未明确|
|[patent-portfolio-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-portfolio-report/SKILL.md) ↗|编制专利组合报告。|Patsnap|授权未明确|
|[patent-pre-evaluation-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-pre-evaluation-report/SKILL.md) ↗|生成专利预评估报告。|Patsnap|授权未明确|
|[patent-pre-filing-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-pre-filing-assessment/SKILL.md) ↗|评估申请前的专利证据。|Patsnap|授权未明确|
|[patent-project-proposal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-project-proposal/SKILL.md) ↗|起草专利项目立项书。|Patsnap|授权未明确|
|[patent-quality-review-pro](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-quality-review-pro/SKILL.md) ↗|审阅专利文本质量。|Patsnap|授权未明确|
|[patent-research-analyst](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-research-analyst/SKILL.md) ↗|开展主题专利研究。|Patsnap|授权未明确|
|[patent-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/free-patent-search/SKILL.md) ↗|按关键词或检索式查专利。|Patsnap|专有|
|[patent-search-report-reviewer](third_party/patsnap/skills/ip/patent-search-report-reviewer/SKILL.md)|复核专利检索报告。|Patsnap|Apache-2.0|
|[patent-search-report-reviewer-zhcn](third_party/patsnap/skills/ip/patent-search-report-reviewer-zhcn/SKILL.md)|用中文审查专利检索报告。|Patsnap|Apache-2.0|
|[patent-transfer](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-transfer/SKILL.md) ↗|整理专利转让信息。|Patsnap|授权未明确|
|[patsnap-triz-case-library](third_party/patsnap/skills/engineering/patsnap-triz-case-library/SKILL.md)|查询 TRIZ 创新案例。|Patsnap|Apache-2.0|
|[patsnap-triz-case-library-zhcn](third_party/patsnap/skills/engineering/patsnap-triz-case-library-zhcn/SKILL.md)|用中文检索 TRIZ 案例。|Patsnap|Apache-2.0|
|[pps-tag](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pps-tag/SKILL.md) ↗|设计专利全景标引体系。|Patsnap|授权未明确|
|[prism-auto-config-map](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/prism-auto-config-map/SKILL.md) ↗|对照车型配置、专利和文献。|Patsnap|授权未明确|
|[product-feature-patent-finder](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/product-feature-patent-finder/SKILL.md) ↗|按产品功能查找相关专利。|Patsnap|授权未明确|
|[qiye-risk-platform](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/qiye-risk-platform/SKILL.md) ↗|汇总企业风险信号。|Patsnap|授权未明确|
|[rd-direction-finder](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/rd-direction-finder/SKILL.md) ↗|识别研发方向。|Patsnap|授权未明确|
|[rd-initiation-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/rd-initiation-review/SKILL.md) ↗|审阅研发立项依据。|Patsnap|授权未明确|
|[rd-initiation-review-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/rd-initiation-review-zhcn/SKILL.md) ↗|用中文审核研发立项依据。|Patsnap|授权未明确|
|[rd-ip-accelerator](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/rd-ip-accelerator/SKILL.md) ↗|梳理研发与专利保护的衔接。|Patsnap|授权未明确|
|[reactivate-underused-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/reactivate-underused-patents-ip/SKILL.md) ↗|查找闲置专利的转化机会。|Patsnap|授权未明确|
|[review-ep-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-ep-patent-claims-ip/SKILL.md) ↗|复核欧洲专利权利要求。|Patsnap|授权未明确|
|[review-fto-report-quality-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-fto-report-quality-ip/SKILL.md) ↗|复核自由实施报告。|Patsnap|授权未明确|
|[review-japanese-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-japanese-patent-claims-ip/SKILL.md) ↗|复核日本专利权利要求。|Patsnap|授权未明确|
|[review-korean-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-korean-patent-claims-ip/SKILL.md) ↗|复核韩国专利权利要求。|Patsnap|授权未明确|
|[review-us-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-us-patent-claims-ip/SKILL.md) ↗|复核美国专利权利要求。|Patsnap|授权未明确|
|[run-advanced-patent-query-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/run-advanced-patent-query-ip/SKILL.md) ↗|运行高级专利检索。|Patsnap|授权未明确|
|[scan-emerging-ai-technologies-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/scan-emerging-ai-technologies-rd/SKILL.md) ↗|整理新兴 AI 技术路线。|Patsnap|授权未明确|
|[scan-emerging-innovation-signals-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/scan-emerging-innovation-signals-rd/SKILL.md) ↗|追踪新兴技术和创新信号。|Patsnap|授权未明确|
|[screen-cross-border-patent-risk-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/screen-cross-border-patent-risk-ip/SKILL.md) ↗|筛查跨境专利风险。|Patsnap|授权未明确|
|[search-applicant-technology-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/search-applicant-technology-patents-ip/SKILL.md) ↗|按申请人和技术方案检索专利。|Patsnap|授权未明确|
|[search-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/search-patents-ip/SKILL.md) ↗|查找技术相关专利。|Patsnap|授权未明确|
|[semi-intel-platform](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/semi-intel-platform/SKILL.md) ↗|汇总半导体设备与供应链情报。|Patsnap|授权未明确|
|[sep-drafting](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/sep-drafting-zhcn/SKILL.md) ↗|起草标准必要专利材料。|Patsnap|授权未明确|
|[sleeping-patent-asset-activation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/sleeping-patent-asset-activation/SKILL.md) ↗|识别闲置专利的再利用方式。|Patsnap|授权未明确|
|[smart-construction-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smart-construction-analysis/SKILL.md) ↗|分析智能建造相关技术。|Patsnap|授权未明确|
|[smart-document-parser](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smart-document-parser/SKILL.md) ↗|解析文档并提取结构化信息。|Patsnap|授权未明确|
|[smart-intel](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smart-intel/SKILL.md) ↗|整理产业情报与政策线索。|Patsnap|授权未明确|
|[smartlink-ip-workbench](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smartlink-ip-workbench/SKILL.md) ↗|汇集知识产权检索与分析结果。|Patsnap|授权未明确|
|[tag-patent-search-results-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tag-patent-search-results-ip/SKILL.md) ↗|标注专利检索结果。|Patsnap|授权未明确|
|[tech-alliance-leader-scout](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-alliance-leader-scout/SKILL.md) ↗|筛选技术联盟牵头单位。|Patsnap|授权未明确|
|[tech-briefing](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-briefing/SKILL.md) ↗|生成技术简报。|Patsnap|授权未明确|
|[tech-evolution-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-evolution-analysis/SKILL.md) ↗|分析技术演进脉络。|Patsnap|授权未明确|
|[tech-insight-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-insight-report/SKILL.md) ↗|编制技术趋势报告。|Patsnap|授权未明确|
|[tech-report-skill](third_party/patsnap/skills/open-platform/tech-report-skill/SKILL.md)|撰写专题技术报告。|Patsnap|MIT|
|[tech-route-comparison](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/tech-route-comparison/SKILL.md) ↗|对比不同技术路线。|Patsnap|授权未明确|
|[tech-route-comparison-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/tech-route-comparison-zhcn/SKILL.md) ↗|用中文比较技术路线。|Patsnap|授权未明确|
|[tech-transfer-match](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-transfer-match/SKILL.md) ↗|匹配技术转移机会。|Patsnap|授权未明确|
|[tech-transfer-target-discovery](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-transfer-target-discovery/SKILL.md) ↗|查找技术转移目标企业。|Patsnap|授权未明确|
|[technology-insight-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/technology-insight-analysis/SKILL.md) ↗|分析技术领域的研究进展。|Patsnap|授权未明确|
|[trace-technology-evolution-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/trace-technology-evolution-rd/SKILL.md) ↗|追溯技术演进与关键节点。|Patsnap|授权未明确|
|[trademark-similarity-judgment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/trademark-similarity-judgment/SKILL.md) ↗|比较商标近似程度。|Patsnap|授权未明确|
|[translate-patents-for-foreign-filing-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/translate-patents-for-foreign-filing-ip/SKILL.md) ↗|翻译涉外专利申请文本。|Patsnap|授权未明确|
|[triz-functional-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/triz-functional-search/SKILL.md) ↗|按功能检索 TRIZ 解决方案。|Patsnap|授权未明确|
|[triz-innovation-pro](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/triz-innovation-pro/SKILL.md) ↗|用 TRIZ 分析创新问题。|Patsnap|授权未明确|
|[triz-solution-apps](third_party/patsnap/skills/engineering/triz-solution-apps/SKILL.md)|生成 TRIZ 备选方案。|Patsnap|Apache-2.0|
|[triz-solution-apps-zhcn](third_party/patsnap/skills/engineering/triz-solution-apps-zhcn/SKILL.md)|用中文整理 TRIZ 方案。|Patsnap|Apache-2.0|
|[triz-solution-engine](third_party/patsnap/skills/engineering/triz-solution-engine/SKILL.md)|用 TRIZ 比较技术解法。|Patsnap|Apache-2.0|
|[triz-solution-engine-zhcn](third_party/patsnap/skills/engineering/triz-solution-engine-zhcn/SKILL.md)|用中文比较 TRIZ 技术解法。|Patsnap|Apache-2.0|
|[us-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/us-patent-claims-review/SKILL.md) ↗|审查美国专利权利要求。|Patsnap|授权未明确|
|[xiong-an-due-diligence](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/xiong-an-due-diligence/SKILL.md) ↗|整理雄安项目尽调材料。|Patsnap|授权未明确|
|[zhihuiya-patent-html-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/zhihuiya-patent-html-report/SKILL.md) ↗|将智慧芽专利分析整理成 HTML 报告。|Patsnap|授权未明确|

</details>

<details>
<summary><strong>软件开发与工程</strong> (73)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[agent-browser](third_party/InternScience/MolClaw/skills/LR_research/tools/agent-browser/SKILL.md)|浏览网页并提取数据。|MolClaw|MIT|
|[architecture](third_party/anthropics/knowledge-work-plugins/engineering/skills/architecture/SKILL.md)|编写或评审系统架构决策记录。|Anthropic|Apache-2.0|
|[build-zoom-bot](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/build-zoom-bot/SKILL.md)|开发 Zoom 机器人。|Anthropic|MIT|
|[build-zoom-contact-center-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/SKILL.md)|构建 Zoom 联络中心应用。|Anthropic|MIT|
|[build-zoom-meeting-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/build-zoom-meeting-app/SKILL.md)|创建 Zoom 会议应用。|Anthropic|MIT|
|[build-zoom-meeting-sdk-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/SKILL.md)|集成 Zoom Meeting SDK。|Anthropic|MIT|
|[build-zoom-phone-integration](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/phone/SKILL.md)|集成 Zoom Phone 服务。|Anthropic|MIT|
|[build-zoom-rest-api-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/rest-api/SKILL.md)|调用 Zoom REST API。|Anthropic|MIT|
|[build-zoom-team-chat-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/team-chat/SKILL.md)|开发 Zoom 团队聊天应用。|Anthropic|MIT|
|[build-zoom-video-sdk-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/SKILL.md)|集成 Zoom Video SDK。|Anthropic|MIT|
|[build-zoom-virtual-agent](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/SKILL.md)|构建 Zoom 虚拟客服。|Anthropic|MIT|
|[choose-zoom-approach](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/choose-zoom-approach/SKILL.md)|选择 Zoom 集成方式。|Anthropic|MIT|
|[code-review](third_party/anthropics/knowledge-work-plugins/engineering/skills/code-review/SKILL.md)|审阅代码变更。|Anthropic|Apache-2.0|
|[contact-center/android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/android/SKILL.md)|集成 Android 版 Zoom 联络中心。|Anthropic|MIT|
|[contact-center/ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/ios/SKILL.md)|集成 iOS 版 Zoom 联络中心。|Anthropic|MIT|
|[contact-center/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/web/SKILL.md)|集成网页版 Zoom 联络中心。|Anthropic|MIT|
|[cowork-plugin-customizer](third_party/anthropics/knowledge-work-plugins/cowork-plugin-management/skills/cowork-plugin-customizer/SKILL.md)|按团队需求定制 Cowork 插件。|Anthropic|Apache-2.0|
|[create-cowork-plugin](third_party/anthropics/knowledge-work-plugins/cowork-plugin-management/skills/create-cowork-plugin/SKILL.md)|创建 Cowork 插件。|Anthropic|Apache-2.0|
|[debug](third_party/anthropics/knowledge-work-plugins/engineering/skills/debug/SKILL.md)|定位并排查代码问题。|Anthropic|Apache-2.0|
|[debug-zoom](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/debug-zoom/SKILL.md)|排查 Zoom 应用故障。|Anthropic|MIT|
|[debug-zoom-integration](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/debug-zoom-integration/SKILL.md)|诊断 Zoom 集成问题。|Anthropic|MIT|
|[deploy-checklist](third_party/anthropics/knowledge-work-plugins/engineering/skills/deploy-checklist/SKILL.md)|整理部署检查清单。|Anthropic|Apache-2.0|
|[design-mcp-workflow](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/design-mcp-workflow/SKILL.md)|规划设计工具的 MCP 工作流。|Anthropic|MIT|
|[development-extensions](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/development-extensions/SKILL.md) ↗|了解 OpenMM 分子模拟扩展的开发方式。|OpenMM · AREX|多种许可|
|[documentation](third_party/anthropics/knowledge-work-plugins/engineering/skills/documentation/SKILL.md)|编写技术说明。|Anthropic|Apache-2.0|
|[incident-response](third_party/anthropics/knowledge-work-plugins/engineering/skills/incident-response/SKILL.md)|协调故障响应与记录。|Anthropic|Apache-2.0|
|[meeting-sdk/linux](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/linux/SKILL.md)|集成 Linux 版会议 SDK。|Anthropic|MIT|
|[molclaw-file-transfer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-file-transfer/SKILL.md)|在本地与服务器之间传输研究文件。|MolClaw|MIT|
|[molclaw-scp-server](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-scp-server/SKILL.md)|接入 MolClaw 的 MCP 工具。|MolClaw|MIT|
|[plan-zoom-integration](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/plan-zoom-integration/SKILL.md)|设计 Zoom 集成方案。|Anthropic|MIT|
|[plan-zoom-product](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/plan-zoom-product/SKILL.md)|制定 Zoom 产品方案。|Anthropic|MIT|
|[probe-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/probe-sdk/SKILL.md)|查询 Zoom Probe SDK 用法。|Anthropic|MIT|
|[rivet-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/rivet-sdk/SKILL.md)|查询 Zoom Rivet SDK 用法。|Anthropic|MIT|
|[scribe](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/scribe/SKILL.md)|使用 Zoom Scribe 转录服务。|Anthropic|MIT|
|[setup-zoom-mcp](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/setup-zoom-mcp/SKILL.md)|配置 Zoom MCP。|Anthropic|MIT|
|[setup-zoom-oauth](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/setup-zoom-oauth/SKILL.md)|配置 Zoom OAuth。|Anthropic|MIT|
|[setup-zoom-webhooks](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/webhooks/SKILL.md)|配置 Zoom Webhook。|Anthropic|MIT|
|[setup-zoom-websockets](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/websockets/SKILL.md)|建立 Zoom WebSocket 连接。|Anthropic|MIT|
|[standup](third_party/anthropics/knowledge-work-plugins/engineering/skills/standup/SKILL.md)|整理站会要点。|Anthropic|Apache-2.0|
|[start](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/start/SKILL.md)|选择 Zoom 开发入口。|Anthropic / zoom-plugin|MIT|
|[system-design](third_party/anthropics/knowledge-work-plugins/engineering/skills/system-design/SKILL.md)|设计系统组件与接口。|Anthropic|Apache-2.0|
|[tech-debt](third_party/anthropics/knowledge-work-plugins/engineering/skills/tech-debt/SKILL.md)|盘点技术债务。|Anthropic|Apache-2.0|
|[testing-strategy](third_party/anthropics/knowledge-work-plugins/engineering/skills/testing-strategy/SKILL.md)|制定软件测试策略。|Anthropic|Apache-2.0|
|[ui-toolkit/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/ui-toolkit/SKILL.md)|集成网页版 Zoom UI 工具包。|Anthropic|MIT|
|[video-sdk/linux](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/linux/SKILL.md)|集成 Linux 版视频 SDK。|Anthropic|MIT|
|[video-sdk/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/web/SKILL.md)|集成网页版视频 SDK。|Anthropic|MIT|
|[video-sdk/windows](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/windows/SKILL.md)|集成 Windows 版视频 SDK。|Anthropic|MIT|
|[virtual-agent/android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/android/SKILL.md)|集成 Android 版虚拟客服。|Anthropic|MIT|
|[virtual-agent/ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/ios/SKILL.md)|集成 iOS 版虚拟客服。|Anthropic|MIT|
|[virtual-agent/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/web/SKILL.md)|集成网页版虚拟客服。|Anthropic|MIT|
|[zoom-apps-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/zoom-apps-sdk/SKILL.md)|集成 Zoom Apps SDK。|Anthropic|MIT|
|[zoom-cobrowse-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/cobrowse-sdk/SKILL.md)|集成 Zoom 协同浏览 SDK。|Anthropic|MIT|
|[zoom-general](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/general/SKILL.md)|查询 Zoom 开发选项。|Anthropic|MIT|
|[zoom-mcp](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/zoom-mcp/SKILL.md)|连接 Zoom MCP 工具。|Anthropic|MIT|
|[zoom-mcp/whiteboard](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/SKILL.md)|通过 Zoom MCP 操作白板。|Anthropic|MIT|
|[zoom-meeting-sdk-android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/android/SKILL.md)|集成 Android 版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-electron](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/electron/SKILL.md)|集成 Electron 版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/ios/SKILL.md)|集成 iOS 版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-macos](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/macos/SKILL.md)|集成 macOS 版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-react-native](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/react-native/SKILL.md)|集成 React Native 版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-unreal](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/unreal/SKILL.md)|集成 Unreal 版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/web/SKILL.md)|集成网页版会议 SDK。|Anthropic|MIT|
|[zoom-meeting-sdk-web-client-view](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/web/client-view/SKILL.md)|嵌入网页版会议客户端视图。|Anthropic|MIT|
|[zoom-meeting-sdk-web-component-view](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/web/component-view/SKILL.md)|嵌入网页版会议组件视图。|Anthropic|MIT|
|[zoom-meeting-sdk-windows](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/windows/SKILL.md)|集成 Windows 版会议 SDK。|Anthropic|MIT|
|[zoom-oauth](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/oauth/SKILL.md)|处理 Zoom OAuth 授权。|Anthropic|MIT|
|[zoom-rtms](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/rtms/SKILL.md)|接入 Zoom 实时媒体流。|Anthropic|MIT|
|[zoom-video-sdk-android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/android/SKILL.md)|集成 Android 版 Zoom 视频 SDK。|Anthropic|MIT|
|[zoom-video-sdk-flutter](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/flutter/SKILL.md)|集成 Flutter 版 Zoom 视频 SDK。|Anthropic|MIT|
|[zoom-video-sdk-ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/ios/SKILL.md)|集成 iOS 版 Zoom 视频 SDK。|Anthropic|MIT|
|[zoom-video-sdk-macos](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/macos/SKILL.md)|集成 macOS 版 Zoom 视频 SDK。|Anthropic|MIT|
|[zoom-video-sdk-react-native](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/react-native/SKILL.md)|集成 React Native 版 Zoom 视频 SDK。|Anthropic|MIT|
|[zoom-video-sdk-unity](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/unity/SKILL.md)|集成 Unity 版 Zoom 视频 SDK。|Anthropic|MIT|

</details>

<details>
<summary><strong>办公与内容制作</strong> (26)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[accessibility-review](third_party/anthropics/knowledge-work-plugins/design/skills/accessibility-review/SKILL.md)|检查界面无障碍问题。|Anthropic|Apache-2.0|
|[design-critique](third_party/anthropics/knowledge-work-plugins/design/skills/design-critique/SKILL.md)|评审设计方案。|Anthropic|Apache-2.0|
|[design-handoff](third_party/anthropics/knowledge-work-plugins/design/skills/design-handoff/SKILL.md)|整理设计交付材料。|Anthropic|Apache-2.0|
|[design-system](third_party/anthropics/knowledge-work-plugins/design/skills/design-system/SKILL.md)|维护设计规范与组件。|Anthropic|Apache-2.0|
|[digest](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/digest/SKILL.md)|汇总多个来源的近期动态。|Anthropic|Apache-2.0|
|[docx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/docx/SKILL.md) ↗|处理 Word 文档。|K-Dense · VenusFactory2|专有|
|[generate-image](third_party/K-Dense-AI/scientific-agent-skills/skills/generate-image/SKILL.md)|根据文字描述生成图像。|K-Dense AI|MIT|
|[knowledge-synthesis](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/knowledge-synthesis/SKILL.md)|综合多个来源的知识。|Anthropic|Apache-2.0|
|[liteparse](third_party/K-Dense-AI/scientific-agent-skills/skills/liteparse/SKILL.md)|解析文档并提取文本。|K-Dense AI|Apache-2.0|
|[markdown-mermaid-writing](third_party/K-Dense-AI/scientific-agent-skills/skills/markdown-mermaid-writing/SKILL.md)|用 Markdown 和 Mermaid 整理图文。|K-Dense AI|Apache-2.0|
|[markitdown](third_party/K-Dense-AI/scientific-agent-skills/skills/markitdown/SKILL.md)|将文档转为 Markdown。|K-Dense AI|MIT|
|[memory-management](third_party/anthropics/knowledge-work-plugins/productivity/skills/memory-management/SKILL.md)|整理长期工作记忆。|Anthropic|Apache-2.0|
|[open-notebook](third_party/K-Dense-AI/scientific-agent-skills/skills/open-notebook/SKILL.md)|使用 Open Notebook 组织研究材料。|K-Dense AI|MIT|
|[pdf](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/pdf/SKILL.md) ↗|读取和处理 PDF。|K-Dense · VenusFactory2|专有|
|[pptx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/pptx/SKILL.md) ↗|创建或编辑演示文稿。|K-Dense · VenusFactory2|专有|
|[research-synthesis](third_party/anthropics/knowledge-work-plugins/design/skills/research-synthesis/SKILL.md)|从用户研究中提炼主题。|Anthropic|Apache-2.0|
|[search](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/search/SKILL.md)|跨来源查找信息。|Anthropic|Apache-2.0|
|[search-strategy](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/search-strategy/SKILL.md)|设计跨来源搜索策略。|Anthropic|Apache-2.0|
|[source-management](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/source-management/SKILL.md)|管理信息来源。|Anthropic|Apache-2.0|
|[start](third_party/anthropics/knowledge-work-plugins/productivity/skills/start/SKILL.md)|初始化工作看板。|Anthropic / productivity|Apache-2.0|
|[task-management](third_party/anthropics/knowledge-work-plugins/productivity/skills/task-management/SKILL.md)|管理任务清单。|Anthropic|Apache-2.0|
|[update](third_party/anthropics/knowledge-work-plugins/productivity/skills/update/SKILL.md)|同步待办事项和工作记忆。|Anthropic|Apache-2.0|
|[user-research](third_party/anthropics/knowledge-work-plugins/design/skills/user-research/SKILL.md)|设计用户研究。|Anthropic|Apache-2.0|
|[ux-copy](third_party/anthropics/knowledge-work-plugins/design/skills/ux-copy/SKILL.md)|撰写界面提示与操作文案。|Anthropic|Apache-2.0|
|[view-pdf](third_party/anthropics/knowledge-work-plugins/pdf-viewer/skills/view-pdf/SKILL.md)|查看 PDF 内容。|Anthropic|Apache-2.0|
|[xlsx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/xlsx/SKILL.md) ↗|处理电子表格。|K-Dense · VenusFactory2|专有|

</details>

<details>
<summary><strong>商业与运营</strong> (156)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[account-context](third_party/anthropics/knowledge-work-plugins/sales/skills/account-context/SKILL.md)|汇总客户背景与近期活动。|Anthropic|Apache-2.0|
|[account-plan](third_party/anthropics/knowledge-work-plugins/sales/skills/account-plan/SKILL.md)|制定客户跟进计划。|Anthropic|Apache-2.0|
|[account-research](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/account-research/SKILL.md)|汇总客户及其团队动向。|Anthropic / common-room|Apache-2.0|
|[account-research](third_party/anthropics/knowledge-work-plugins/sales/skills/account-research/SKILL.md)|研究目标企业和潜在客户。|Anthropic / sales|Apache-2.0|
|[account-tiering](third_party/anthropics/knowledge-work-plugins/sales/skills/account-tiering/SKILL.md)|按优先级划分客户。|Anthropic|Apache-2.0|
|[ad-manager](third_party/anthropics/knowledge-work-plugins/small-business/skills/ad-manager/SKILL.md)|管理广告投放。|Anthropic|Apache-2.0|
|[ap-processor](third_party/anthropics/knowledge-work-plugins/small-business/skills/ap-processor/SKILL.md)|整理应付账款与供应商账单。|Anthropic|Apache-2.0|
|[audit-support](third_party/anthropics/knowledge-work-plugins/finance/skills/audit-support/SKILL.md)|准备审计材料和证据。|Anthropic|Apache-2.0|
|[brand-review](third_party/anthropics/knowledge-work-plugins/marketing/skills/brand-review/SKILL.md)|审核内容的品牌一致性。|Anthropic|Apache-2.0|
|[brand-style](third_party/anthropics/knowledge-work-plugins/small-business/skills/brand-style/SKILL.md)|整理品牌视觉与文字风格。|Anthropic|Apache-2.0|
|[brand-voice-enforcement](third_party/anthropics/knowledge-work-plugins/partner-built/brand-voice/skills/brand-voice-enforcement/SKILL.md)|按品牌规范检查文案语气。|Anthropic|MIT|
|[brief](third_party/anthropics/knowledge-work-plugins/legal/skills/brief/SKILL.md)|整理法律事务背景和最新进展。|Anthropic|Apache-2.0|
|[build-agent](third_party/anthropics/knowledge-work-plugins/small-business/skills/build-agent/SKILL.md)|将重复的手工任务整理为可复用技能。|Anthropic|Apache-2.0|
|[build-connector](third_party/anthropics/knowledge-work-plugins/small-business/skills/build-connector/SKILL.md)|开发外部数据连接器。|Anthropic|Apache-2.0|
|[business-pulse](third_party/anthropics/knowledge-work-plugins/small-business/skills/business-pulse/SKILL.md)|汇总业务经营情况。|Anthropic|Apache-2.0|
|[call-list](third_party/anthropics/knowledge-work-plugins/small-business/skills/call-list/SKILL.md)|整理当天的客户通话清单。|Anthropic|Apache-2.0|
|[call-prep](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/call-prep/SKILL.md)|整理客户通话背景。|Anthropic / common-room|Apache-2.0|
|[call-prep](third_party/anthropics/knowledge-work-plugins/sales/skills/call-prep/SKILL.md)|准备销售通话提纲。|Anthropic / sales|Apache-2.0|
|[call-summary](third_party/anthropics/knowledge-work-plugins/sales/skills/call-summary/SKILL.md)|总结客户通话。|Anthropic|Apache-2.0|
|[campaign-plan](third_party/anthropics/knowledge-work-plugins/marketing/skills/campaign-plan/SKILL.md)|制定营销活动计划。|Anthropic|Apache-2.0|
|[canva-creator](third_party/anthropics/knowledge-work-plugins/small-business/skills/canva-creator/SKILL.md)|制作 Canva 内容。|Anthropic|Apache-2.0|
|[capacity-plan](third_party/anthropics/knowledge-work-plugins/operations/skills/capacity-plan/SKILL.md)|估算团队工作量与产能。|Anthropic|Apache-2.0|
|[cash-flow-snapshot](third_party/anthropics/knowledge-work-plugins/small-business/skills/cash-flow-snapshot/SKILL.md)|汇总现金流状况。|Anthropic|Apache-2.0|
|[change-request](third_party/anthropics/knowledge-work-plugins/operations/skills/change-request/SKILL.md)|记录变更请求与影响。|Anthropic|Apache-2.0|
|[close-management](third_party/anthropics/knowledge-work-plugins/finance/skills/close-management/SKILL.md)|管理财务关账进度。|Anthropic|Apache-2.0|
|[close-month](third_party/anthropics/knowledge-work-plugins/small-business/skills/close-month/SKILL.md)|核对月度结账事项。|Anthropic|Apache-2.0|
|[close-plan](third_party/anthropics/knowledge-work-plugins/sales/skills/close-plan/SKILL.md)|制定成交计划与双方行动清单。|Anthropic|Apache-2.0|
|[comp-analysis](third_party/anthropics/knowledge-work-plugins/human-resources/skills/comp-analysis/SKILL.md)|分析薪酬区间和公平性。|Anthropic|Apache-2.0|
|[competitive-brief](third_party/anthropics/knowledge-work-plugins/marketing/skills/competitive-brief/SKILL.md)|编制竞品营销简报。|Anthropic / marketing|Apache-2.0|
|[competitive-brief](third_party/anthropics/knowledge-work-plugins/product-management/skills/competitive-brief/SKILL.md)|比较竞争产品的差异。|Anthropic / product-management|Apache-2.0|
|[competitive-intelligence](third_party/anthropics/knowledge-work-plugins/sales/skills/competitive-intelligence/SKILL.md)|汇集竞争情报。|Anthropic|Apache-2.0|
|[compliance-check](third_party/anthropics/knowledge-work-plugins/legal/skills/compliance-check/SKILL.md)|检查拟议项目的合规要求。|Anthropic|Apache-2.0|
|[compliance-tracking](third_party/anthropics/knowledge-work-plugins/operations/skills/compliance-tracking/SKILL.md)|跟踪合规事项与审计准备。|Anthropic|Apache-2.0|
|[compose-outreach](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/compose-outreach/SKILL.md)|起草客户联系消息。|Anthropic|Apache-2.0|
|[contact-actions](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/contact-actions/SKILL.md)|管理联系人及后续操作。|Anthropic|Apache-2.0|
|[contact-research](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/contact-research/SKILL.md)|调查联系人背景。|Anthropic|Apache-2.0|
|[content-creation](third_party/anthropics/knowledge-work-plugins/marketing/skills/content-creation/SKILL.md)|撰写营销内容。|Anthropic|Apache-2.0|
|[content-strategy](third_party/anthropics/knowledge-work-plugins/small-business/skills/content-strategy/SKILL.md)|规划内容主题与渠道。|Anthropic|Apache-2.0|
|[contract-review](third_party/anthropics/knowledge-work-plugins/small-business/skills/contract-review/SKILL.md)|审阅合同条款。|Anthropic|Apache-2.0|
|[create-an-asset](third_party/anthropics/knowledge-work-plugins/sales/skills/create-an-asset/SKILL.md)|制作客户演示和产品单页。|Anthropic|Apache-2.0|
|[crm-autopilot](third_party/anthropics/knowledge-work-plugins/small-business/skills/crm-autopilot/SKILL.md)|整理 CRM 日常更新。|Anthropic|Apache-2.0|
|[crm-hygiene-check](third_party/anthropics/knowledge-work-plugins/sales/skills/crm-hygiene-check/SKILL.md)|检查 CRM 数据完整性。|Anthropic|Apache-2.0|
|[customer-escalation](third_party/anthropics/knowledge-work-plugins/customer-support/skills/customer-escalation/SKILL.md)|处理升级的客户问题。|Anthropic|Apache-2.0|
|[customer-health](third_party/anthropics/knowledge-work-plugins/sales/skills/customer-health/SKILL.md)|评估客户关系状态。|Anthropic|Apache-2.0|
|[customer-research](third_party/anthropics/knowledge-work-plugins/customer-support/skills/customer-research/SKILL.md)|汇总客户研究资料。|Anthropic|Apache-2.0|
|[customer-voice](third_party/anthropics/knowledge-work-plugins/sales/skills/customer-voice/SKILL.md)|分析用户反馈。|Anthropic|Apache-2.0|
|[daily-briefing](third_party/anthropics/knowledge-work-plugins/sales/skills/daily-briefing/SKILL.md)|生成每日简报。|Anthropic|Apache-2.0|
|[deal-advance-gap](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-advance-gap/SKILL.md)|识别商机推进中的缺口。|Anthropic|Apache-2.0|
|[deal-review](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-review/SKILL.md)|复核单个商机及潜在风险。|Anthropic|Apache-2.0|
|[deal-signals](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-signals/SKILL.md)|分析成交信号。|Anthropic|Apache-2.0|
|[deal-slip-scenario](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-slip-scenario/SKILL.md)|评估成交延期的影响。|Anthropic|Apache-2.0|
|[discover-brand](third_party/anthropics/knowledge-work-plugins/partner-built/brand-voice/skills/discover-brand/SKILL.md)|搜集并归纳品牌材料。|Anthropic|MIT|
|[draft-content](third_party/anthropics/knowledge-work-plugins/marketing/skills/draft-content/SKILL.md)|起草内容。|Anthropic|Apache-2.0|
|[draft-offer](third_party/anthropics/knowledge-work-plugins/human-resources/skills/draft-offer/SKILL.md)|起草录用函与薪酬条款。|Anthropic|Apache-2.0|
|[draft-outreach](third_party/anthropics/knowledge-work-plugins/sales/skills/draft-outreach/SKILL.md)|撰写对外联系邮件。|Anthropic|Apache-2.0|
|[draft-response](third_party/anthropics/knowledge-work-plugins/customer-support/skills/draft-response/SKILL.md)|起草客户回复。|Anthropic|Apache-2.0|
|[email-sequence](third_party/anthropics/knowledge-work-plugins/marketing/skills/email-sequence/SKILL.md)|规划连续邮件内容。|Anthropic|Apache-2.0|
|[end-of-day](third_party/anthropics/knowledge-work-plugins/sales/skills/end-of-day/SKILL.md)|汇总当天工作和待办事项。|Anthropic|Apache-2.0|
|[enrich-lead](third_party/anthropics/knowledge-work-plugins/partner-built/apollo/skills/enrich-lead/SKILL.md)|补充潜在客户资料。|Anthropic|MIT|
|[expansion-whitespace](third_party/anthropics/knowledge-work-plugins/sales/skills/expansion-whitespace/SKILL.md)|识别现有客户的扩展机会。|Anthropic|Apache-2.0|
|[financial-statements](third_party/anthropics/knowledge-work-plugins/finance/skills/financial-statements/SKILL.md)|整理财务报表。|Anthropic|Apache-2.0|
|[forecast](third_party/anthropics/knowledge-work-plugins/sales/skills/forecast/SKILL.md)|估算销售预测。|Anthropic|Apache-2.0|
|[grant-rfp-writer](third_party/anthropics/knowledge-work-plugins/small-business/skills/grant-rfp-writer/SKILL.md)|撰写资助申请与招标答复。|Anthropic|Apache-2.0|
|[grow-pipeline](third_party/anthropics/knowledge-work-plugins/small-business/skills/grow-pipeline/SKILL.md)|扩展潜在客户清单。|Anthropic|Apache-2.0|
|[growth-pulse](third_party/anthropics/knowledge-work-plugins/small-business/skills/growth-pulse/SKILL.md)|分析小企业增长指标。|Anthropic|Apache-2.0|
|[guideline-generation](third_party/anthropics/knowledge-work-plugins/partner-built/brand-voice/skills/guideline-generation/SKILL.md)|编写品牌语气指南。|Anthropic|MIT|
|[handle-objection](third_party/anthropics/knowledge-work-plugins/sales/skills/handle-objection/SKILL.md)|整理客户异议与答复。|Anthropic|Apache-2.0|
|[hiring-screener](third_party/anthropics/knowledge-work-plugins/small-business/skills/hiring-screener/SKILL.md)|按招聘要求筛查候选人。|Anthropic|Apache-2.0|
|[inbox-manager](third_party/anthropics/knowledge-work-plugins/small-business/skills/inbox-manager/SKILL.md)|分类处理收件箱。|Anthropic|Apache-2.0|
|[inbox-sweep](third_party/anthropics/knowledge-work-plugins/sales/skills/inbox-sweep/SKILL.md)|扫描并整理待办邮件。|Anthropic|Apache-2.0|
|[interview-prep](third_party/anthropics/knowledge-work-plugins/human-resources/skills/interview-prep/SKILL.md)|制定面试问题和评分标准。|Anthropic|Apache-2.0|
|[inventory-planner](third_party/anthropics/knowledge-work-plugins/small-business/skills/inventory-planner/SKILL.md)|规划库存和补货。|Anthropic|Apache-2.0|
|[invoice-chase](third_party/anthropics/knowledge-work-plugins/small-business/skills/invoice-chase/SKILL.md)|跟踪逾期发票。|Anthropic|Apache-2.0|
|[job-post-builder](third_party/anthropics/knowledge-work-plugins/small-business/skills/job-post-builder/SKILL.md)|撰写招聘启事。|Anthropic|Apache-2.0|
|[journal-entry](third_party/anthropics/knowledge-work-plugins/finance/skills/journal-entry/SKILL.md)|整理会计分录。|Anthropic|Apache-2.0|
|[journal-entry-prep](third_party/anthropics/knowledge-work-plugins/finance/skills/journal-entry-prep/SKILL.md)|准备会计分录和依据。|Anthropic|Apache-2.0|
|[kb-article](third_party/anthropics/knowledge-work-plugins/customer-support/skills/kb-article/SKILL.md)|撰写知识库文章。|Anthropic|Apache-2.0|
|[lead-finder](third_party/anthropics/knowledge-work-plugins/small-business/skills/lead-finder/SKILL.md)|查找潜在客户。|Anthropic|Apache-2.0|
|[lead-triage](third_party/anthropics/knowledge-work-plugins/sales/skills/lead-triage/SKILL.md)|对销售线索分级。|Anthropic / sales|Apache-2.0|
|[lead-triage](third_party/anthropics/knowledge-work-plugins/small-business/skills/lead-triage/SKILL.md)|梳理小企业的客户线索。|Anthropic / small-business|Apache-2.0|
|[legal-response](third_party/anthropics/knowledge-work-plugins/legal/skills/legal-response/SKILL.md)|准备法律事务回复。|Anthropic|Apache-2.0|
|[legal-risk-assessment](third_party/anthropics/knowledge-work-plugins/legal/skills/legal-risk-assessment/SKILL.md)|评估法律风险因素。|Anthropic|Apache-2.0|
|[log-activity](third_party/anthropics/knowledge-work-plugins/sales/skills/log-activity/SKILL.md)|将沟通记录整理到 CRM。|Anthropic|Apache-2.0|
|[manager-report](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/manager-report/SKILL.md)|撰写经理工作报告。|Anthropic|Apache-2.0|
|[market-research-reports](third_party/K-Dense-AI/scientific-agent-skills/skills/market-research-reports/SKILL.md)|编制市场研究报告。|K-Dense AI|MIT|
|[marketing-monday](third_party/anthropics/knowledge-work-plugins/small-business/skills/marketing-monday/SKILL.md)|汇总每周营销和增长情况。|Anthropic|Apache-2.0|
|[meeting-briefing](third_party/anthropics/knowledge-work-plugins/legal/skills/meeting-briefing/SKILL.md)|准备会议背景材料。|Anthropic|Apache-2.0|
|[metrics-review](third_party/anthropics/knowledge-work-plugins/product-management/skills/metrics-review/SKILL.md)|复盘指标变化。|Anthropic|Apache-2.0|
|[monday-brief](third_party/anthropics/knowledge-work-plugins/small-business/skills/monday-brief/SKILL.md)|准备周一经营简报。|Anthropic|Apache-2.0|
|[month-end-prep](third_party/anthropics/knowledge-work-plugins/small-business/skills/month-end-prep/SKILL.md)|整理月末结账资料。|Anthropic|Apache-2.0|
|[onboarding](third_party/anthropics/knowledge-work-plugins/human-resources/skills/onboarding/SKILL.md)|规划入职流程。|Anthropic|Apache-2.0|
|[org-planning](third_party/anthropics/knowledge-work-plugins/human-resources/skills/org-planning/SKILL.md)|规划组织架构。|Anthropic|Apache-2.0|
|[outreach-composer](third_party/anthropics/knowledge-work-plugins/small-business/skills/outreach-composer/SKILL.md)|撰写针对客户的联系内容。|Anthropic|Apache-2.0|
|[pay-the-bills](third_party/anthropics/knowledge-work-plugins/small-business/skills/pay-the-bills/SKILL.md)|核对待付账单与支付安排。|Anthropic|Apache-2.0|
|[payroll-prep](third_party/anthropics/knowledge-work-plugins/small-business/skills/payroll-prep/SKILL.md)|准备工资核算资料。|Anthropic|Apache-2.0|
|[people-report](third_party/anthropics/knowledge-work-plugins/human-resources/skills/people-report/SKILL.md)|整理人员数据报告。|Anthropic|Apache-2.0|
|[performance-report](third_party/anthropics/knowledge-work-plugins/marketing/skills/performance-report/SKILL.md)|汇总营销效果。|Anthropic|Apache-2.0|
|[performance-review](third_party/anthropics/knowledge-work-plugins/human-resources/skills/performance-review/SKILL.md)|整理绩效评审材料。|Anthropic|Apache-2.0|
|[pipeline-review](third_party/anthropics/knowledge-work-plugins/sales/skills/pipeline-review/SKILL.md)|复核销售管线。|Anthropic|Apache-2.0|
|[plan-payroll](third_party/anthropics/knowledge-work-plugins/small-business/skills/plan-payroll/SKILL.md)|规划工资支出。|Anthropic|Apache-2.0|
|[policy-lookup](third_party/anthropics/knowledge-work-plugins/human-resources/skills/policy-lookup/SKILL.md)|查找企业内部政策。|Anthropic|Apache-2.0|
|[process-doc](third_party/anthropics/knowledge-work-plugins/operations/skills/process-doc/SKILL.md)|编写流程文档。|Anthropic|Apache-2.0|
|[process-optimization](third_party/anthropics/knowledge-work-plugins/operations/skills/process-optimization/SKILL.md)|识别流程瓶颈。|Anthropic|Apache-2.0|
|[product-brainstorming](third_party/anthropics/knowledge-work-plugins/product-management/skills/product-brainstorming/SKILL.md)|探索产品创意。|Anthropic|Apache-2.0|
|[proposal-builder](third_party/anthropics/knowledge-work-plugins/small-business/skills/proposal-builder/SKILL.md)|撰写业务提案。|Anthropic|Apache-2.0|
|[prospect](third_party/anthropics/knowledge-work-plugins/partner-built/apollo/skills/prospect/SKILL.md)|通过 Apollo 查找潜在客户。|Anthropic / apollo|MIT|
|[prospect](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/prospect/SKILL.md)|通过 Common Room 筛选潜在客户。|Anthropic / common-room|Apache-2.0|
|[reactivate](third_party/anthropics/knowledge-work-plugins/small-business/skills/reactivate/SKILL.md)|重新跟进沉寂客户。|Anthropic|Apache-2.0|
|[reconciliation](third_party/anthropics/knowledge-work-plugins/finance/skills/reconciliation/SKILL.md)|核对账目差异。|Anthropic|Apache-2.0|
|[recruiting-pipeline](third_party/anthropics/knowledge-work-plugins/human-resources/skills/recruiting-pipeline/SKILL.md)|跟踪招聘流程。|Anthropic|Apache-2.0|
|[renewal-radar](third_party/anthropics/knowledge-work-plugins/sales/skills/renewal-radar/SKILL.md)|追踪续约时间与风险。|Anthropic|Apache-2.0|
|[rep-context](third_party/anthropics/knowledge-work-plugins/sales/skills/rep-context/SKILL.md)|整理销售代表的业务背景。|Anthropic|Apache-2.0|
|[report-builder](third_party/anthropics/knowledge-work-plugins/small-business/skills/report-builder/SKILL.md)|定义可重复生成的业务报表。|Anthropic|Apache-2.0|
|[report-pack](third_party/anthropics/knowledge-work-plugins/small-business/skills/report-pack/SKILL.md)|汇总定期报告。|Anthropic|Apache-2.0|
|[restock](third_party/anthropics/knowledge-work-plugins/small-business/skills/restock/SKILL.md)|评估补货需求。|Anthropic|Apache-2.0|
|[review-contract](third_party/anthropics/knowledge-work-plugins/legal/skills/review-contract/SKILL.md)|检查合同条款与义务。|Anthropic|Apache-2.0|
|[review-reputation](third_party/anthropics/knowledge-work-plugins/small-business/skills/review-reputation/SKILL.md)|汇总外部评价和声誉。|Anthropic|Apache-2.0|
|[risk-assessment](third_party/anthropics/knowledge-work-plugins/operations/skills/risk-assessment/SKILL.md)|识别运营风险。|Anthropic|Apache-2.0|
|[roadmap-update](third_party/anthropics/knowledge-work-plugins/product-management/skills/roadmap-update/SKILL.md)|更新产品路线图。|Anthropic|Apache-2.0|
|[roi-attribution](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/roi-attribution/SKILL.md)|评估投入产出和归因。|Anthropic|Apache-2.0|
|[route-lead](third_party/anthropics/knowledge-work-plugins/sales/skills/route-lead/SKILL.md)|分配销售线索。|Anthropic|Apache-2.0|
|[runbook](third_party/anthropics/knowledge-work-plugins/operations/skills/runbook/SKILL.md)|编写运维手册。|Anthropic|Apache-2.0|
|[schedule-meeting](third_party/anthropics/knowledge-work-plugins/sales/skills/schedule-meeting/SKILL.md)|规划会议时间。|Anthropic|Apache-2.0|
|[seo-ai-visibility](third_party/anthropics/knowledge-work-plugins/small-business/skills/seo-ai-visibility/SKILL.md)|分析搜索引擎与 AI 搜索可见性。|Anthropic|Apache-2.0|
|[seo-audit](third_party/anthropics/knowledge-work-plugins/marketing/skills/seo-audit/SKILL.md)|检查网站搜索优化情况。|Anthropic|Apache-2.0|
|[sequence-load](third_party/anthropics/knowledge-work-plugins/partner-built/apollo/skills/sequence-load/SKILL.md)|整理连续跟进任务。|Anthropic|MIT|
|[setup](third_party/anthropics/knowledge-work-plugins/sales/skills/setup/SKILL.md)|检查首次使用所需的连接。|Anthropic|Apache-2.0|
|[signature-request](third_party/anthropics/knowledge-work-plugins/legal/skills/signature-request/SKILL.md)|准备签名请求。|Anthropic|Apache-2.0|
|[slack-messaging](third_party/anthropics/knowledge-work-plugins/partner-built/slack/skills/slack-messaging/SKILL.md)|整理 Slack 消息。|Anthropic|MIT|
|[slack-search](third_party/anthropics/knowledge-work-plugins/partner-built/slack/skills/slack-search/SKILL.md)|检索 Slack 沟通记录。|Anthropic|MIT|
|[smb-onboard](third_party/anthropics/knowledge-work-plugins/small-business/skills/smb-onboard/SKILL.md)|准备小企业员工培训材料。|Anthropic|Apache-2.0|
|[smb-router](third_party/anthropics/knowledge-work-plugins/small-business/skills/smb-router/SKILL.md)|匹配小企业日常任务与工具。|Anthropic|Apache-2.0|
|[social-content-engine](third_party/anthropics/knowledge-work-plugins/small-business/skills/social-content-engine/SKILL.md)|策划社交媒体内容。|Anthropic|Apache-2.0|
|[sox-testing](third_party/anthropics/knowledge-work-plugins/finance/skills/sox-testing/SKILL.md)|整理 SOX 内控测试。|Anthropic|Apache-2.0|
|[speed-to-lead](third_party/anthropics/knowledge-work-plugins/small-business/skills/speed-to-lead/SKILL.md)|检查销售线索的响应速度。|Anthropic|Apache-2.0|
|[sprint-planning](third_party/anthropics/knowledge-work-plugins/product-management/skills/sprint-planning/SKILL.md)|制定迭代计划。|Anthropic|Apache-2.0|
|[stakeholder-map](third_party/anthropics/knowledge-work-plugins/sales/skills/stakeholder-map/SKILL.md)|梳理项目相关人员。|Anthropic|Apache-2.0|
|[stakeholder-update](third_party/anthropics/knowledge-work-plugins/product-management/skills/stakeholder-update/SKILL.md)|编写项目进度通报。|Anthropic|Apache-2.0|
|[status-report](third_party/anthropics/knowledge-work-plugins/operations/skills/status-report/SKILL.md)|生成状态报告。|Anthropic|Apache-2.0|
|[synthesize-research](third_party/anthropics/knowledge-work-plugins/product-management/skills/synthesize-research/SKILL.md)|整理研究发现和证据。|Anthropic|Apache-2.0|
|[tax-prep](third_party/anthropics/knowledge-work-plugins/small-business/skills/tax-prep/SKILL.md)|整理纳税申报材料。|Anthropic|Apache-2.0|
|[tax-season-organizer](third_party/anthropics/knowledge-work-plugins/small-business/skills/tax-season-organizer/SKILL.md)|归集报税季所需文件。|Anthropic|Apache-2.0|
|[team-pipeline](third_party/anthropics/knowledge-work-plugins/sales/skills/team-pipeline/SKILL.md)|汇总团队销售管线。|Anthropic|Apache-2.0|
|[ticket-deflector](third_party/anthropics/knowledge-work-plugins/small-business/skills/ticket-deflector/SKILL.md)|通过已有知识解答重复工单。|Anthropic|Apache-2.0|
|[ticket-triage](third_party/anthropics/knowledge-work-plugins/customer-support/skills/ticket-triage/SKILL.md)|对工单分类与定级。|Anthropic|Apache-2.0|
|[triage-nda](third_party/anthropics/knowledge-work-plugins/legal/skills/triage-nda/SKILL.md)|初审保密协议。|Anthropic|Apache-2.0|
|[update-opportunity](third_party/anthropics/knowledge-work-plugins/sales/skills/update-opportunity/SKILL.md)|更新商机信息。|Anthropic|Apache-2.0|
|[usfiscaldata](third_party/K-Dense-AI/scientific-agent-skills/skills/usfiscaldata/SKILL.md)|查询美国财政部公开数据。|K-Dense AI|MIT|
|[variance-analysis](third_party/anthropics/knowledge-work-plugins/finance/skills/variance-analysis/SKILL.md)|分析财务差异。|Anthropic|Apache-2.0|
|[vendor-check](third_party/anthropics/knowledge-work-plugins/legal/skills/vendor-check/SKILL.md)|查找供应商协议状态。|Anthropic|Apache-2.0|
|[vendor-review](third_party/anthropics/knowledge-work-plugins/operations/skills/vendor-review/SKILL.md)|复核供应商信息。|Anthropic|Apache-2.0|
|[watchlist](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/watchlist/SKILL.md)|跟踪重要客户与联系人变化。|Anthropic|Apache-2.0|
|[weekly-prep-brief](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/weekly-prep-brief/SKILL.md)|准备一周工作简报。|Anthropic|Apache-2.0|
|[weekly-wrap](third_party/anthropics/knowledge-work-plugins/sales/skills/weekly-wrap/SKILL.md)|汇总本周进展。|Anthropic|Apache-2.0|
|[win-loss-review](third_party/anthropics/knowledge-work-plugins/sales/skills/win-loss-review/SKILL.md)|复盘商机成败。|Anthropic|Apache-2.0|
|[write-spec](third_party/anthropics/knowledge-work-plugins/product-management/skills/write-spec/SKILL.md)|撰写产品需求说明。|Anthropic|Apache-2.0|

</details>

<details>
<summary><strong>其他学科与工具</strong> (15)</summary>

|名称|功能|来源|许可|
|---|---|---|---|
|[astropy](third_party/K-Dense-AI/scientific-agent-skills/skills/astropy/SKILL.md)|用 Astropy 处理天文数据和坐标。|K-Dense AI|BSD-3-Clause|
|[cirq](third_party/K-Dense-AI/scientific-agent-skills/skills/cirq/SKILL.md)|用 Cirq 构建量子电路。|K-Dense AI|Apache-2.0|
|[consciousness-council](third_party/K-Dense-AI/scientific-agent-skills/skills/consciousness-council/SKILL.md)|从多个视角分析决策取舍。|K-Dense AI|MIT|
|[dhdna-profiler](third_party/K-Dense-AI/scientific-agent-skills/skills/dhdna-profiler/SKILL.md)|用 DHDNA 框架梳理推理和写作风格。|K-Dense AI|MIT|
|[fictiv](third_party/K-Dense-AI/scientific-agent-skills/skills/fictiv/SKILL.md)|使用 Fictiv 管理按需制造任务。|K-Dense AI|MIT|
|[fluidsim](third_party/K-Dense-AI/scientific-agent-skills/skills/fluidsim/SKILL.md)|使用 FluidSim 模拟流体。|K-Dense AI|MIT|
|[geopandas](third_party/K-Dense-AI/scientific-agent-skills/skills/geopandas/SKILL.md)|用 GeoPandas 分析地理数据。|K-Dense AI|MIT|
|[iso-standards-readiness](third_party/K-Dense-AI/scientific-agent-skills/skills/iso-standards-readiness/SKILL.md)|整理 ISO 标准准备材料。|K-Dense AI|MIT|
|[marine-carbonate-chemistry](third_party/K-Dense-AI/scientific-agent-skills/skills/marine-carbonate-chemistry/SKILL.md)|分析海洋碳酸盐体系。|K-Dense AI|MIT|
|[openpiv](third_party/K-Dense-AI/scientific-agent-skills/skills/openpiv/SKILL.md)|通过 OpenPIV 分析粒子图像测速数据。|K-Dense AI|BSD-3-Clause|
|[pennylane](third_party/K-Dense-AI/scientific-agent-skills/skills/pennylane/SKILL.md)|用 PennyLane 构建量子机器学习模型。|K-Dense AI|Apache-2.0|
|[pybamm](third_party/K-Dense-AI/scientific-agent-skills/skills/pybamm/SKILL.md)|用 PyBaMM 模拟电池。|K-Dense AI|MIT|
|[qiskit](third_party/K-Dense-AI/scientific-agent-skills/skills/qiskit/SKILL.md)|用 Qiskit 构建量子电路。|K-Dense AI|Apache-2.0|
|[qutip](third_party/K-Dense-AI/scientific-agent-skills/skills/qutip/SKILL.md)|用 QuTiP 模拟量子体系。|K-Dense AI|MIT|
|[simpy](third_party/K-Dense-AI/scientific-agent-skills/skills/simpy/SKILL.md)|用 SimPy 模拟离散事件。|K-Dense AI|MIT|

</details>

[返回分类](#按研究方向浏览) · [筛选本方向](https://llm4bio.github.io/skills/?group=tools) · [本分类 Star 排行榜](https://llm4bio.github.io/skills/?group=tools&rank=stars)

## 使用方法

1. 点击名称查看输入、依赖和许可。安装独立技能时，先核对目标目录是否有同名文件夹，再复制完整目录并保留配套脚本、参考资料和许可声明。
2. 部分技能依赖共享代码、模型权重、数据库或在线服务。请按上游说明配置这些依赖。
3. 可从[多肽技能安装与首个计算示例](PEPTIDES.zh-CN.md#安装一个技能)开始。[测试报告](TEST_RESULTS.md)覆盖 86 个原创多肽指南，包括 16 个随附脚本、3 个上游程序、1 个库调用和 66 个局部检查。

### 目录与文件

[directory.json](directory.json) 中共有 1,875 条技能、7 条辅助指南、15 条工作流和 2 条方法记录。1,421 个 `SKILL.md` 文件中，1,415 个是技能，6 个是辅助指南。[skills/](skills/) 存放 87 个原创指南，[third_party/](third_party/) 存放 1,334 个上游 `SKILL.md` 文件。[catalog.json](catalog.json) 记录原创多肽技能的详细信息。

用 `id` 唯一识别记录，按 `source` 查找来源与固定版本。`file` 指向仓库文件，缺失时表示仅收录索引。`path` 是上游文件路径，`relatedURL` 是关联资源，`related` 标出次要用途标签。网页使用同一份目录数据。

## 许可与再分发

LLM4Bio 的原创指南、脚本、分类体系和目录原创部分采用 [MIT 许可证](LICENSE)。在复制或分发其全部或实质性部分时，须保留版权声明与许可声明。

第三方文件、说明文字和改编内容适用各自的上游条款。再分发时需保留对应许可证、署名及声明。以 NVIDIA 为例，文档可按 CC BY 4.0 使用，代码默认采用 Apache-2.0，部分导入的辅助代码采用 BSD-3-Clause。VenusFactory2 的项目许可含非商业限制。部分条目使用专有条款，部分未找到明确授权。目录收录本身不授予额外权利。软件包、数据、模型权重、商标及在线服务可能另有许可、费用或账号要求。

[第三方声明](THIRD_PARTY_NOTICES.md) 按来源列出具体版本、收录数量、许可证和例外情况。
