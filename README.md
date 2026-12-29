# LLM4BioSkills

**English** · [简体中文](README.zh-CN.md) · [Browse skills](https://llm4bio.github.io/skills/) · [Sources and licenses](THIRD_PARTY_NOTICES.md)

Search agent skills for bioinformatics, protein science and drug discovery. Open a card to see its purpose, whether it covers a task directly or as a secondary use, the original source and the applicable license. The directory starts with **1,397 research entries** across 16 areas. The [general tools](https://llm4bio.github.io/skills/?group=tools) view adds 501 entries from the same collections.

[Structure prediction](https://llm4bio.github.io/skills/?tag=fold) · [Complex prediction](https://llm4bio.github.io/skills/?tag=cofold) · [Structure similarity search](https://llm4bio.github.io/skills/?tag=search) · [Multiple alignment (MSA)](https://llm4bio.github.io/skills/?tag=msa) · [Antibody design](https://llm4bio.github.io/skills/?tag=ab) · [Peptide design](https://llm4bio.github.io/skills/?tag=pep) · [Enzyme design](https://llm4bio.github.io/skills/?tag=enz) · [Binder design](https://llm4bio.github.io/skills/?tag=bind)

## Browse by research area

[Protein sequences](https://llm4bio.github.io/skills/?group=proteins) (76) · [Structural biology](https://llm4bio.github.io/skills/?group=structure) (138) · [Protein design](https://llm4bio.github.io/skills/?group=design) (143) · [Peptide chemistry](https://llm4bio.github.io/skills/?group=peptides) (86)

[Sequencing & genomes](https://llm4bio.github.io/skills/?group=genomics) (86) · [Genetics & evolution](https://llm4bio.github.io/skills/?group=genetics) (82) · [RNA & epigenomics](https://llm4bio.github.io/skills/?group=transcriptomics) (63) · [Single cell & spatial](https://llm4bio.github.io/skills/?group=cells) (30)

[Proteomics & metabolites](https://llm4bio.github.io/skills/?group=omics) (34) · [Microbiology & ecology](https://llm4bio.github.io/skills/?group=ecology) (17) · [Systems biology](https://llm4bio.github.io/skills/?group=systems) (81) · [Drug discovery](https://llm4bio.github.io/skills/?group=discovery) (281)

[Simulation & chemistry](https://llm4bio.github.io/skills/?group=chemistry) (117) · [Clinical research](https://llm4bio.github.io/skills/?group=clinical) (121) · [Imaging & neuroscience](https://llm4bio.github.io/skills/?group=imaging) (19) · [Research methods](https://llm4bio.github.io/skills/?group=methods) (298)

A record can belong to several areas. Selecting a task includes secondary uses by default. Turn on **Primary only** to narrow the results. For example, the peptide design filter includes guides that interpret model outputs. The [peptide chemistry collection](https://llm4bio.github.io/skills/?group=peptides) also covers representations, properties and analysis.

## What the repository contains

| Location | Contents | License and access |
| --- | --- | --- |
| [skills/](skills/) | 86 original English peptide guides, including 16 with Python scripts | [MIT](LICENSE) for LLM4Bio originals |
| [third_party/](third_party/) | 1,220 upstream entries, including 1,197 skills, 6 support guides, 15 workflows and 2 methods | Original terms by project, directory and file |
| [directory.json](directory.json) | 1,898 records in total, including 592 references without a local guide | Source and license fields accompany each record |
| [catalog.json](catalog.json) | The 86 peptide guides, grouped by question, tool and test scope | Original peptide catalog |
| [TEST_RESULTS.md](TEST_RESULTS.md) | Historical local cases for those 86 guides | See the scope of each case |

The working tree contains **1,289 `SKILL.md` files** including the six support guides. The 17 workflow and method documents have their own filenames. The default research view contains 1,382 skills, 13 workflows and 2 methods. Counts refer to source records. Different publishers may use the same skill name.

In [directory.json](directory.json), `source` selects an entry in `sources`. Combine its project and revision with `path` to locate the upstream version. A `file` field points to a copy here. A missing `file` means the record is a reference. A `relatedURL` identifies an analogous public resource. The `related` list marks secondary task tags. The site uses this same JSON file.

## Using third-party skills

Choose a record in the directory, open the pinned upstream guide and check its license, requirements and dependencies. For a self-contained skill, copy its entire directory with its scripts, references and notices. Compare names before copying two versions into the same agent workspace. Shared libraries, datasets, model weights and hosted services may require the upstream installation. Follow the project's own setup instructions in that case. The example below uses an original peptide guide.

## Peptide guides

Each original folder provides prerequisites, a procedure, a worked example and advice on interpreting results.

## Start with a question

|I want to…|Start here|What to look for|
|---|---|---|
|Check a sequence file|[FASTA](skills/peptide-fasta/SKILL.md)|Duplicate IDs, empty records and unusual letters|
|Turn a sequence into a chemical structure|[HELM](skills/peptide-helm/SKILL.md) or [pyPept](skills/peptide-pypept/SKILL.md)|Monomer identities, terminal groups and crosslinks|
|Calculate mass and formula|[RDKit](skills/peptide-rdkit/SKILL.md)|Exact mass versus average mass|
|Compare two stereoisomers|[SMILES](skills/peptide-smiles/SKILL.md) and [MAP4C](skills/peptide-map4c/SKILL.md)|Assigned stereocenters and fingerprint similarity|
|Understand charge at a given pH|[PepFuNN](skills/peptide-pepfunn/SKILL.md) and [pIChemiSt](skills/peptide-pichemist/SKILL.md)|Net charge at a chosen pH versus the pH of zero net charge|
|Find comparable positions across peptides|[Global alignment](skills/peptide-alignment/SKILL.md) or [PepSeA](skills/peptide-pepsea/SKILL.md)|Gaps and the mapping back to original residue positions|
|Explore a numeric descriptor table|[PCA](skills/peptide-pca/SKILL.md), [K-means](skills/peptide-kmeans/SKILL.md) or [t-SNE](skills/peptide-tsne/SKILL.md)|Variance, groups or local neighbors|

## Install one skill

Clone LLM4BioSkills and save its location.

```bash
git clone https://github.com/llm4bio/LLM4BioSkills.git
skills_dir="$PWD/LLM4BioSkills"
```

In the same terminal, switch to your target project directory and copy the entire folder for the skill you need. This example installs the RDKit skill.

```bash
mkdir -p .agents/skills
cp -R "$skills_dir/skills/peptide-rdkit" .agents/skills/
```

Reload your agent project and try: “Use $peptide-rdkit to calculate the formula and exact mass of NCC(=O)O.” The agent can read the instructions and run the bundled script once the Python dependencies are available.

## Run your first calculation

From the repository root, create an isolated environment for the RDKit skill.

```bash
cd skills/peptide-rdkit
python3 -m venv .venv
.venv/bin/python -m pip install rdkit
.venv/bin/python scripts/run.py 'NCC(=O)O'
```

This example uses free glycine. Expect C2H5NO2 and an exact mass near 75.03203 Da. A spectrum reports mass divided by charge, so check the ion and adduct before comparing it with this neutral mass.

## What was tested in the peptide collection

[Local case results](TEST_RESULTS.md) list an input, expected result, observed value and scope for each skill. The checks include 16 bundled entry points, 3 upstream programs or packages, 1 profile built with PyHMMER and 66 partial examples. Partial examples exercise a specific calculation or data check. Full model inference, paid platforms and live prediction services remain unverified.

## Peptide review coverage

[Erckes et al., Drug Discovery Today (2026)](https://doi.org/10.1016/j.drudis.2026.104612) lists 66 entries in Table 1. The natural product fingerprint workflow appears twice, giving 65 distinct entries. Another 21 skills cover methods and resources from the text. CamSol and CamSol-PTM share an entry, as do the ProtT5 variants. See the [PepCNN source mismatch](skills/peptide-pepcnn/SKILL.md) before selecting a classifier.

Use [catalog.json](catalog.json) for programmatic lookup. The folder layout draws on [AtomisticSkills](https://github.com/learningmatter-mit/AtomisticSkills) and [AcademicForge](https://github.com/HughYau/AcademicForge).

## Representations (11)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[SMILES](skills/peptide-smiles/SKILL.md)|Normalize peptide SMILES and check encoded stereochemistry|Local script|Table 1, p.4|
|[SELFIES](skills/peptide-selfies/SKILL.md)|Convert peptide SMILES and SELFIES with a graph round trip|Local script|Table 1, p.4|
|[FASTA](skills/peptide-fasta/SKILL.md)|Validate natural peptide FASTA records and duplicate identifiers|Local script|Table 1, p.4|
|[PLN](skills/peptide-pln/SKILL.md)|Parse Protein Line Notation monomers, termini and ring annotations|Method|Table 1, p.4|
|[CHUCKLES](skills/peptide-chuckles/SKILL.md)|Check CHUCKLES fragment boundaries and reconstruct complete molecules|Method|Table 1, p.4|
|[HELM](skills/peptide-helm/SKILL.md)|Validate HELM polymers and convert a standard single peptide to SMILES|Local script|Table 1, p.4|
|[BILN](skills/peptide-biln/SKILL.md)|Convert BILN to HELM and back with BILN-converter|Upstream CLI|Table 1, p.4|
|[PICKAPEP](skills/peptide-pickapep/SKILL.md)|Review modified or cyclic peptide structures in PICKAPEP|Desktop or web UI|Table 1, p.5|
|[pyPept](skills/peptide-pypept/SKILL.md)|Build isomeric SMILES from BILN with pyPept|Local script|Table 1, p.5|
|[NextMove Sugar & Splice](skills/peptide-sugar-splice/SKILL.md)|Review licensed interconversion of HELM, PLN and atomic representations|Licensed platform|Table 1, p.5|
|[Cyclicpeptide](skills/peptide-cyclicpeptide/SKILL.md)|Read cyclic peptide monomers and extra connections|Local script|Table 1, p.6|

## Fingerprints and similarity (13)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[MAP4](skills/peptide-map4/SKILL.md)|Compare MAP4 MinHash signatures for peptide structures|Upstream CLI|Table 1, p.4|
|[MAP4C](skills/peptide-map4c/SKILL.md)|Compare stereoisomeric peptides with the chiral MAP fingerprint|Local script|Table 1, p.4|
|[MCFP](skills/peptide-mcfp/SKILL.md)|Audit monomer composition fingerprints against NORINE|Method|Table 1, p.4|
|[MSFP](skills/peptide-msfp/SKILL.md)|Check structural extensions to monomer fingerprints|Method|Table 1, p.4|
|[NP Fingerprint calculation](skills/peptide-np-fingerprints/SKILL.md)|Benchmark natural product fingerprints on the same peptide cohort|Upstream CLI|Table 1, pp.4–5|
|[Iktos PepTools](skills/peptide-iktos/SKILL.md)|Compare levels of peptide graph fingerprints from Iktos PepTools|Licensed platform|Table 1, p.7|
|[MACCS](skills/peptide-maccs/SKILL.md)|Compare peptide substructure keys with MACCS|Local script|Text, p.9|
|[PubChem Fingerprint](skills/peptide-pubchem-fp/SKILL.md)|Read the 881-bit PubChem structural fingerprint|Method|Text, p.9|
|[2DP](skills/peptide-2dp/SKILL.md)|Compare topological distances between pharmacophore features|Method|Text, p.9|
|[Atom Pair](skills/peptide-atom-pair/SKILL.md)|Compute atom-pair fingerprints for two peptide structures|Local script|Text, p.9|
|[ECFP / Morgan](skills/peptide-ecfp/SKILL.md)|Compare chiral Morgan fingerprints of two peptides|Local script|Text, pp.9–10|
|[MHFP (review spelling MHPF)](skills/peptide-mhfp/SKILL.md)|Compare MinHash molecular fingerprints|Method|Text, p.9|
|[MXFP](skills/peptide-mxfp/SKILL.md)|Interpret macromolecule extended atom-pair fingerprint distances|Method|Text, p.14|

## Machine learning and evaluation (13)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[AntiBP2](skills/peptide-antibp2/SKILL.md)|Audit published AntiBP2 SVM classification results|Results audit|Table 1, p.4|
|[Random Forest](skills/peptide-avp-rf/SKILL.md)|Review antiviral peptide random forest benchmarks|Results audit|Table 1, p.4|
|[XGBoost](skills/peptide-ahp-xgb/SKILL.md)|Review food-derived antihypertensive peptide XGBoost evaluation|Method|Table 1, p.4|
|[k-NN](skills/peptide-dengue-knn/SKILL.md)|Audit the published dengue peptide k-NN and random forest comparison|Results audit|Table 1, p.4|
|[Naïve Bayes](skills/peptide-tox-nb/SKILL.md)|Review naive Bayes peptide toxicity evaluations|Results audit|Table 1, p.4|
|[Long Short-Term Memory](skills/peptide-lstm/SKILL.md)|Distinguish the antibacterial and antihypertensive LSTM benchmarks|Results audit|Table 1, p.4|
|[K-means clustering](skills/peptide-kmeans/SKILL.md)|Cluster peptide descriptors and identify observed representatives|Local script|Table 1, p.4|
|[t-SNE dimensionality reduction](skills/peptide-tsne/SKILL.md)|Visualize peptide descriptor neighborhoods with t-SNE|Local script|Table 1, p.4|
|[UniDL4BioPep](skills/peptide-unidl4biopep/SKILL.md)|Align ESM-2 features with UniDL4BioPep CNN input|Model|Table 1, p.5|
|[AutoPeptideML](skills/peptide-autopeptideml/SKILL.md)|Audit custom peptide classification with AutoPeptideML|Upstream workflow|Table 1, p.5|
|[Pu-Peptides](skills/peptide-pu-peptides/SKILL.md)|Evaluate positive-unlabeled peptide classification|Method|Table 1, p.5|
|[PepCNN / Pep-CNN](skills/peptide-pepcnn/SKILL.md)|Resolve the PepCNN repository and Pep-CNN paper mismatch|Results audit|Table 1, p.5|
|[PCA](skills/peptide-pca/SKILL.md)|Reduce peptide descriptors to two principal components|Local script|Text, p.12|

## Properties and developability (14)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[BBPpred](skills/peptide-bbppred/SKILL.md)|Interpret blood-brain barrier peptide classifications|Web service|Table 1, p.4|
|[RDKit](skills/peptide-rdkit/SKILL.md)|Compute formula, exact mass, average mass, TPSA and hydrogen bond counts|Local script|Table 1, p.5|
|[PepFuNN](skills/peptide-pepfunn/SKILL.md)|Compute natural peptide charge and empirical PepFuNN rule counts|Local script|Table 1, p.5|
|[StaPep](skills/peptide-stapep/SKILL.md)|Check stapled peptide topology for StaPep permeability analysis|Upstream workflow|Table 1, p.5|
|[PeptideCLM](skills/peptide-peptideclm/SKILL.md)|Check cyclic peptide permeability predictions with PeptideCLM|Model|Table 1, p.5|
|[PepMNet](skills/peptide-pepmnet/SKILL.md)|Review PepMNet chromatographic retention predictions|Model|Table 1, p.5|
|[MahLooL](skills/peptide-mahlool/SKILL.md)|Read short-peptide solubility scores from MahLooL|Web service|Table 1, p.6|
|[HAPPENN](skills/peptide-happenn/SKILL.md)|Interpret HAPPENN hemolysis scores|Web service|Table 1, p.6|
|[PeptideBERT](skills/peptide-peptidebert/SKILL.md)|Review hemolysis, solubility or nonfouling scores from PeptideBERT|Model|Table 1, p.6|
|[CamSol / CamSol-PTM](skills/peptide-camsol/SKILL.md)|Compare CamSol solubility profiles across pH or modifications|Web service|Table 1, p.6|
|[Pep-Calc.com](skills/peptide-pep-calc/SKILL.md)|Assign mass spectrum peaks for peptides and peptoids|Web service|Table 1, p.6|
|[pIChemiSt](skills/peptide-pichemist/SKILL.md)|Estimate the isoelectric point of a peptide from ionizable groups|Upstream CLI|Table 1, p.6|
|[PepSySco](skills/peptide-pepsysco/SKILL.md)|Interpret peptide synthesis success predictions|Web service|Table 1, p.6|
|[ToxinPred 3.0](skills/peptide-toxinpred3/SKILL.md)|Review ToxinPred 3.0 toxicity labels and coverage|Upstream CLI|Table 1, p.6|

## Design output analysis (15)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[Variational Autoencoder](skills/peptide-vae/SKILL.md)|Audit peptide variational autoencoder output tables|Results audit|Table 1, p.4|
|[ProT-Diff](skills/peptide-prot-diff/SKILL.md)|Audit ProT-Diff stage counts and provenance|Results audit|Table 1, p.4|
|[GANDALF](skills/peptide-gandalf/SKILL.md)|Review GANDALF cancer-targeting peptide generation records|Results audit|Table 1, p.6|
|[PandoraGAN](skills/peptide-pandoragan/SKILL.md)|Measure diversity in existing PandoraGAN outputs|Results audit|Table 1, p.6|
|[PepDiffusion](skills/peptide-pepdiffusion/SKILL.md)|Trace PepDiffusion latent records through decoding|Results audit|Table 1, p.6|
|[Goal directed sequence optimization / MomdTDSRL](skills/peptide-momdtdsrl/SKILL.md)|Audit reward histories in goal-directed peptide sequence optimization|Results audit|Table 1, p.6|
|[PDGA](skills/peptide-pdga/SKILL.md)|Review topology and distance in peptide genetic algorithm results|Upstream workflow|Table 1, p.6|
|[LSTM_Pep](skills/peptide-lstm-pep/SKILL.md)|Trace LSTM_Pep iterations and sample identities|Results audit|Table 1, p.6|
|[Peptide-GPT](skills/peptide-peptide-gpt/SKILL.md)|Audit conditional labels on Peptide-GPT outputs|Results audit|Table 1, p.6|
|[HELM-GPT](skills/peptide-helm-gpt/SKILL.md)|Check HELM-GPT outputs for complete notation and score coverage|Results audit|Table 1, p.6|
|[PepINVENT](skills/peptide-pepinvent/SKILL.md)|Check fixed fragments and closures in PepINVENT completions|Upstream workflow|Table 1, p.7|
|[PepTune](skills/peptide-peptune/SKILL.md)|Check multi-objective results from PepTune|Results audit|Table 1, p.7|
|[Menten Platform](skills/peptide-menten/SKILL.md)|Inspect macrocycle design exports from Menten Platform|Licensed platform|Table 1, p.7|
|[ProteinStudio (ProteinQure)](skills/peptide-proteinstudio/SKILL.md)|Review simulations of noncanonical peptides in ProteinStudio|Licensed platform|Table 1, p.7|
|[REINVENT](skills/peptide-reinvent/SKILL.md)|Trace differences between REINVENT and PepINVENT runs|Results audit|Text, p.14|

## Features and embeddings (10)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[ProFET](skills/peptide-profet/SKILL.md)|Check sequence-derived ProFET features for short peptides|Upstream workflow|Table 1, p.5|
|[PyFeat](skills/peptide-pyfeat/SKILL.md)|Extract protein features from FASTA with PyFeat|Upstream CLI|Table 1, p.5|
|[PDAUG](skills/peptide-pdaug/SKILL.md)|Review peptide descriptor workflows in Galaxy PDAUG|Desktop or web UI|Table 1, p.5|
|[PepLand](skills/peptide-pepland/SKILL.md)|Extract heterogeneous graph embeddings for noncanonical peptides|Model|Table 1, p.5|
|[ESM / ESM-2](skills/peptide-esm/SKILL.md)|Extract residue-level ESM or ESM-2 features|Model|Text, p.11|
|[ProtBERT](skills/peptide-protbert/SKILL.md)|Prepare ProtBERT inputs and check residue embeddings|Model|Text, p.11|
|[ProtT5 / Prot-T5-XL](skills/peptide-prott5/SKILL.md)|Extract ProtT5 encoder representations|Model|Text, p.11|
|[MoLFormer](skills/peptide-molformer/SKILL.md)|Inspect MoLFormer representations of peptide SMILES|Model|Text, p.11|
|[ChemBERTa](skills/peptide-chemberta/SKILL.md)|Check ChemBERTa tokenization and peptide coverage|Model|Text, p.11|
|[FEGS](skills/peptide-fegs/SKILL.md)|Check FEGS numerical features from protein or peptide sequences|Method|Text, p.10|

## Alignment and structure-activity relationships (7)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[PepSeA](skills/peptide-pepsea/SKILL.md)|Align modified HELM peptides with PepSeA|Upstream workflow|Table 1, p.6|
|[Lead Discovery Premium](skills/peptide-lead-discovery/SKILL.md)|Link peptide sequences and chemical structures in Lead Discovery Premium|Licensed platform|Table 1, p.6|
|[LiveDesign](skills/peptide-livedesign/SKILL.md)|Compare macrocycles in LiveDesign|Licensed platform|Table 1, p.6|
|[Datagrok](skills/peptide-datagrok/SKILL.md)|Link alignment positions to activity in Datagrok|Licensed platform|Table 1, p.6|
|[BLAST](skills/peptide-blast/SKILL.md)|Find local alignments for short peptide queries|Upstream CLI|Text, p.11|
|[Needleman–Wunsch / Levenshtein](skills/peptide-alignment/SKILL.md)|Compute a global alignment and Levenshtein edit distance|Local script|Text, p.11|
|[Profile HMM](skills/peptide-hmm/SKILL.md)|Build a profile hidden Markov model from a peptide alignment|Upstream CLI|Text, p.11|

## Reference datasets (3)

|Skill|Use it to|Access|Review|
|---|---|---|---|
|[NORINE](skills/peptide-norine/SKILL.md)|Look up nonribosomal peptides in NORINE|Database|Text, p.10|
|[UniRef](skills/peptide-uniref/SKILL.md)|Check UniRef cluster membership and sequence provenance|Database|Text, p.11|
|[BFD](skills/peptide-bfd/SKILL.md)|Review BFD protein pretraining data provenance|Database|Text, p.11|

## License

The [MIT license](LICENSE) covers original LLM4Bio guides, scripts, taxonomy and original catalog contributions. Keep its copyright and permission notice when redistributing copies or substantial portions.

Third-party authors retain their rights. Their files, descriptions and adaptations follow the relevant upstream terms. Preserve the applicable license texts, notices and attribution. NVIDIA documentation, software and imported helpers have distinct terms. Some entries have non-commercial or proprietary terms, and others have no explicit grant. A listing gives the source and conveys no additional rights. Software packages, datasets, model weights, trademarks and hosted APIs can have separate licenses, fees or account requirements.

See the [source register and redistribution notes](THIRD_PARTY_NOTICES.md) for pinned revisions, exceptions and the material included from each project.
