# BioSkills

**English** · [简体中文](README.zh-CN.md) · [Search all entries](https://llm4bio.github.io/skills/?group=all) · [Peptide guide](PEPTIDES.md) · [Sources and licenses](THIRD_PARTY_NOTICES.md)

**1,398 research entries** across 16 areas of bioinformatics, protein science and drug discovery, plus **501 general tools**. Browse all 1,899 entries below by task.

[GitHub star rankings by area](https://llm4bio.github.io/skills/?group=all&rank=stars) · [Protein design](https://llm4bio.github.io/skills/?group=design&rank=stars) · [Binder design](https://llm4bio.github.io/skills/?tag=bind&rank=stars) · [Peptide chemistry](https://llm4bio.github.io/skills/?group=peptides&rank=stars)

Choose an area or task to rank the original tool repositories by GitHub stars. Each repository appears once per view. Expand its entry count to see the related guides. [Data and update script](https://github.com/llm4bio/llm4bio.github.io#github-star-rankings)

Open a name to read the guide. This repository contains **1,421 `SKILL.md` files** and 17 workflow or method documents. **↗** marks 461 index entries with a link to the upstream file, provider or source notes.

## Find a protein skill

| Structure and sequence | All matches | Design | All matches |
| --- | ---: | --- | ---: |
| [Structure prediction](#task-fold) | [34](https://llm4bio.github.io/skills/?tag=fold) | [Antibody design](#task-ab) | [16](https://llm4bio.github.io/skills/?tag=ab) |
| [Complex prediction](#task-cofold) | [21](https://llm4bio.github.io/skills/?tag=cofold) | [Peptide design](#task-pep) | [32](https://llm4bio.github.io/skills/?tag=pep) |
| [Structure similarity search](#task-search) | [5](https://llm4bio.github.io/skills/?tag=search) | [Enzyme design](#task-enz) | [10](https://llm4bio.github.io/skills/?tag=enz) |
| [Multiple alignment (MSA)](#task-msa) | [16](https://llm4bio.github.io/skills/?tag=msa) | [Binder design](#task-bind) | [55](https://llm4bio.github.io/skills/?tag=bind) |

Task names jump to the tables below. Counts open the searchable directory with related uses included. For example, peptide design also finds tools for interpreting design outputs.

## Browse by area

[Structural biology](#area-structure) (121) · [Protein design](#area-design) (93) · [Protein sequences](#area-proteins) (61) · [Peptide chemistry](#area-peptides) (86)

[Sequencing & genomes](#area-genomics) (69) · [Genetics & evolution](#area-genetics) (69) · [RNA & epigenomics](#area-transcriptomics) (57) · [Single cell & spatial](#area-cells) (29)

[Proteomics & metabolites](#area-omics) (30) · [Microbiology & ecology](#area-ecology) (16) · [Systems biology](#area-systems) (55) · [Drug discovery](#area-discovery) (244)

[Simulation & chemistry](#area-chemistry) (111) · [Clinical research](#area-clinical) (76) · [Imaging & neuroscience](#area-imaging) (19) · [Research methods](#area-methods) (262)

[General tools](#area-tools) (501) · [How to use a skill](#using-a-skill) · [License](#license) · [Directory data](directory.json)

Each record appears once under a primary task. Expand a task to see the names, functions, sources and licenses. Entries with the same name can have different publishers or software contexts.

<a name="area-structure"></a>

## Structural biology

<a name="task-fold"></a>

<details open>
<summary><strong>Structure prediction</strong> (12)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[alphafold](third_party/adaptyvbio/protein-design-skills/skills/alphafold/SKILL.md)|Predict protein structures and complexes using AlphaFold and review model confidence.|Proteinbase|MIT|
|[colabfold-alternative](third_party/devxia/pie-protein-design-skills/skills/colabfold-alternative/SKILL.md)|Compare predicted folds of candidate sequences with ColabFold.|PIE Protein Design|MIT|
|[esmfold-validation](third_party/devxia/pie-protein-design-skills/skills/esmfold-validation/SKILL.md)|Examine single-sequence structure predictions with ESMFold.|PIE Protein Design|MIT|
|[esmfold2](third_party/Mistletoe-git/protein-binder-design-skills/skills/esmfold2/SKILL.md)|Review ESMFold2 coordinates and confidence for a receptor and known partner.|Protein Binder Design|MIT|
|[modeller-predict](third_party/matsunagalab/mdclaw/skills/modeller-predict/SKILL.md)|Build comparative protein models from templates with MODELLER.|MDClaw|MIT|
|[molclaw-esmfold](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-esmfold/SKILL.md)|Predict a protein structure from one sequence with ESMFold.|MolClaw|MIT|
|[omegafold-validation](third_party/devxia/pie-protein-design-skills/skills/omegafold-validation/SKILL.md)|Check the consistency of protein folds predicted by OmegaFold.|PIE Protein Design|MIT|
|[openfold-validation](third_party/devxia/pie-protein-design-skills/skills/openfold-validation/SKILL.md)|Use OpenFold3 to compare protein models with independent predictions.|PIE Protein Design|MIT|
|[openfold2-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/openfold2-nim/SKILL.md)|Predict a protein monomer structure and inspect per-residue confidence with OpenFold2.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[protein_structure_pipeline](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_structure_pipeline/SKILL.md) ↗|Review protein structure predictions and model quality.|VenusFactory2|VenusFactory NC|
|[structure-validation](third_party/devxia/pie-protein-design-skills/skills/structure-validation/SKILL.md)|Assess agreement between a designed structure and a predicted fold.|PIE Protein Design|MIT|
|[tooluniverse-protein-structure-prediction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-structure-prediction/SKILL.md)|Compare sequence-based structure predictions with experimental models and variant annotations.|ToolUniverse|Apache-2.0|

</details>

<a name="task-cofold"></a>

<details>
<summary><strong>Complex prediction</strong> (16)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[boltz](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/boltz/SKILL.md)|Predict protein, nucleic acid and ligand complexes and inspect confidence and affinity scores.|K-Dense · Drug Discovery|MIT|
|[boltz-predict](third_party/matsunagalab/mdclaw/skills/boltz-predict/SKILL.md)|Model monomers, multimers or ligand-bound structures for molecular simulation.|MDClaw|MIT|
|[boltz-structure-and-binding](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-structure-and-binding/SKILL.md)|Review complex structures, binding poses and confidence estimates in Boltz.|Boltz API CLI|MIT|
|[boltz-validation](third_party/devxia/pie-protein-design-skills/skills/boltz-validation/SKILL.md)|Check predicted folds of candidate sequences with Boltz-1.|PIE Protein Design|MIT|
|[boltz2-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/boltz2-nim/SKILL.md)|Predict biomolecular complexes and estimate protein–ligand binding affinity with NVIDIA Boltz-2 NIM.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[boltz2-validation](third_party/devxia/pie-protein-design-skills/skills/boltz2-validation/SKILL.md)|Assess predicted complex structures and ligand poses with Boltz-2.|PIE Protein Design|MIT|
|[chai](third_party/adaptyvbio/protein-design-skills/skills/chai/SKILL.md)|Structure prediction using Chai-1, a foundation model for molecular structure.|Proteinbase|MIT|
|[chai1-validation](third_party/devxia/pie-protein-design-skills/skills/chai1-validation/SKILL.md)|Compare protein and complex structures predicted by Chai-1.|PIE Protein Design|MIT|
|[molclaw-chai1-predict](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-chai1-predict/SKILL.md)|Predict biomolecular structures with Chai-1.|MolClaw|MIT|
|[opendde](third_party/Mistletoe-git/protein-binder-design-skills/skills/opendde/SKILL.md)|Check OpenDDE cofolding inputs and outputs for a receptor and known partner.|Protein Binder Design|MIT|
|[openfold3-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/openfold3-nim/SKILL.md)|Predict structures of protein, nucleic acid and ligand complexes with OpenFold3 NIM.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[proteinbase-boltz](third_party/adaptyvbio/protein-design-skills/skills/boltz/SKILL.md)|Predict biomolecular structures and complexes with Boltz-1 or Boltz-2.|Proteinbase|MIT|
|[protenix](third_party/adaptyvbio/protein-design-skills/skills/protenix/SKILL.md)|Structure prediction with Protenix, an open AlphaFold3 reproduction.|Proteinbase|MIT|
|[protenix-validation](third_party/devxia/pie-protein-design-skills/skills/protenix-validation/SKILL.md)|Compare predicted sequence folds and complex conformations with Protenix.|PIE Protein Design|MIT|
|[rosettafold-all-atom](third_party/devxia/pie-protein-design-skills/skills/rosettafold-all-atom/SKILL.md)|Predict structures of mixed biomolecular systems with RoseTTAFold All-Atom.|PIE Protein Design|MIT|
|[struct-predictor](third_party/ClawBio/ClawBio/skills/struct-predictor/SKILL.md)|Protein structure prediction with Boltz-2 (default) or OpenFold3.|ClawBio|MIT|

</details>

<a name="task-search"></a>

<details>
<summary><strong>Structure similarity search</strong> (5)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[foldseek](third_party/Mistletoe-git/protein-binder-design-skills/skills/foldseek/SKILL.md)|Search a local Foldseek database for structures similar to a reference receptor.|Protein Binder Design|MIT|
|[foldseek](third_party/adaptyvbio/protein-design-skills/skills/foldseek/SKILL.md)|Structure similarity search with Foldseek.|Proteinbase|MIT|
|[foldseek-structural-search](third_party/google-deepmind/science-skills/skills/foldseek_structural_search/SKILL.md)|Search PDB, AlphaFold DB or CATH for proteins with similar 3D structures.|DeepMind Science|Apache-2.0|
|[foldseek_structural_similarity](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/foldseek_structural_similarity/SKILL.md) ↗|Find structural neighbors by comparing a query fold with the PDB.|VenusFactory2|VenusFactory NC|
|[pdb](third_party/adaptyvbio/protein-design-skills/skills/pdb/SKILL.md)|Fetch and analyze protein structures from RCSB PDB.|Proteinbase|MIT|

</details>

<details>
<summary><strong>Structure databases</strong> (12)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[alphafold-database-fetch-and-analyze](third_party/google-deepmind/science-skills/skills/alphafold_database_fetch_and_analyze/SKILL.md)|Retrieve and analyze AlphaFold predicted structures for a protein.|DeepMind Science|Apache-2.0|
|[alphafold-db](third_party/ssinder/bioinformatics-agent-skills/skills/alphafold-db/SKILL.md)|Retrieve predicted structures and confidence scores by UniProt accession.|Bioinformatics Agent|MIT|
|[alphafold-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/alphafold-skill/SKILL.md) ↗|Find structure models and annotations in alphafold.|Life Sciences Research|Unspecified|
|[alphafold-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/alphafold-skill/SKILL.md) ↗|Find structure models and annotations in alphafold.|Life Sciences Databases|Provider terms|
|[alphafold_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/alphafold_database/SKILL.md) ↗|Retrieve predicted protein structures and residue confidence from AlphaFold DB.|VenusFactory2|VenusFactory NC|
|[molclaw-protein-structure-retrieve](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-structure-retrieve/SKILL.md)|Retrieve experimental or predicted coordinates by identifier.|MolClaw|MIT|
|[pdb-database](third_party/google-deepmind/science-skills/skills/pdb_database/SKILL.md)|Use when you want to search for or download experimentally-determined 3D structures for biomolecules (proteins, nucleic acids, bound ligands).|DeepMind Science|Apache-2.0|
|[rcsb-pdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rcsb-pdb-skill/SKILL.md) ↗|Find structure models and annotations in rcsb-pdb.|Life Sciences Research|Unspecified|
|[rcsb-pdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rcsb-pdb-skill/SKILL.md) ↗|Find structure models and annotations in rcsb-pdb.|Life Sciences Databases|Provider terms|
|[rcsb_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/rcsb_database/SKILL.md) ↗|Use rcsb database to explore structure models and annotations.|VenusFactory2|VenusFactory NC|
|[tooluniverse-protein-structure-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-structure-retrieval/SKILL.md)|Protein structure retrieval from RCSB PDB, PDBe, AlphaFold, SWISS-MODEL, 3D-Beacons (cross-provider structure aggregator), and PDB-REDO (re-refined X-ray structures), with disambiguation, quality assessment (resolution, R-factor, pLDDT, coverage), and metadata.|ToolUniverse|Apache-2.0|
|[tooluniverse-structural-proteomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-structural-proteomics/SKILL.md)|Structural biology plus proteomics integration for drug target validation.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Structure preparation</strong> (15)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[alphafold](third_party/Mistletoe-git/protein-binder-design-skills/skills/alphafold/SKILL.md)|Check reference complex inputs and AlphaFold 3 confidence scores.|Protein Binder Design|MIT|
|[boltz](third_party/Mistletoe-git/protein-binder-design-skills/skills/boltz/SKILL.md)|Prepare an annotated reference complex in Boltz YAML format.|Protein Binder Design|MIT|
|[chai](third_party/Mistletoe-git/protein-binder-design-skills/skills/chai/SKILL.md)|Prepare typed FASTA entities for Chai and map prediction chains back to the crystallographic pair.|Protein Binder Design|MIT|
|[molclaw-extract-chains](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-extract-chains/SKILL.md)|Extract selected chains from a structure.|MolClaw|MIT|
|[molclaw-fix-pdb](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-fix-pdb/SKILL.md)|Check and repair PDB coordinate files.|MolClaw|MIT|
|[molclaw-pack-sidechains](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-pack-sidechains/SKILL.md)|Model residue side-chain conformations on a backbone.|MolClaw|MIT|
|[molclaw-pdbfixer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-pdbfixer/SKILL.md)|Repair a protein PDB or mmCIF structure with PDBFixer and write a repaired PDB.|MolClaw|MIT|
|[molclaw-pulchura-rebuild](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-pulchura-rebuild/SKILL.md)|Reconstruct atomic models from reduced protein coordinates.|MolClaw|MIT|
|[molclaw-residue-mapper](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-residue-mapper/SKILL.md)|Map residue numbers between structures and sequences.|MolClaw|MIT|
|[molclaw-target-protein-preparation](third_party/InternScience/MolClaw/skills/L2_workflows/01-target-protein-preparation.md) · Workflow|Obtain and prepare a clean protein structure from any input form (PDB ID, gene name, UniProt ID, amino acid sequence, FASTA file, or PDB file) for downstream computation.|MolClaw|MIT|
|[pdb](third_party/Mistletoe-git/protein-binder-design-skills/skills/pdb/SKILL.md)|Map chain and residue numbering between PDB coordinates and a reference sequence.|Protein Binder Design|MIT|
|[protein-structure](third_party/ssinder/bioinformatics-agent-skills/skills/protein-structure/SKILL.md)|Analyze secondary structure, radius of gyration and residue annotations.|Bioinformatics Agent|MIT|
|[protenix](third_party/Mistletoe-git/protein-binder-design-skills/skills/protenix/SKILL.md)|Check protein and peptide chain order in Protenix input files.|Protein Binder Design|MIT|
|[structure-preprocessing](third_party/devxia/pie-protein-design-skills/skills/structure-preprocessing/SKILL.md)|PDB structure preprocessing with PDBFixer (Stage 0)|PIE Protein Design|MIT|
|[structure_file_prep](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/structure_file_prep/SKILL.md) ↗|Prepare molecular structure files for analysis.|VenusFactory2|VenusFactory NC|

</details>

<details>
<summary><strong>Model quality &amp; confidence</strong> (26)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bindcraft](third_party/Mistletoe-git/protein-binder-design-skills/skills/bindcraft/SKILL.md)|Trace the provenance of a BindCraft design and its structural predictions.|Protein Binder Design|MIT|
|[binder-gauntlet](third_party/Mistletoe-git/protein-binder-design-skills/skills/binder-gauntlet/SKILL.md)|Review existing protein binder predictions and controls, identify evidence reused in selection, inspect sequence developability and assemble an auditable dossier.|Protein Binder Design|MIT|
|[boltz-protein-screen](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-protein-screen/SKILL.md)|Screen existing protein binders with Boltz.|Boltz API CLI|MIT|
|[boltzgen](third_party/Mistletoe-git/protein-binder-design-skills/skills/boltzgen/SKILL.md)|Match BoltzGen coordinates with sequences and confidence files.|Protein Binder Design|MIT|
|[cross-validation](third_party/devxia/pie-protein-design-skills/skills/cross-validation/SKILL.md)|Multi-validator cross-validation pipeline — use Boltz-1, Chai-1, OmegaFold, and ESMFold together for robust design ranking|PIE Protein Design|MIT|
|[de-novo-binder-scoring](third_party/Mistletoe-git/protein-binder-design-skills/skills/de-novo-binder-scoring/SKILL.md)|Measure interchain prediction confidence and reference-pose agreement for an existing protein complex, then join matched score tables by case and sample.|Protein Binder Design|MIT|
|[fast-screening](third_party/devxia/pie-protein-design-skills/skills/fast-screening/SKILL.md)|Fast protein design screening pipeline using lightweight tools (no MSA, single-sequence prediction)|PIE Protein Design|MIT|
|[filtering-ranking](third_party/devxia/pie-protein-design-skills/skills/filtering-ranking/SKILL.md)|Filter and rank protein designs by AlphaFold3 metrics (Stage 4)|PIE Protein Design|MIT|
|[germinal](third_party/Mistletoe-git/protein-binder-design-skills/skills/germinal/SKILL.md)|Review the chain assignments and residue numbering of antibody-format Germinal outputs.|Protein Binder Design|MIT|
|[ipsae](third_party/Mistletoe-git/protein-binder-design-skills/skills/ipsae/SKILL.md)|Interpret inter-chain confidence for an explicitly ordered receptor and partner.|Protein Binder Design|MIT|
|[ipsae](third_party/adaptyvbio/protein-design-skills/skills/ipsae/SKILL.md)|Binder design ranking using ipSAE (interprotein Score from Aligned Errors).|Proteinbase|MIT|
|[ligandmpnn](third_party/Mistletoe-git/protein-binder-design-skills/skills/ligandmpnn/SKILL.md)|Relate a saved LigandMPNN sequence file to the chemical context of its source coordinates.|Protein Binder Design|MIT|
|[molclaw-post-docking-evaluation](third_party/InternScience/MolClaw/skills/L2_workflows/08-post-docking-evaluation.md) · Workflow|Deep evaluation of existing docking results: EquiScore rescoring, interaction-visualizer analysis (primary), ProLIF batch fingerprint analysis (supplement), multi-method consensus ranking, and preliminary SAR analysis.|MolClaw|MIT|
|[molclaw-protein-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-metrics/SKILL.md)|Evaluate protein structure quality and design metrics.|MolClaw|MIT|
|[mosaic](third_party/Mistletoe-git/protein-binder-design-skills/skills/mosaic/SKILL.md)|Read a completed Mosaic objective trace alongside independent evidence.|Protein Binder Design|MIT|
|[posebusters](skills/posebusters/SKILL.md)|Check ligand and cyclic peptide bond geometry, clashes and protein overlap with PoseBusters across poses or movie frames.|LLM4Bio|MIT|
|[protein-design-workflow](third_party/Mistletoe-git/protein-binder-design-skills/skills/protein-design-workflow/SKILL.md)|Review a pocket through target preparation, sequence inspection, model-confidence evaluation and results reporting.|Protein Binder Design|MIT|
|[protein-qc](third_party/Mistletoe-git/protein-binder-design-skills/skills/protein-qc/SKILL.md)|Inspect sequence properties, interface confidence and structural agreement as separate quantities.|Protein Binder Design|MIT|
|[protein-qc](third_party/adaptyvbio/protein-design-skills/skills/protein-qc/SKILL.md)|Quality control metrics and filtering thresholds for protein design.|Proteinbase|MIT|
|[protein-structure-analysis](third_party/awslabs/hcls-agent-skills/skills/protein-structure-analysis/SKILL.md)|Pipeline skill for protein structure analysis covering PDB/mmCIF parsing, RMSD superposition, Ramachandran/dihedral analysis, binding pocket detection, contact maps, B-factor flexibility, DSSP secondary structure, and format conversion.|AWS HCLS|MIT-0|
|[proteinmpnn](third_party/Mistletoe-git/protein-binder-design-skills/skills/proteinmpnn/SKILL.md)|Check exported FASTA sequences, chain separators and score headers.|Protein Binder Design|MIT|
|[quality-check](third_party/devxia/pie-protein-design-skills/skills/quality-check/SKILL.md)|Interpret AlphaFold3 quality metrics and make design decisions|PIE Protein Design|MIT|
|[rfdiffusion](third_party/Mistletoe-git/protein-binder-design-skills/skills/rfdiffusion/SKILL.md)|Compare existing RFdiffusion backbones with a reference structure.|Protein Binder Design|MIT|
|[rfdiffusion3](third_party/Mistletoe-git/protein-binder-design-skills/skills/rfdiffusion3/SKILL.md)|Use the native Foundry RFdiffusion3 input for the 1RSU Strep-tag II pose example, inspect its constraints, and archive native coordinate/metadata pairs with residue mappings and seed provenance.|Protein Binder Design|MIT|
|[score-first-screening](third_party/devxia/pie-protein-design-skills/skills/score-first-screening/SKILL.md)|ProteinMPNN score-only pre-screening pipeline — score existing sequences before expensive validation|PIE Protein Design|MIT|
|[solublempnn](third_party/Mistletoe-git/protein-binder-design-skills/skills/solublempnn/SKILL.md)|Review sequence output produced with a soluble-protein checkpoint.|Protein Binder Design|MIT|

</details>

<details>
<summary><strong>Pockets &amp; interfaces</strong> (16)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[binder-hotspot-selection](third_party/Mistletoe-git/protein-binder-design-skills/skills/binder-hotspot-selection/SKILL.md)|Assess a proposed binder epitope and target hotspots using the biological assembly, local surface chemistry, published recognition evidence and measured contacts.|Protein Binder Design|MIT|
|[binding-site-analysis](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/binding-site-analysis/SKILL.md)|Decide whether a protein has a pocket worth targeting, and where it is, before committing to a docking or design campaign.|K-Dense · Drug Discovery|MIT|
|[molclaw-fpocket](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-fpocket/SKILL.md)|Find potential ligand-binding pockets on a structure.|MolClaw|MIT|
|[molclaw-fpocket-toolkit-base](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-fpocket-toolkit-base/SKILL.md)|Detect binding pockets with detect_pockets_fpocket and return parsed pocket descriptors and run artifacts.|MolClaw|MIT|
|[molclaw-interaction-visualizer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-interaction-visualizer/SKILL.md)|Annotate protein–ligand contacts on molecular diagrams.|MolClaw|MIT|
|[molclaw-p2rank](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-p2rank/SKILL.md)|Identify potential small-molecule binding sites with P2Rank.|MolClaw|MIT|
|[molclaw-prolif-docking](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-docking/SKILL.md)|ProLIF docking-pose analysis skill for batch interaction fingerprints and interaction count summaries.|MolClaw|MIT|
|[molclaw-prolif-md](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-md/SKILL.md)|ProLIF MD trajectory analysis skill for protein-ligand interaction fingerprints with frame slicing and residue controls.|MolClaw|MIT|
|[molclaw-prolif-pdb](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-pdb/SKILL.md)|ProLIF static complex analysis skill for a single protein-ligand structure.|MolClaw|MIT|
|[molclaw-prolif-protein-protein](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-protein-protein/SKILL.md)|ProLIF protein-protein trajectory analysis skill for interface interaction fingerprints and stability profiling.|MolClaw|MIT|
|[molclaw-prolif-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-prolif-tool/SKILL.md)|Convert molecular contacts into interaction fingerprints with ProLIF.|MolClaw|MIT|
|[molclaw-protein-ligand-interactions](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-ligand-interactions/SKILL.md)|Analyze hydrogen bonds and hydrophobic contacts in a complex.|MolClaw|MIT|
|[pocketgen-ligand](third_party/devxia/pie-protein-design-skills/skills/pocketgen-ligand/SKILL.md)|Pocket-aware protein-ligand co-design with PocketGen — generate full-atom ligand-binding pockets conditioned on a small-molecule ligand and protein scaffold|PIE Protein Design|MIT|
|[protein-interactions](third_party/ssinder/bioinformatics-agent-skills/skills/protein-interactions/SKILL.md)|Identify contacts and compare protein interaction interfaces.|Bioinformatics Agent|MIT|
|[tooluniverse-gpcr-structural-pharmacology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gpcr-structural-pharmacology/SKILL.md)|GPCR receptor pharmacology — agonist/antagonist/inverse-agonist/biased-agonist classification, GPCRdb structural data, receptor-ligand binding analysis, antibody-target interface (SAbDab).|ToolUniverse|Apache-2.0|
|[tooluniverse-protein-interactions](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-interactions/SKILL.md)|Protein-protein interaction (PPI) network analysis — STRING (predicted + experimental), BioGRID (curated), SASBDB (small-angle scattering), Complex Portal (curated complex membership and stoichiometry, includes CORUM data).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Protein interactions</strong> (8)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[molclaw-hdock-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-hdock-tool/SKILL.md)|Inspect macromolecular docking poses and HDOCK scores.|MolClaw|MIT|
|[molclaw-protein-protein-mmpbsa](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-protein-mmpbsa/SKILL.md)|Execution-ready protein-protein MM/GB(PB)SA workflow with MCP-exposed tool names, strict file validation, and failure guards.|MolClaw|MIT|
|[protein-docking-hdock](third_party/ssinder/bioinformatics-agent-skills/skills/protein-docking-hdock/SKILL.md)|Compare protein complex poses predicted by HDOCK.|Bioinformatics Agent|MIT|
|[protein-docking-lightdock](third_party/ssinder/bioinformatics-agent-skills/skills/protein-docking-lightdock/SKILL.md)|Review protein docking results from LightDock.|Bioinformatics Agent|MIT|
|[string-database](third_party/google-deepmind/science-skills/skills/string_database/SKILL.md)|Query the STRING database for protein-protein interactions (PPIs), functional enrichment, and homology.|DeepMind Science|Apache-2.0|
|[string-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/string-skill/SKILL.md) ↗|Find protein interaction networks in string.|Life Sciences Research|Unspecified|
|[string-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/string-skill/SKILL.md) ↗|Find protein interaction networks in string.|Life Sciences Databases|Provider terms|
|[string_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/string_database/SKILL.md) ↗|Use string database to explore protein interaction networks.|VenusFactory2|VenusFactory NC|

</details>

<details>
<summary><strong>Cryo-EM &amp; experimental structures</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[relion](third_party/K-Dense-AI/scientific-agent-skills/skills/relion/SKILL.md)|Validates and executes RELION single-particle cryo-EM refinement and half-map postprocessing.|K-Dense AI|MIT|
|[tooluniverse-electron-microscopy](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-electron-microscopy/SKILL.md)|Search and analyze electron microscopy data — cryo-EM density maps (EMDB), fitted atomic models (PDB), raw micrograph datasets (EMPIAR), and cryo-electron tomography volumes (CryoET Data Portal).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Molecular visualization</strong> (9)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[molclaw-visualize-molecule](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-visualize-molecule/SKILL.md)|Draw a compound from its molecular representation.|MolClaw|MIT|
|[molclaw-visualize-protein](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-visualize-protein/SKILL.md)|Render a protein structure and selected residues.|MolClaw|MIT|
|[protein-figure-skill](https://github.com/WUWeifeng710/protein-figure-skill/blob/a5208c1a4c045b3e47ab084c5a97f0fa1386e341/SKILL.md) ↗|Prepare structural overlays, molecular surfaces and binding-site figures with PyMOL.|Protein Figure|Unspecified|
|[pymol](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/pymol/SKILL.md) ↗|Use pymol to explore molecular visualization.|VenusFactory2|VenusFactory NC|
|[pymol](third_party/google-deepmind/science-skills/skills/pymol/SKILL.md)|Visualize, analyze, and render protein and molecular structures using PyMOL.|DeepMind Science|Apache-2.0|
|[pymol-figure](third_party/ESRShbb/MedChemSkills/skills/pymol-figure/SKILL.md)|Create reproducible protein–ligand figures with PyMOL from PDB/mmCIF coordinates, or make scoped visual edits to existing PSE sessions.|MedChemSkills|MIT|
|[pymol-structure-visualization](third_party/ssinder/bioinformatics-agent-skills/skills/pymol-structure-visualization/SKILL.md)|Inspect interchain contacts and prepare structural views in PyMOL.|Bioinformatics Agent|MIT|
|[structure-viewer](https://molstar.org/) ↗|View, align and compare molecular structures in Mol\*.|Structure Viewer|Provider terms|
|[tooluniverse-structure-figure](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-structure-figure/SKILL.md)|Render publication-quality static molecular structure figures with PyMOL, ray-traced PNGs of proteins and complexes with cartoon/surface/stick representations, colouring by chain, secondary structure.|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=structure) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=structure&rank=stars)

<a name="area-design"></a>

## Protein design

<a name="task-ab"></a>

<details open>
<summary><strong>Antibody design</strong> (8)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[antibody-design](third_party/devxia/pie-protein-design-skills/skills/antibody-design/SKILL.md)|Explore design methods for antibody variable regions and complementarity-determining regions.|PIE Protein Design|MIT|
|[antibody-engineering](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/antibody-engineering/SKILL.md)|Number antibody residues, annotate CDRs and assess sequence developability.|K-Dense · Drug Discovery|MIT|
|[boltz-protein-design](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-protein-design/SKILL.md)|Review protein, antibody and peptide binder design tasks in Boltz.|Boltz API CLI|MIT|
|[boltzgen-binder-design](third_party/devxia/pie-protein-design-skills/skills/boltzgen-binder-design/SKILL.md)|Explore BoltzGen models of protein, peptide, antibody and nanobody binders.|PIE Protein Design|MIT|
|[framedipt-inpainting](third_party/devxia/pie-protein-design-skills/skills/framedipt-inpainting/SKILL.md)|Study local reconstruction of antibody loops and protein interfaces with FrameDiPT.|PIE Protein Design|MIT|
|[germinal](third_party/adaptyvbio/protein-design-skills/skills/germinal/SKILL.md)|De novo antibody and nanobody (VHH) design with Germinal.|Proteinbase|MIT|
|[igdiff-antibody](third_party/devxia/pie-protein-design-skills/skills/igdiff-antibody/SKILL.md)|Explore antibody frameworks and loop conformations with IgDiff.|PIE Protein Design|MIT|
|[tooluniverse-antibody-engineering](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-antibody-engineering/SKILL.md)|Therapeutic antibody engineering and optimization, lead-to-clinical-candidate.|ToolUniverse|Apache-2.0|

</details>

<a name="task-pep"></a>

<details>
<summary><strong>Peptide design</strong> (8)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bindcraft2](third_party/Mistletoe-git/protein-binder-design-skills/skills/bindcraft2/SKILL.md)|Inspect peptide models for the 1RSU reference pocket in BindCraft2.|Protein Binder Design|MIT|
|[diffpepbuilder-design](third_party/devxia/pie-protein-design-skills/skills/diffpepbuilder-design/SKILL.md)|Specialized peptide binder design with DiffPepBuilder (8-30aa peptides)|PIE Protein Design|MIT|
|[ml-peptide-generation](third_party/ssinder/bioinformatics-agent-skills/skills/ml-peptide-generation/SKILL.md)|Explore peptide candidates from PepMLM and compare model scores.|Bioinformatics Agent|MIT|
|[molclaw-peptide-protein-binder-design](third_party/InternScience/MolClaw/skills/L2_workflows/09-peptide-protein-binder-design.md) · Workflow|Evaluate supplied peptides and protein binders with the available public services.|MolClaw|MIT|
|[molclaw-peptide-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-peptide-sampling/SKILL.md)|Explore peptide candidates related to a reference.|MolClaw|MIT|
|[peptide-design](third_party/ssinder/bioinformatics-agent-skills/skills/peptide-design/SKILL.md)|Review peptide properties and classification scores.|Bioinformatics Agent|MIT|
|[rfd4-proteina](third_party/Mistletoe-git/protein-binder-design-skills/skills/rfd4-proteina/SKILL.md)|Compare a reference peptide conformation with RFD4-Proteina predictions.|Protein Binder Design|MIT|
|[rfpeptides-macrocycle](third_party/devxia/pie-protein-design-skills/skills/rfpeptides-macrocycle/SKILL.md)|Study macrocyclic peptide monomers and bound conformations with RFpeptides.|PIE Protein Design|MIT|

</details>

<a name="task-enz"></a>

<details>
<summary><strong>Enzyme design</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[enzyme-design](third_party/devxia/pie-protein-design-skills/skills/enzyme-design/SKILL.md)|Review enzyme active sites, substrate preferences and kinetic measurements.|PIE Protein Design|MIT|
|[tooluniverse-enzyme-design](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-enzyme-design/SKILL.md)|Compare active-site geometry and catalytic motifs across enzyme models.|ToolUniverse|Apache-2.0|

</details>

<a name="task-bind"></a>

<details>
<summary><strong>Binder design</strong> (21)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bindcraft](third_party/adaptyvbio/protein-design-skills/skills/bindcraft/SKILL.md)|Explore protein binder designs and compare predicted interface quality with BindCraft.|Proteinbase|MIT|
|[bindcraft-workflow](third_party/devxia/pie-protein-design-skills/skills/bindcraft-workflow/SKILL.md)|Review BindCraft inputs and results from candidate filtering.|PIE Protein Design|MIT|
|[binder-design](third_party/Mistletoe-git/protein-binder-design-skills/skills/binder-design/SKILL.md)|Match a binder design question to the evidence that could resolve it.|Protein Binder Design|MIT|
|[binder-design](third_party/adaptyvbio/protein-design-skills/skills/binder-design/SKILL.md)|Guidance for choosing the right protein binder design tool.|Proteinbase|MIT|
|[boltzdesign1-binder](third_party/devxia/pie-protein-design-skills/skills/boltzdesign1-binder/SKILL.md)|Compare all-atom models of binders at a target surface.|PIE Protein Design|MIT|
|[boltzgen](third_party/adaptyvbio/protein-design-skills/skills/boltzgen/SKILL.md)|Review all-atom binder designs for proteins, cyclic peptides and nanobodies with BoltzGen.|Proteinbase|MIT|
|[campaign-manager](third_party/Mistletoe-git/protein-binder-design-skills/skills/campaign-manager/SKILL.md)|Keep candidate, model run, assay and decision records joined through explicit identifiers.|Protein Binder Design|MIT|
|[campaign-manager](third_party/adaptyvbio/protein-design-skills/skills/campaign-manager/SKILL.md)|Track binder design projects, candidate records and evidence for decisions.|Proteinbase|MIT|
|[complexa-binder-design](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-binder-design/SKILL.md)|Review target structures, candidate binders and interface assessments in Proteina-Complexa.|NVIDIA BioNeMo|Mixed|
|[complexa-design](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-design/SKILL.md)|End-to-end Proteina-Complexa design pipeline driver.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-evaluate-pdbs](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-evaluate-pdbs/SKILL.md)|Standalone evaluation of an existing PDB directory with Proteina-Complexa.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-sweep](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-sweep/SKILL.md)|Compare model results across Proteina-Complexa settings.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-target](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-target/SKILL.md)|Manage and validate target structure records in Proteina-Complexa.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[mosaic](third_party/adaptyvbio/protein-design-skills/skills/mosaic/SKILL.md)|Multi-objective, gradient-based protein binder design with Mosaic.|Proteinbase|MIT|
|[nf-binder-design](third_party/devxia/pie-protein-design-skills/skills/nf-binder-design/SKILL.md)|Organize binder design jobs across Nextflow compute environments.|PIE Protein Design|MIT|
|[protein-binder-design](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/protein-binder-design/SKILL.md)|Review NVIDIA protein binder models, predicted complexes and interface assessments.|NVIDIA BioNeMo|Mixed|
|[protein-binder-design](third_party/Mistletoe-git/protein-binder-design-skills/SKILL.md)|Compare binding poses with experimental evidence in the 1RSU example.|Protein Binder Design|MIT|
|[protein-binder-design](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/protein-binder-design/SKILL.md)|Compare approaches to binder design and rank predicted complexes.|K-Dense · Drug Discovery|MIT|
|[proteina-complexa-binder](third_party/devxia/pie-protein-design-skills/skills/proteina-complexa-binder/SKILL.md)|Examine candidate binder structures from Proteina-Complexa.|PIE Protein Design|MIT|
|[rfdiffusion-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfdiffusion-nim/SKILL.md)|Run RFDiffusion protein backbone design via NVIDIA NIM.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[tooluniverse-protein-design-campaign](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-design-campaign/SKILL.md)|Track candidate comparisons and design decisions across multiple rounds.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>De novo backbones</strong> (28)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[chroma-backbone](third_party/devxia/pie-protein-design-skills/skills/chroma-backbone/SKILL.md)|Alternative backbone generation with Chroma — joint structure + sequence design|PIE Protein Design|MIT|
|[colabdesign-workflow](third_party/devxia/pie-protein-design-skills/skills/colabdesign-workflow/SKILL.md)|Alternative end-to-end protein design using ColabDesign — hallucination, inpainting, and fixed backbone design via Google Colab or local install|PIE Protein Design|MIT|
|[fadiff-multimotif](third_party/devxia/pie-protein-design-skills/skills/fadiff-multimotif/SKILL.md)|Guide for using FADiff, a floating anchor diffusion model for multi-motif protein backbone scaffolding|PIE Protein Design|MIT|
|[foldflow-backbone](third_party/devxia/pie-protein-design-skills/skills/foldflow-backbone/SKILL.md)|Flow matching protein backbone generation with FoldFlow — faster, simpler alternative to diffusion models|PIE Protein Design|MIT|
|[framediff-backbone](third_party/devxia/pie-protein-design-skills/skills/framediff-backbone/SKILL.md)|Guide for using FrameDiff, an SE(3) diffusion model for unconditional protein backbone generation and motif scaffolding|PIE Protein Design|MIT|
|[genie3-backbone](third_party/devxia/pie-protein-design-skills/skills/genie3-backbone/SKILL.md)|Model protein backbones and side-chain geometry with Genie 3.|PIE Protein Design|MIT|
|[la-proteina-backbone](third_party/devxia/pie-protein-design-skills/skills/la-proteina-backbone/SKILL.md)|Joint sequence-structure generation with La-Proteina — NVIDIA's partially latent flow matching model for simultaneous amino acid sequence and full atomistic structure design (up to 800 residues)|PIE Protein Design|MIT|
|[molclaw-chroma-toolkit](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-chroma-toolkit/SKILL.md)|Explore single-chain, multichain and symmetric protein backbones with Chroma.|MolClaw|MIT|
|[multiflow-codesign](third_party/devxia/pie-protein-design-skills/skills/multiflow-codesign/SKILL.md)|Joint sequence-structure co-design with MultiFlow — discrete + continuous flow matching for simultaneous protein sequence and backbone generation|PIE Protein Design|MIT|
|[protcomposer-workflow](third_party/devxia/pie-protein-design-skills/skills/protcomposer-workflow/SKILL.md)|Guide for using ProtComposer to generate protein structures from customizable 3D ellipsoid layouts via flow matching|PIE Protein Design|MIT|
|[protein-generator](third_party/devxia/pie-protein-design-skills/skills/protein-generator/SKILL.md)|Joint sequence + structure generation via RoseTTAFold sequence-space diffusion — motif scaffolding, multistate design, custom potentials|PIE Protein Design|MIT|
|[protpardelle-allatom](third_party/devxia/pie-protein-design-skills/skills/protpardelle-allatom/SKILL.md)|Guide for using Protpardelle-1c, an MIT-licensed all-atom protein generative model with motif scaffolding, binder generation, and multichain support|PIE Protein Design|MIT|
|[rfd4-proteina-annotated-cif](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-annotated-cif/SKILL.md)|Use when creating, inspecting, editing, or validating RFD4-Proteina annotated CIF inputs and conditioning with AtomWorks.|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-proteina-autoresearch](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-autoresearch/SKILL.md)|Use when iterating RFD4-Proteina design waves with explicit rewards, parameter sweeps, budgets, and promotion decisions.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfd4-proteina-campaign](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-campaign/SKILL.md)|Use when running RFD4-Proteina campaigns with provenance linking inputs, designs, oracle results, metrics, and passer criteria.|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-proteina-commitment-curves](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-commitment-curves/SKILL.md)|Use for RFD4-Proteina commitment timing, partial-diffusion sweeps, parent-child correlations, and metric distributions.|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-proteina-evaluate](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-evaluate/SKILL.md)|Use when scoring existing RFD4-Proteina designs, aggregating metrics, adding custom metrics, or clustering diversity.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfd4-proteina-generate](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-generate/SKILL.md)|Use when generating RFD4-Proteina designs from annotated inputs with task, sampling, batch, and inline-metric choices.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfd4-proteina-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-nim/SKILL.md)|Run RFD4-Proteina NIM for joint protein structure and sequence design, conditioned generation, and reward-guided search using the NVIDIA hosted API or a self-hosted NIM.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfd4-proteina-package](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-package/SKILL.md)|Use when packaging selected RFD4-Proteina designs, aligned refolds, measured metrics, and filters into a shareable TAR.|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-proteina-search](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-search/SKILL.md)|Use when running RFD4-Proteina reward-guided beam search with chosen checkpoints, branching, metrics, and compute limits.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[rfdiffusion](third_party/adaptyvbio/protein-design-skills/skills/rfdiffusion/SKILL.md)|Generate protein backbones using RFdiffusion, a diffusion-based generative model for de novo protein structure generation.|Proteinbase|MIT|
|[rfdiffusion-all-atom](third_party/devxia/pie-protein-design-skills/skills/rfdiffusion-all-atom/SKILL.md)|All-atom protein design with RFdiffusionAA — supports small molecule ligands, cofactors, and full side chain generation|PIE Protein Design|MIT|
|[rfdiffusion3-workflow](third_party/devxia/pie-protein-design-skills/skills/rfdiffusion3-workflow/SKILL.md)|Guide for using RFdiffusion3 (RFD3) for all-atom biomolecular interaction design including proteins, DNA, RNA, small molecules, and enzymes|PIE Protein Design|MIT|
|[rfdpoly-multipolymer](third_party/devxia/pie-protein-design-skills/skills/rfdpoly-multipolymer/SKILL.md)|Multi-polymer design with RFDpoly — extend RFdiffusion to DNA, RNA, proteins, and mixed nucleoprotein assemblies using Apptainer/Singularity|PIE Protein Design|MIT|
|[structure-generation](third_party/devxia/pie-protein-design-skills/skills/structure-generation/SKILL.md)|Protein backbone generation with RFdiffusion (Stage 1) — all modes including advanced features|PIE Protein Design|MIT|
|[tooluniverse-protein-therapeutic-design](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-therapeutic-design/SKILL.md)|AI-guided de novo protein design — RFdiffusion backbone generation, ProteinMPNN sequence design, structure validation (pLDDT, pTM, MPNN scores).|ToolUniverse|Apache-2.0|
|[topodiff-workflow](third_party/devxia/pie-protein-design-skills/skills/topodiff-workflow/SKILL.md)|Guide for using TopoDiff to generate protein backbones with topology-aware latent encoding and unconditional or length-controlled sampling|PIE Protein Design|MIT|

</details>

<details>
<summary><strong>Inverse folding</strong> (11)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bcdesign-inverse](third_party/devxia/pie-protein-design-skills/skills/bcdesign-inverse/SKILL.md)|Biochemistry-aware inverse protein folding with BC-Design — incorporate amino acid properties and evolutionary constraints for more biologically plausible sequences|PIE Protein Design|MIT|
|[ligandmpnn](third_party/adaptyvbio/protein-design-skills/skills/ligandmpnn/SKILL.md)|Ligand-aware protein sequence design using LigandMPNN.|Proteinbase|MIT|
|[ligandmpnn-design](third_party/devxia/pie-protein-design-skills/skills/ligandmpnn-design/SKILL.md)|Ligand-aware sequence design with LigandMPNN — alternative to ProteinMPNN|PIE Protein Design|MIT|
|[molclaw-protein-sequence-design-validation](third_party/InternScience/MolClaw/skills/L2_workflows/10-protein-sequence-design-validation.md) · Workflow|Structure-guided protein sequence design, mutation effect prediction, and multi-layer functional validation.|MolClaw|MIT|
|[molclaw-proteinmpnn-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-proteinmpnn-tool/SKILL.md)|Examine sequence designs for a protein backbone with ProteinMPNN.|MolClaw|MIT|
|[pifold-sequence-design](third_party/devxia/pie-protein-design-skills/skills/pifold-sequence-design/SKILL.md)|Guide for using PiFold, a fast MIT-licensed inverse folding model for structure-based protein sequence design|PIE Protein Design|MIT|
|[proteinmpnn](third_party/adaptyvbio/protein-design-skills/skills/proteinmpnn/SKILL.md)|Review sequence designs for a specified protein backbone.|Proteinbase|MIT|
|[proteinmpnn-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/proteinmpnn-nim/SKILL.md)|Run ProteinMPNN inverse folding via NVIDIA NIM to design protein sequences for a target backbone.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[proteinmpnn_design_workflow](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/proteinmpnn_design_workflow/SKILL.md) ↗|Review fixed-backbone protein sequence designs from ProteinMPNN.|VenusFactory2|VenusFactory NC|
|[sequence-design](third_party/devxia/pie-protein-design-skills/skills/sequence-design/SKILL.md)|Amino acid sequence design with ProteinMPNN and alternatives (Stage 2)|PIE Protein Design|MIT|
|[solublempnn](third_party/adaptyvbio/protein-design-skills/skills/solublempnn/SKILL.md)|Solubility-optimized protein sequence design using SolubleMPNN.|Proteinbase|MIT|

</details>

<details>
<summary><strong>Protein engineering</strong> (8)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[design-patterns](third_party/devxia/pie-protein-design-skills/skills/design-patterns/SKILL.md)|Ready-to-use protein design pattern templates for common scenarios|PIE Protein Design|MIT|
|[full-pipeline](third_party/devxia/pie-protein-design-skills/skills/full-pipeline/SKILL.md)|End-to-end protein design pipeline orchestration|PIE Protein Design|MIT|
|[glycoengineering](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/glycoengineering/SKILL.md) ↗|Review glycosylation sites and their effects on protein properties.|K-Dense AI|Unspecified|
|[glycoengineering](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/glycoengineering/SKILL.md)|Analyze and engineer protein glycosylation.|K-Dense · Drug Discovery|MIT|
|[pipeline-selection](third_party/devxia/pie-protein-design-skills/skills/pipeline-selection/SKILL.md)|Guide users in selecting the optimal protein design pipeline from 7+ available options based on their goals, resources, and constraints|PIE Protein Design|MIT|
|[pro-ldm-workflow](third_party/devxia/pie-protein-design-skills/skills/pro-ldm-workflow/SKILL.md)|Guide for using PRO-LDM, a conditional latent diffusion model for protein sequence design and functional optimization, as a Stage 2 alternative|PIE Protein Design|MIT|
|[protein-design-context](third_party/devxia/pie-protein-design-skills/skills/protein-design-context/SKILL.md)|Session-start context injection — THE MAIN ENTRANCE for all protein design workflows.|PIE Protein Design|MIT|
|[protein-design-workflow](third_party/adaptyvbio/protein-design-skills/skills/protein-design-workflow/SKILL.md)|End-to-end guidance for protein design pipelines.|Proteinbase|MIT|

</details>

<details>
<summary><strong>Developability &amp; characterization</strong> (7)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[adaptyv](third_party/K-Dense-AI/scientific-agent-skills/skills/adaptyv/SKILL.md)|Uses the Adaptyv Bio Foundry API and Python SDK to design protein characterization experiments, estimate costs, submit sequences, monitor laboratory progress, and retrieve results.|K-Dense AI|MIT|
|[adaptyv](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/adaptyv/SKILL.md)|How to use the Adaptyv Bio Foundry API and Python SDK for protein experiment design, submission, and results retrieval.|K-Dense · Drug Discovery|MIT|
|[binding-characterization](third_party/Mistletoe-git/protein-binder-design-skills/skills/binding-characterization/SKILL.md)|Review SPR and BLI observations against the construct and model of binding.|Protein Binder Design|MIT|
|[binding-characterization](third_party/adaptyvbio/protein-design-skills/skills/binding-characterization/SKILL.md)|Guidance for SPR and BLI binding characterization experiments.|Proteinbase|MIT|
|[cell-free-expression](THIRD_PARTY_NOTICES.md#source-register) ↗|cell free expression · Developability &amp; characterization|Protein Binder Design|MIT|
|[cell-free-expression](THIRD_PARTY_NOTICES.md#source-register) ↗|cell free expression · Developability &amp; characterization|Proteinbase|MIT|
|[immunogenicity](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/immunogenicity/SKILL.md)|Estimate how likely a protein therapeutic is to provoke an anti-drug antibody response, and locate the sequence regions responsible.|K-Dense · Drug Discovery|MIT|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=design) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=design&rank=stars)

<a name="area-proteins"></a>

## Protein sequences

<a name="task-msa"></a>

<details open>
<summary><strong>Multiple alignment (MSA)</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[clustalo_msa](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/clustalo_msa/SKILL.md) ↗|Compare protein sequences with a Clustal Omega multiple alignment.|VenusFactory2|VenusFactory NC|
|[msa-search-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/msa-search-nim/SKILL.md)|Find homologous sequences and build multiple alignments with ColabFold MSA Search.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[msa-structure-prediction-pipeline](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/msa-structure-prediction-pipeline/SKILL.md)|Collect an MSA and inspect OpenFold3 predictions through NVIDIA-hosted services.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[protein-sequence-msa](third_party/google-deepmind/science-skills/skills/protein_sequence_msa/SKILL.md)|Align multiple protein sequences with Clustal Omega and inspect conserved positions.|DeepMind Science|Apache-2.0|

</details>

<details>
<summary><strong>Sequence retrieval &amp; formats</strong> (19)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[analyze-fasta](third_party/ClawBio/ClawBio/skills/analyze-fasta/SKILL.md)|Analyze a single FASTA file (nucleotide or protein), compute sequence-level metrics (GC, ORFs, MW, pI, GRAVY, secondary-structure fractions) with Biopython, and write a Markdown report plus structured JSON for downstream chaining.|ClawBio|MIT|
|[biopython](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/biopython/SKILL.md) ↗|Use biopython to explore sequences and functional annotations.|VenusFactory2|VenusFactory NC|
|[biopython](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/biopython/SKILL.md) ↗|Read and compare sequences, alignments, structures and trees.|K-Dense AI|Per entry|
|[molclaw-protein-sequence-retrieve](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-sequence-retrieve/SKILL.md)|Retrieve protein sequences and related identifiers.|MolClaw|MIT|
|[molclaw-sequence-valid-check](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-sequence-valid-check/SKILL.md)|Check sequence formatting and unusual residue symbols.|MolClaw|MIT|
|[ncbi-datasets](third_party/ClawBio/ClawBio/skills/ncbi-datasets/SKILL.md)|Retrieve genome assembly records and associated metadata.|ClawBio|MIT|
|[ncbi-datasets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-datasets-skill/SKILL.md) ↗|Find sequences and functional annotations in ncbi-datasets.|Life Sciences Research|Unspecified|
|[ncbi-datasets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-datasets-skill/SKILL.md) ↗|Find sequences and functional annotations in ncbi-datasets.|Life Sciences Databases|Provider terms|
|[ncbi-sequence-fetch](third_party/google-deepmind/science-skills/skills/ncbi_sequence_fetch/SKILL.md)|Retrieve protein and nucleotide sequences from NCBI databases using E-utilities.|DeepMind Science|Apache-2.0|
|[ncbi_sequence](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/ncbi_sequence/SKILL.md) ↗|Use ncbi sequence to explore sequences and functional annotations.|VenusFactory2|VenusFactory NC|
|[tooluniverse-sequence-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-sequence-analysis/SKILL.md)|Biological sequence analysis — gene/protein sequence retrieval (NCBI, Ensembl, UniProt), nucleotide/protein search, ortholog discovery, and FASTQ QC + alignment workflows (Trimmomatic, BWA, samtools, coverage depth).|ToolUniverse|Apache-2.0|
|[tooluniverse-sequence-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-sequence-retrieval/SKILL.md)|Retrieve DNA/RNA/protein sequences from NCBI and ENA with disambiguation.|ToolUniverse|Apache-2.0|
|[uniprot](third_party/Mistletoe-git/protein-binder-design-skills/skills/uniprot/SKILL.md)|Resolve the database accession associated with a deposited construct using local PDB DBREF records or a saved UniProtKB JSON response.|Protein Binder Design|MIT|
|[uniprot](third_party/adaptyvbio/protein-design-skills/skills/uniprot/SKILL.md)|Access UniProt for protein sequence and annotation retrieval.|Proteinbase|MIT|
|[uniprot-database](third_party/google-deepmind/science-skills/skills/uniprot_database/SKILL.md)|Access protein metadata, function, taxonomy, and sequences across UniProtKB, UniParc, and UniRef.|DeepMind Science|Apache-2.0|
|[uniprot-rcsb](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/uniprot-rcsb/SKILL.md)|Retrieve protein sequences, annotation, and structures from UniProtKB, the RCSB PDB, and AlphaFold DB.|K-Dense · Drug Discovery|MIT|
|[uniprot-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/uniprot-skill/SKILL.md) ↗|Find sequences and functional annotations in uniprot.|Life Sciences Research|Unspecified|
|[uniprot-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/uniprot-skill/SKILL.md) ↗|Find sequences and functional annotations in uniprot.|Life Sciences Databases|Provider terms|
|[uniprot_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/uniprot_database/SKILL.md) ↗|Use uniprot database to explore sequences and functional annotations.|VenusFactory2|VenusFactory NC|

</details>

<details>
<summary><strong>Homology search</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ncbi-blast-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-blast-skill/SKILL.md) ↗|Find related biological sequences in ncbi-blast.|Life Sciences Research|Unspecified|
|[protein-sequence-similarity-search](third_party/google-deepmind/science-skills/skills/protein_sequence_similarity_search/SKILL.md)|Searches for homologous protein sequences using MMseqs2 (fast, default) or BLAST (comprehensive, fallback).|DeepMind Science|Apache-2.0|
|[protein_sequence_similarity_search](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_sequence_similarity_search/SKILL.md) ↗|Search protein databases for homologous sequences.|VenusFactory2|VenusFactory NC|
|[scikit-bio](third_party/K-Dense-AI/scientific-agent-skills/skills/scikit-bio/SKILL.md)|Analyze biological sequences, diversity and distance matrices.|K-Dense AI|BSD-3-Clause|

</details>

<details>
<summary><strong>Domains &amp; annotation</strong> (10)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[interpro-database](third_party/google-deepmind/science-skills/skills/interpro_database/SKILL.md)|Identify domains, families, and sites in proteins; find all proteins in a family or sharing a domain; explore species distribution for a domain; annotate genomes with protein families and GO terms.|DeepMind Science|Apache-2.0|
|[interpro_domain_annotation](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/interpro_domain_annotation/SKILL.md) ↗|Use interpro domain annotation to explore protein function and ontology terms.|VenusFactory2|VenusFactory NC|
|[protein-analysis](third_party/devxia/pie-protein-design-skills/skills/protein-analysis/SKILL.md)|Analyze protein structures and sequences using built-in tools (no external ML models required)|PIE Protein Design|MIT|
|[protein_property_prediction](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_property_prediction/SKILL.md) ↗|Estimate protein properties and review prediction outputs.|VenusFactory2|VenusFactory NC|
|[quickgo-database](third_party/google-deepmind/science-skills/skills/quickgo_database/SKILL.md)|Query the QuickGO and Evidence &amp; Conclusion Ontology (ECO) REST API.|DeepMind Science|Apache-2.0|
|[quickgo-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/quickgo-skill/SKILL.md) ↗|Find protein function and ontology terms in quickgo.|Life Sciences Research|Unspecified|
|[quickgo-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/quickgo-skill/SKILL.md) ↗|Find protein function and ontology terms in quickgo.|Life Sciences Databases|Provider terms|
|[tooluniverse-protein-lof-mechanism](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-lof-mechanism/SKILL.md)|Propose the mechanism by which a missense variant causes loss-of-function (LoF), synthesizing evidence from 5 independent layers: AlphaMissense pathogenicity, AlphaFold structural context, ESMC sequence likelihood, SAE feature disruption, and DynaMut2 stability ΔΔG.|ToolUniverse|Apache-2.0|
|[tooluniverse-protein-structural-annotation-pdb](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-structural-annotation-pdb/SKILL.md)|Given a PDB structure, produce a per-residue annotation table: which residues sit at a binding interface (vs a partner chain), which line a ligand pocket, which are buried (core) vs solvent-exposed (surface), and optionally secondary structure.|ToolUniverse|Apache-2.0|
|[tooluniverse-residue-functional-mechanism-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-residue-functional-mechanism-interpretation/SKILL.md)|Given a set of residues in a protein, explain WHY they are functionally critical by combining structural context (binding interface, ligand pocket, core, secondary structure), UniProt features (active sites, binding sites, PTM sites, disulfides), optional SAE feature evidence, and optional DMS data.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Protein language models</strong> (16)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ablang-antibody](third_party/devxia/pie-protein-design-skills/skills/ablang-antibody/SKILL.md)|Antibody sequence analysis and completion with AbLang — antibody-specific language model for restoring missing residues and generating embeddings|PIE Protein Design|MIT|
|[aligninversepro-optimization](third_party/devxia/pie-protein-design-skills/skills/aligninversepro-optimization/SKILL.md)|Inference-time optimization for protein diffusion models with AlignInversePro — optimize multiple reward functions during generation for better design quality|PIE Protein Design|MIT|
|[dima-workflow](third_party/devxia/pie-protein-design-skills/skills/dima-workflow/SKILL.md)|Guide for using DiMA, a latent diffusion framework on protein language model representations for conditional sequence generation|PIE Protein Design|MIT|
|[esm](third_party/Mistletoe-git/protein-binder-design-skills/skills/esm/SKILL.md)|Interpret embeddings, sequence likelihoods and existing ESM structure predictions.|Protein Binder Design|MIT|
|[esm](third_party/K-Dense-AI/scientific-agent-skills/skills/esm/SKILL.md)|Uses the Biohub esm Python SDK for ESM3 protein generation, ESMC embeddings, and ESMFold2 all-atom folding.|K-Dense AI|MIT|
|[esm](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/esm/SKILL.md)|Protein language models through the EvolutionaryScale esm Python SDK.|K-Dense · Drug Discovery|MIT|
|[esm-if1-design](third_party/devxia/pie-protein-design-skills/skills/esm-if1-design/SKILL.md)|Alternative sequence design with ESM-IF1 inverse folding model|PIE Protein Design|MIT|
|[esm3-generative](third_party/devxia/pie-protein-design-skills/skills/esm3-generative/SKILL.md)|Programmable protein generation with ESM3 — frontier generative model that jointly reasons across sequence, structure, and function tracks via prompts|PIE Protein Design|MIT|
|[evodiff-sequence](third_party/devxia/pie-protein-design-skills/skills/evodiff-sequence/SKILL.md)|Sequence-space protein generation with EvoDiff — Microsoft's discrete diffusion model for generating novel protein sequences and evolutionary alignments|PIE Protein Design|MIT|
|[evolla-llm](third_party/devxia/pie-protein-design-skills/skills/evolla-llm/SKILL.md)|Conversational protein LLM with Evolla — 10B-80B parameter protein language model that can generate, predict, and reason about proteins via natural language|PIE Protein Design|MIT|
|[progen2-sequence](third_party/devxia/pie-protein-design-skills/skills/progen2-sequence/SKILL.md)|Guide for using Salesforce ProGen2, a BSD-3 licensed autoregressive protein language model for de novo sequence generation and fitness scoring|PIE Protein Design|MIT|
|[proteinbase-esm](third_party/adaptyvbio/protein-design-skills/skills/esm/SKILL.md)|Compare protein representations, variant scores and structure predictions from ESM models.|Proteinbase|MIT|
|[proteindt-workflow](third_party/devxia/pie-protein-design-skills/skills/proteindt-workflow/SKILL.md)|Guide for using ProteinDT for text-guided protein design, generation, and editing via protein-language alignment|PIE Protein Design|MIT|
|[tooluniverse-protein-sae-variant-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-sae-variant-interpretation/SKILL.md)|Interpret a missense variant via ESMC-6B Sparse Autoencoder (SAE) feature activations.|ToolUniverse|Apache-2.0|
|[venus_finetune_workflow](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/venus_finetune_workflow/SKILL.md) ↗|Use venus finetune workflow to explore protein language models.|VenusFactory2|VenusFactory NC|
|[zero_shot_mutation_workflow](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/zero_shot_mutation_workflow/SKILL.md) ↗|Compare predicted variant effects from pretrained models.|VenusFactory2|VenusFactory NC|

</details>

<details>
<summary><strong>Variant effects &amp; stability</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[molclaw-foldx-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-foldx-tool/SKILL.md)|Compare predicted stability and energy changes with FoldX.|MolClaw|MIT|
|[protein_engineering_hypothesis](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/protein_engineering_hypothesis/SKILL.md) ↗|Review evidence for a protein engineering hypothesis.|VenusFactory2|VenusFactory NC|
|[relso-sequence-optimization](third_party/devxia/pie-protein-design-skills/skills/relso-sequence-optimization/SKILL.md)|Guide for using ReLSO, an Apache 2.0 transformer-based latent-space optimizer for generating and optimizing protein sequences toward a target property|PIE Protein Design|MIT|
|[tooluniverse-variant-predictor-dms-validation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-predictor-dms-validation/SKILL.md)|Validate a variant-effect predictor (AlphaMissense, ESM-C SAE, ESM logits, EVE, conservation scores, or any per-variant numeric score) against experimental deep mutational scanning (DMS) data.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Enzyme kinetics</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[brenda_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/brenda_database/SKILL.md) ↗|Use brenda database to explore enzyme reactions.|VenusFactory2|VenusFactory NC|
|[rhea-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rhea-skill/SKILL.md) ↗|Find enzyme reactions in rhea.|Life Sciences Research|Unspecified|
|[rhea-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rhea-skill/SKILL.md) ↗|Find enzyme reactions in rhea.|Life Sciences Databases|Provider terms|
|[tooluniverse-enzyme-kinetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-enzyme-kinetics/SKILL.md)|Enzyme kinetics — Michaelis-Menten Km, Vmax, kcat (turnover), and kcat/Km (catalytic efficiency / specificity constant) from substrate-velocity data, plus inhibition-mechanism analysis (competitive / uncompetitive / non-competitive, Ki).|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=proteins) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=proteins&rank=stars)

<a name="area-peptides"></a>

## Peptide chemistry

<details>
<summary><strong>Representations</strong> (11)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-biln](skills/peptide-biln/SKILL.md)|Convert BILN to HELM and back with BILN-converter.|LLM4Bio|MIT|
|[peptide-chuckles](skills/peptide-chuckles/SKILL.md)|Check CHUCKLES fragment boundaries and reconstruct complete molecules.|LLM4Bio|MIT|
|[peptide-cyclicpeptide](skills/peptide-cyclicpeptide/SKILL.md)|Read cyclic peptide monomers and extra connections.|LLM4Bio|MIT|
|[peptide-fasta](skills/peptide-fasta/SKILL.md)|Validate natural peptide FASTA records and duplicate identifiers.|LLM4Bio|MIT|
|[peptide-helm](skills/peptide-helm/SKILL.md)|Validate HELM polymers and convert a standard single peptide to SMILES.|LLM4Bio|MIT|
|[peptide-pickapep](skills/peptide-pickapep/SKILL.md)|Review modified or cyclic peptide structures in PICKAPEP.|LLM4Bio|MIT|
|[peptide-pln](skills/peptide-pln/SKILL.md)|Parse Protein Line Notation monomers, termini and ring annotations.|LLM4Bio|MIT|
|[peptide-pypept](skills/peptide-pypept/SKILL.md)|Build isomeric SMILES from BILN with pyPept.|LLM4Bio|MIT|
|[peptide-selfies](skills/peptide-selfies/SKILL.md)|Convert peptide SMILES and SELFIES with a graph round trip.|LLM4Bio|MIT|
|[peptide-smiles](skills/peptide-smiles/SKILL.md)|Normalize peptide SMILES and check encoded stereochemistry.|LLM4Bio|MIT|
|[peptide-sugar-splice](skills/peptide-sugar-splice/SKILL.md)|Review licensed interconversion of HELM, PLN and atomic representations.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Fingerprints &amp; similarity</strong> (13)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-2dp](skills/peptide-2dp/SKILL.md)|Compare topological distances between pharmacophore features.|LLM4Bio|MIT|
|[peptide-atom-pair](skills/peptide-atom-pair/SKILL.md)|Compute atom-pair fingerprints for two peptide structures.|LLM4Bio|MIT|
|[peptide-ecfp](skills/peptide-ecfp/SKILL.md)|Compare chiral Morgan fingerprints of two peptides.|LLM4Bio|MIT|
|[peptide-iktos](skills/peptide-iktos/SKILL.md)|Compare levels of peptide graph fingerprints from Iktos PepTools.|LLM4Bio|MIT|
|[peptide-maccs](skills/peptide-maccs/SKILL.md)|Compare peptide substructure keys with MACCS.|LLM4Bio|MIT|
|[peptide-map4](skills/peptide-map4/SKILL.md)|Compare MAP4 MinHash signatures for peptide structures.|LLM4Bio|MIT|
|[peptide-map4c](skills/peptide-map4c/SKILL.md)|Compare stereoisomeric peptides with the chiral MAP fingerprint.|LLM4Bio|MIT|
|[peptide-mcfp](skills/peptide-mcfp/SKILL.md)|Audit monomer composition fingerprints against NORINE.|LLM4Bio|MIT|
|[peptide-mhfp](skills/peptide-mhfp/SKILL.md)|Compare MinHash molecular fingerprints.|LLM4Bio|MIT|
|[peptide-msfp](skills/peptide-msfp/SKILL.md)|Check structural extensions to monomer fingerprints.|LLM4Bio|MIT|
|[peptide-mxfp](skills/peptide-mxfp/SKILL.md)|Interpret macromolecule extended atom-pair fingerprint distances.|LLM4Bio|MIT|
|[peptide-np-fingerprints](skills/peptide-np-fingerprints/SKILL.md)|Benchmark natural product fingerprints on the same peptide cohort.|LLM4Bio|MIT|
|[peptide-pubchem-fp](skills/peptide-pubchem-fp/SKILL.md)|Read the 881-bit PubChem structural fingerprint.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Properties &amp; developability</strong> (14)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-bbppred](skills/peptide-bbppred/SKILL.md)|Interpret blood-brain barrier peptide classifications.|LLM4Bio|MIT|
|[peptide-camsol](skills/peptide-camsol/SKILL.md)|Compare CamSol solubility profiles across pH or modifications.|LLM4Bio|MIT|
|[peptide-happenn](skills/peptide-happenn/SKILL.md)|Interpret HAPPENN hemolysis scores.|LLM4Bio|MIT|
|[peptide-mahlool](skills/peptide-mahlool/SKILL.md)|Read short-peptide solubility scores from MahLooL.|LLM4Bio|MIT|
|[peptide-pep-calc](skills/peptide-pep-calc/SKILL.md)|Assign mass spectrum peaks for peptides and peptoids.|LLM4Bio|MIT|
|[peptide-pepfunn](skills/peptide-pepfunn/SKILL.md)|Compute natural peptide charge and empirical PepFuNN rule counts.|LLM4Bio|MIT|
|[peptide-pepmnet](skills/peptide-pepmnet/SKILL.md)|Review PepMNet chromatographic retention predictions.|LLM4Bio|MIT|
|[peptide-pepsysco](skills/peptide-pepsysco/SKILL.md)|Interpret peptide synthesis success predictions.|LLM4Bio|MIT|
|[peptide-peptidebert](skills/peptide-peptidebert/SKILL.md)|Review hemolysis, solubility or nonfouling scores from PeptideBERT.|LLM4Bio|MIT|
|[peptide-peptideclm](skills/peptide-peptideclm/SKILL.md)|Check cyclic peptide permeability predictions with PeptideCLM.|LLM4Bio|MIT|
|[peptide-pichemist](skills/peptide-pichemist/SKILL.md)|Estimate the isoelectric point of a peptide from ionizable groups.|LLM4Bio|MIT|
|[peptide-rdkit](skills/peptide-rdkit/SKILL.md)|Compute formula, exact mass, average mass, TPSA and hydrogen bond counts.|LLM4Bio|MIT|
|[peptide-stapep](skills/peptide-stapep/SKILL.md)|Check stapled peptide topology for StaPep permeability analysis.|LLM4Bio|MIT|
|[peptide-toxinpred3](skills/peptide-toxinpred3/SKILL.md)|Review ToxinPred 3.0 toxicity labels and coverage.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Features &amp; embeddings</strong> (10)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-chemberta](skills/peptide-chemberta/SKILL.md)|Check ChemBERTa tokenization and peptide coverage.|LLM4Bio|MIT|
|[peptide-esm](skills/peptide-esm/SKILL.md)|Extract residue-level ESM or ESM-2 features.|LLM4Bio|MIT|
|[peptide-fegs](skills/peptide-fegs/SKILL.md)|Check FEGS numerical features from protein or peptide sequences.|LLM4Bio|MIT|
|[peptide-molformer](skills/peptide-molformer/SKILL.md)|Inspect MoLFormer representations of peptide SMILES.|LLM4Bio|MIT|
|[peptide-pdaug](skills/peptide-pdaug/SKILL.md)|Review peptide descriptor workflows in Galaxy PDAUG.|LLM4Bio|MIT|
|[peptide-pepland](skills/peptide-pepland/SKILL.md)|Extract heterogeneous graph embeddings for noncanonical peptides.|LLM4Bio|MIT|
|[peptide-profet](skills/peptide-profet/SKILL.md)|Check sequence-derived ProFET features for short peptides.|LLM4Bio|MIT|
|[peptide-protbert](skills/peptide-protbert/SKILL.md)|Prepare ProtBERT inputs and check residue embeddings.|LLM4Bio|MIT|
|[peptide-prott5](skills/peptide-prott5/SKILL.md)|Extract ProtT5 encoder representations.|LLM4Bio|MIT|
|[peptide-pyfeat](skills/peptide-pyfeat/SKILL.md)|Extract protein features from FASTA with PyFeat.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Machine learning &amp; evaluation</strong> (13)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-ahp-xgb](skills/peptide-ahp-xgb/SKILL.md)|Review food-derived antihypertensive peptide XGBoost evaluation.|LLM4Bio|MIT|
|[peptide-antibp2](skills/peptide-antibp2/SKILL.md)|Audit published AntiBP2 SVM classification results.|LLM4Bio|MIT|
|[peptide-autopeptideml](skills/peptide-autopeptideml/SKILL.md)|Audit custom peptide classification with AutoPeptideML.|LLM4Bio|MIT|
|[peptide-avp-rf](skills/peptide-avp-rf/SKILL.md)|Review antiviral peptide random forest benchmarks.|LLM4Bio|MIT|
|[peptide-dengue-knn](skills/peptide-dengue-knn/SKILL.md)|Audit the published dengue peptide k-NN and random forest comparison.|LLM4Bio|MIT|
|[peptide-kmeans](skills/peptide-kmeans/SKILL.md)|Cluster peptide descriptors and identify observed representatives.|LLM4Bio|MIT|
|[peptide-lstm](skills/peptide-lstm/SKILL.md)|Distinguish the antibacterial and antihypertensive LSTM benchmarks.|LLM4Bio|MIT|
|[peptide-pca](skills/peptide-pca/SKILL.md)|Reduce peptide descriptors to two principal components.|LLM4Bio|MIT|
|[peptide-pepcnn](skills/peptide-pepcnn/SKILL.md)|Resolve the PepCNN repository and Pep-CNN paper mismatch.|LLM4Bio|MIT|
|[peptide-pu-peptides](skills/peptide-pu-peptides/SKILL.md)|Evaluate positive-unlabeled peptide classification.|LLM4Bio|MIT|
|[peptide-tox-nb](skills/peptide-tox-nb/SKILL.md)|Review naive Bayes peptide toxicity evaluations.|LLM4Bio|MIT|
|[peptide-tsne](skills/peptide-tsne/SKILL.md)|Visualize peptide descriptor neighborhoods with t-SNE.|LLM4Bio|MIT|
|[peptide-unidl4biopep](skills/peptide-unidl4biopep/SKILL.md)|Align ESM-2 features with UniDL4BioPep CNN input.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Design output analysis</strong> (15)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-gandalf](skills/peptide-gandalf/SKILL.md)|Review GANDALF cancer-targeting peptide generation records.|LLM4Bio|MIT|
|[peptide-helm-gpt](skills/peptide-helm-gpt/SKILL.md)|Check HELM-GPT outputs for complete notation and score coverage.|LLM4Bio|MIT|
|[peptide-lstm-pep](skills/peptide-lstm-pep/SKILL.md)|Trace LSTM_Pep iterations and sample identities.|LLM4Bio|MIT|
|[peptide-menten](skills/peptide-menten/SKILL.md)|Inspect macrocycle design exports from Menten Platform.|LLM4Bio|MIT|
|[peptide-momdtdsrl](skills/peptide-momdtdsrl/SKILL.md)|Audit reward histories in goal-directed peptide sequence optimization.|LLM4Bio|MIT|
|[peptide-pandoragan](skills/peptide-pandoragan/SKILL.md)|Measure diversity in existing PandoraGAN outputs.|LLM4Bio|MIT|
|[peptide-pdga](skills/peptide-pdga/SKILL.md)|Review topology and distance in peptide genetic algorithm results.|LLM4Bio|MIT|
|[peptide-pepdiffusion](skills/peptide-pepdiffusion/SKILL.md)|Trace PepDiffusion latent records through decoding.|LLM4Bio|MIT|
|[peptide-pepinvent](skills/peptide-pepinvent/SKILL.md)|Check fixed fragments and closures in PepINVENT completions.|LLM4Bio|MIT|
|[peptide-peptide-gpt](skills/peptide-peptide-gpt/SKILL.md)|Audit conditional labels on Peptide-GPT outputs.|LLM4Bio|MIT|
|[peptide-peptune](skills/peptide-peptune/SKILL.md)|Check multi-objective results from PepTune.|LLM4Bio|MIT|
|[peptide-prot-diff](skills/peptide-prot-diff/SKILL.md)|Audit ProT-Diff stage counts and provenance.|LLM4Bio|MIT|
|[peptide-proteinstudio](skills/peptide-proteinstudio/SKILL.md)|Review simulations of noncanonical peptides in ProteinStudio.|LLM4Bio|MIT|
|[peptide-reinvent](skills/peptide-reinvent/SKILL.md)|Trace differences between REINVENT and PepINVENT runs.|LLM4Bio|MIT|
|[peptide-vae](skills/peptide-vae/SKILL.md)|Audit peptide variational autoencoder output tables.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Alignment &amp; SAR</strong> (7)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-alignment](skills/peptide-alignment/SKILL.md)|Compute a global alignment and Levenshtein edit distance.|LLM4Bio|MIT|
|[peptide-blast](skills/peptide-blast/SKILL.md)|Find local alignments for short peptide queries.|LLM4Bio|MIT|
|[peptide-datagrok](skills/peptide-datagrok/SKILL.md)|Link alignment positions to activity in Datagrok.|LLM4Bio|MIT|
|[peptide-hmm](skills/peptide-hmm/SKILL.md)|Build a profile hidden Markov model from a peptide alignment.|LLM4Bio|MIT|
|[peptide-lead-discovery](skills/peptide-lead-discovery/SKILL.md)|Link peptide sequences and chemical structures in Lead Discovery Premium.|LLM4Bio|MIT|
|[peptide-livedesign](skills/peptide-livedesign/SKILL.md)|Compare macrocycles in LiveDesign.|LLM4Bio|MIT|
|[peptide-pepsea](skills/peptide-pepsea/SKILL.md)|Align modified HELM peptides with PepSeA.|LLM4Bio|MIT|

</details>

<details>
<summary><strong>Reference datasets</strong> (3)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[peptide-bfd](skills/peptide-bfd/SKILL.md)|Review BFD protein pretraining data provenance.|LLM4Bio|MIT|
|[peptide-norine](skills/peptide-norine/SKILL.md)|Look up nonribosomal peptides in NORINE.|LLM4Bio|MIT|
|[peptide-uniref](skills/peptide-uniref/SKILL.md)|Check UniRef cluster membership and sequence provenance.|LLM4Bio|MIT|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=peptides) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=peptides&rank=stars)

<a name="area-genomics"></a>

## Sequencing & genomes

<details>
<summary><strong>Read processing &amp; QC</strong> (9)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bioqc-mcp](third_party/ClawBio/ClawBio/skills/bioqc-mcp/SKILL.md)|Automated sequencing quality control and advanced visualization wrapping FastQC, MultiQC, and custom chart generation.|ClawBio|MIT|
|[multiqc-reporter](third_party/ClawBio/ClawBio/skills/multiqc-reporter/SKILL.md)|Aggregates QC reports from any bioinformatics tool outputs (FastQC, fastp, STAR, Picard, samtools, etc.) into a single MultiQC HTML report plus a ClawBio markdown summary with per-sample QC metrics.|ClawBio|MIT|
|[ngs-bcl-to-fastq](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bcl-to-fastq/SKILL.md) ↗|Review bcl to fastq for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-fastq-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-fastq-qc/SKILL.md) ↗|Review fastq qc for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-quality-control](third_party/awslabs/hcls-agent-skills/skills/ngs-quality-control/SKILL.md)|NGS quality control pipeline for short-read sequencing data.|AWS HCLS|MIT-0|
|[sample-qc-triage](third_party/ClawBio/ClawBio/skills/sample-qc-triage/SKILL.md)|Deterministic multi-sample QC triage for identity, sex, contamination, and batch-shift outliers|ClawBio|MIT|
|[seq-wrangler](third_party/ClawBio/ClawBio/skills/seq-wrangler/SKILL.md)|NGS read QC, alignment, and BAM processing pipeline.|ClawBio|MIT|
|[seqtk-downsample](third_party/ClawBio/ClawBio/skills/seqtk-downsample/SKILL.md)|Randomly downsample FASTQ files to N reads or a fraction with seqtk sample, single-end or paired-end, fixed seed (default 12345), gzip in and out.|ClawBio|MIT|
|[tooluniverse-fastq-qc](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-fastq-qc/SKILL.md)|FASTQ quality control and adapter/quality-trimming decisions with local NGS tools, run FastQC on raw reads, summarize a project with MultiQC, interpret per-base sequence quality, per-base N content, adapter content.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Mapping &amp; coverage</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[genomics-workflow-acceleration](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/genomics-workflow-acceleration/SKILL.md)|Use when accelerating existing genomics workflows with NVIDIA Parabricks, improving runtime or price/performance, converting pipeline steps to GPUs, or comparing CPU and GPU workflow outputs.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[igv-validator](third_party/ClawBio/ClawBio/skills/igv-validator/SKILL.md)|Read-level validation of variant calls from any VCF, tumor/normal or tumor-only: counts read support in the BAMs (SNVs, indels, SV breakpoints), compares it with the caller's reported counts, flags artifact patterns.|ClawBio|MIT|
|[parabricks](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/parabricks/SKILL.md)|Plan NVIDIA Parabricks pbrun commands, translate CPU options and check runtime readiness.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[pysam](third_party/K-Dense-AI/scientific-agent-skills/skills/pysam/SKILL.md)|Provides Python/HTSlib workflows for genomic files.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Assembly &amp; evaluation</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[busco-assessor](third_party/ClawBio/ClawBio/skills/busco-assessor/SKILL.md)|Genome, transcriptome, and protein completeness assessment via BUSCO v6.|ClawBio|MIT|
|[genome-build-check](third_party/ClawBio/ClawBio/skills/genome-build-check/SKILL.md)|Tell whether a human VCF is on GRCh37 or GRCh38 from its contig lengths, positions and header text, show the evidence, and refuse to guess when it is missing or contradictory.|ClawBio|MIT|

</details>

<details>
<summary><strong>Genome annotation</strong> (12)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ensembl-database](third_party/google-deepmind/science-skills/skills/ensembl_database/SKILL.md)|Query the Ensembl database to resolve gene, transcript, and protein IDs, fetch genomic or protein sequences, retrieve gene structures (exons), and get variant consequence and effect predictions (VEP).|DeepMind Science|Apache-2.0|
|[ensembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ensembl-skill/SKILL.md) ↗|Find gene and genome annotations in ensembl.|Life Sciences Research|Unspecified|
|[ensembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ensembl-skill/SKILL.md) ↗|Find gene and genome annotations in ensembl.|Life Sciences Databases|Provider terms|
|[geniml](third_party/K-Dense-AI/scientific-agent-skills/skills/geniml/SKILL.md)|Supports audited local Geniml genomic-interval workflows: validate BED and universe contracts, plan Region2Vec or scEmbed runs, inspect model/tokenizer compatibility, and assess consensus universes.|K-Dense AI|MIT|
|[genome-compare](third_party/ClawBio/ClawBio/skills/genome-compare/SKILL.md)|Compare your genome to George Church (PGP-1) and estimate ancestry composition via IBS and EM admixture|ClawBio|MIT|
|[genome-match](third_party/ClawBio/ClawBio/skills/genome-match/SKILL.md)|Score genetic compatibility across all male-female pairings in a Genomebook generation|ClawBio|MIT|
|[genomic-coordinates](third_party/K-Dense-AI/scientific-agent-skills/skills/genomic-coordinates/SKILL.md)|Converts genomic intervals between coordinate conventions, normalises and compares variant representations, and detects assembly or contig-naming mismatches before they corrupt an analysis.|K-Dense AI|MIT|
|[genomic-intelligence](third_party/K-Dense-AI/scientific-agent-skills/skills/genomic-intelligence/SKILL.md)|Predicts regulatory features, gene structure, and expression directly from DNA sequence using Genomic Intelligence's hosted transformer DNA language models — no local GPU or model weights.|K-Dense AI|MIT|
|[gget](third_party/K-Dense-AI/scientific-agent-skills/skills/gget/SKILL.md)|Look up genes, transcripts and proteins across genome databases.|K-Dense AI|BSD-2-Clause|
|[gi-annotation](third_party/ClawBio/ClawBio/skills/gi-annotation/SKILL.md)|Predict gene and transcript structure (intervals, exons, strand) from a DNA sequence using the Genomic Intelligence DNA Annotation model, via the hosted /v1/tasks/annotation/predict API.|ClawBio|MIT|
|[ncbi_gene](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/ncbi_gene/SKILL.md) ↗|Use ncbi gene to explore gene and genome annotations.|VenusFactory2|VenusFactory NC|
|[ucsc-conservation-and-tfbs](third_party/google-deepmind/science-skills/skills/ucsc_conservation_and_tfbs/SKILL.md)|Fetch Evolutionary Conservation scores (phyloP, phastCons) and Transcription Factor Binding Sites (TFBS) from the UCSC Genome Browser.|DeepMind Science|Apache-2.0|

</details>

<details>
<summary><strong>Variant calling</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[nfcore-sarek-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-sarek-wrapper/SKILL.md)|ClawBio wrapper around nf-core/sarek 3.8.1 covering mapping through annotation for germline, tumor-only, and somatic paired analyses.|ClawBio|MIT|
|[ngs-dna-germline-variants](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-germline-variants/SKILL.md) ↗|Review dna germline variants for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-dna-somatic-variants](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-somatic-variants/SKILL.md) ↗|Review dna somatic variants for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-dna-umi-panel-variants](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-umi-panel-variants/SKILL.md) ↗|Review dna umi panel variants for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-dna-variant-calling](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-dna-variant-calling/SKILL.md) ↗|Review dna variant calling for sequencing studies.|NGS Analysis|Unspecified|
|[tiledbvcf](third_party/K-Dense-AI/scientific-agent-skills/skills/tiledbvcf/SKILL.md)|Stores and retrieves genomic variant calls with TileDB-VCF.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Variant annotation</strong> (29)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[civic-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/civic-skill/SKILL.md) ↗|Find variant records and interpretation in civic.|Life Sciences Research|Unspecified|
|[civic-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/civic-skill/SKILL.md) ↗|Find variant records and interpretation in civic.|Life Sciences Databases|Provider terms|
|[clinical-variant-prioritizer](third_party/ClawBio/ClawBio/skills/clinical-variant-prioritizer/SKILL.md)|Screen a genotype set (array or WGS-derived) against OMIM-morbid, ACMG-SF and Hereditary-Cancer gene panels and prioritise carried variants by ClinVar significance, gnomAD frequency, inheritance model and zygosity.|ClawBio|MIT|
|[clinical-variant-reporter](third_party/ClawBio/ClawBio/skills/clinical-variant-reporter/SKILL.md)|Classify germline variants from VCF/BCF files according to the ACMG/AMP 2015 28-criteria evidence framework and generate clinical-grade interpretation reports with per-variant evidence audit trails and ACMG SF v3.2 secondary findings screening.|ClawBio|MIT|
|[clinvar-database](third_party/google-deepmind/science-skills/skills/clinvar_database/SKILL.md)|Use when needing clinical significance, pathogenicity classifications (e.g., Pathogenic, Benign, VUS), clinical evidence rationales, or finding "hard positive" benchmark controls for human genomic variants.|DeepMind Science|Apache-2.0|
|[clinvar-variation-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinvar-variation-skill/SKILL.md) ↗|Find variant records and interpretation in clinvar-variation.|Life Sciences Research|Unspecified|
|[clinvar-variation-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinvar-variation-skill/SKILL.md) ↗|Find variant records and interpretation in clinvar-variation.|Life Sciences Databases|Provider terms|
|[dbsnp-database](third_party/google-deepmind/science-skills/skills/dbsnp_database/SKILL.md)|Use when you want to look up, map, and search for short genetic variants (SNPs, indels) in NCBI's dbSNP database.|DeepMind Science|Apache-2.0|
|[eva-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eva-skill/SKILL.md) ↗|Find variant records and interpretation in eva.|Life Sciences Research|Unspecified|
|[eva-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eva-skill/SKILL.md) ↗|Find variant records and interpretation in eva.|Life Sciences Databases|Provider terms|
|[folklore-variant-evidence](third_party/K-Dense-AI/scientific-agent-skills/skills/folklore-variant-evidence/SKILL.md)|Retrieves ClinGen gene-disease validity assertions for a public gene or disease, and reviews source-linked public evidence and literature for one supported GRCh38 germline nuclear SNV or simple indel through Folklore Clinical Variant Interpretation MCP.|K-Dense AI|MIT|
|[genomic-variant-interpretation](third_party/awslabs/hcls-agent-skills/skills/genomic-variant-interpretation/SKILL.md)|Reason about germline and somatic variant classification using ACMG/AMP 2015 and AMP/ASCO/CAP frameworks.|AWS HCLS|MIT-0|
|[gnomad-database](third_party/google-deepmind/science-skills/skills/gnomad_database/SKILL.md)|Query the Genome Aggregation Database (gnomAD).|DeepMind Science|Apache-2.0|
|[gnomad-graphql-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gnomad-graphql-skill/SKILL.md) ↗|Find variant records and interpretation in gnomad-graphql.|Life Sciences Research|Unspecified|
|[gnomad-graphql-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gnomad-graphql-skill/SKILL.md) ↗|Find variant records and interpretation in gnomad-graphql.|Life Sciences Databases|Provider terms|
|[ncbi_clinvar](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/ncbi_clinvar/SKILL.md) ↗|Use ncbi clinvar to explore variant records and interpretation.|VenusFactory2|VenusFactory NC|
|[rare-high-impact-variants](third_party/ClawBio/ClawBio/skills/rare-high-impact-variants/SKILL.md)|Count rare, high-impact loss-of-function variants carried in a VCF, annotated with molecular consequence and population allele frequency|ClawBio|MIT|
|[tooluniverse-acmg-variant-classification](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-acmg-variant-classification/SKILL.md)|Systematic ACMG/AMP germline variant classification with all 28 criteria (PVS1, PS1-4, PM1-6, PP1-5, BA1, BS1-4, BP1-7) for clinical significance.|ToolUniverse|Apache-2.0|
|[tooluniverse-cancer-variant-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cancer-variant-interpretation/SKILL.md)|Clinical interpretation of somatic cancer mutations for precision oncology.|ToolUniverse|Apache-2.0|
|[tooluniverse-regulatory-variant-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-regulatory-variant-analysis/SKILL.md)|Non-coding/regulatory variant interpretation, GWAS association lookup, eQTL evidence (GTEx), chromatin state (ENCODE), regulatory variant scoring (RegulomeDB, CADD), TF-binding disruption.|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-analysis/SKILL.md)|VCF and variant analysis, parsing, annotation, classification (synonymous, missense, frameshift, stop_gained), VAF filtering, coding vs non-coding categorization, multi-condition variant comparison.|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-functional-annotation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-functional-annotation/SKILL.md)|Functional annotation of protein variants — ProtVar structural/functional context, ClinVar clinical classifications, gnomAD population frequencies, CADD deleteriousness, ClinGen gene-disease validity, plus FAVOR one-call comprehensive GRCh38 annotation.|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-interpretation/SKILL.md)|Clinical variant interpretation from raw variant calls to ACMG-classified recommendations with structural impact analysis.|ToolUniverse|Apache-2.0|
|[tooluniverse-variant-to-mechanism](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-variant-to-mechanism/SKILL.md)|End-to-end variant-to-mechanism analysis — trace a variant (rsID/coordinates) through regulatory context, target gene(s), molecular pathway(s), and phenotypic consequences.|ToolUniverse|Apache-2.0|
|[variant-annotation](third_party/ClawBio/ClawBio/skills/variant-annotation/SKILL.md)|Annotate VCF variants with Ensembl VEP REST, ClinVar significance, gnomAD/population frequency context, and prioritized variant ranking.|ClawBio|MIT|
|[variant-calling](third_party/awslabs/hcls-agent-skills/skills/variant-calling/SKILL.md)|Germline and somatic short-variant calling pipeline for Illumina short-read data.|AWS HCLS|MIT-0|
|[vcf-annotator](third_party/ClawBio/ClawBio/skills/vcf-annotator/SKILL.md)|Annotate VCF variants with Ensembl VEP, ClinVar, and gnomAD.|ClawBio|MIT|
|[wes-clinical-report-en](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/wes-clinical-report-en/SKILL.md) ↗|Organize exome variant findings into an English report.|ClawBio|Proprietary|
|[wes-clinical-report-es](https://github.com/ClawBio/ClawBio/blob/42b83cff1476e39794f4ee3eb4fe61a49ed5a5c0/skills/wes-clinical-report-es/SKILL.md) ↗|Organize exome variant findings into a Spanish report.|ClawBio|Proprietary|

</details>

<details>
<summary><strong>Structural variants &amp; CNVs</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[cnv-acmg-classifier](third_party/ClawBio/ClawBio/skills/cnv-acmg-classifier/SKILL.md)|Classify structural variants / copy-number variants (deletions and duplications) using the ClinGen / ACMG 2019 (Riggs et al. 2020) point framework and return a five-tier classification with a per-section evidence trail.|ClawBio|MIT|
|[tooluniverse-structural-variant-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-structural-variant-analysis/SKILL.md)|Structural variant (SV) clinical interpretation: deletions, duplications, inversions, translocations, complex rearrangements.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Long reads &amp; pangenomes</strong> (1)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[pacsomatic](third_party/K-Dense-AI/scientific-agent-skills/skills/pacsomatic/SKILL.md)|Prepares and launches nf-core/pacsomatic matched tumor-normal PacBio HiFi genomics workflows from unaligned BAM inputs.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Nucleotide models</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[codonfm-embed](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-embed/SKILL.md)|Validate coding-sequence CSVs, extract public CodonFM/Encodon embeddings, and choose checkpoints for downstream property modeling.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[codonfm-finetune](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-finetune/SKILL.md)|Fine-tune public CodonFM Encodon checkpoints on labeled coding-sequence or coding-variant data using LoRA, head-only, or full fine-tuning.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[codonfm-score](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-score/SKILL.md)|Validate, prepare, or run public CodonFM Encodon masked-codon variant scoring and review compatibility of its scoring workflows.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[evo2-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/evo2-nim/SKILL.md)|Generate and analyze DNA sequences using NVIDIA's Evo 2 BioNeMo NIM microservice.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=genomics) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=genomics&rank=stars)

<a name="area-genetics"></a>

## Genetics & evolution

<details>
<summary><strong>GWAS &amp; fine mapping</strong> (29)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[biobankjapan-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biobankjapan-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in biobankjapan-phewas.|Life Sciences Research|Unspecified|
|[biobankjapan-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biobankjapan-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in biobankjapan-phewas.|Life Sciences Databases|Provider terms|
|[epigraphdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/epigraphdb-skill/SKILL.md) ↗|Find genetic associations with traits in epigraphdb.|Life Sciences Research|Unspecified|
|[epigraphdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/epigraphdb-skill/SKILL.md) ↗|Find genetic associations with traits in epigraphdb.|Life Sciences Databases|Provider terms|
|[fine-mapping](third_party/ClawBio/ClawBio/skills/fine-mapping/SKILL.md)|Statistical fine-mapping of GWAS loci using SuSiE and Approximate Bayes Factors to identify credible sets and posterior inclusion probabilities (PIPs) for causal variant discovery.|ClawBio|MIT|
|[finngen-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/finngen-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in finngen-phewas.|Life Sciences Research|Unspecified|
|[finngen-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/finngen-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in finngen-phewas.|Life Sciences Databases|Provider terms|
|[genebass-gene-burden-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/genebass-gene-burden-skill/SKILL.md) ↗|Find genetic associations with traits in genebass-gene-burden.|Life Sciences Research|Unspecified|
|[genebass-gene-burden-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/genebass-gene-burden-skill/SKILL.md) ↗|Find genetic associations with traits in genebass-gene-burden.|Life Sciences Databases|Provider terms|
|[gwas-catalog-region-fetch](third_party/ClawBio/ClawBio/skills/gwas-catalog-region-fetch/SKILL.md)|Fetch a region of GWAS summary statistics from the NHGRI-EBI GWAS Catalog harmonised collection via tabix-on-FTP.|ClawBio|MIT|
|[gwas-catalog-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gwas-catalog-skill/SKILL.md) ↗|Find genetic associations with traits in gwas-catalog.|Life Sciences Research|Unspecified|
|[gwas-catalog-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gwas-catalog-skill/SKILL.md) ↗|Find genetic associations with traits in gwas-catalog.|Life Sciences Databases|Provider terms|
|[gwas-lookup](third_party/ClawBio/ClawBio/skills/gwas-lookup/SKILL.md)|Federated variant lookup across 8 genomic databases — GWAS Catalog, Open Targets, PheWeb (UKB, FinnGen, BBJ), GTEx, and more.|ClawBio|MIT|
|[gwas-pipeline](third_party/ClawBio/ClawBio/skills/gwas-pipeline/SKILL.md)|End-to-end GWAS automation wrapping PLINK2 for genotype QC and REGENIE for two-step whole-genome regression association testing.|ClawBio|MIT|
|[gwas-prs](third_party/ClawBio/ClawBio/skills/gwas-prs/SKILL.md)|Calculate polygenic risk scores from DTC genetic data using the PGS Catalog|ClawBio|MIT|
|[gwas-sumstats-harmonize](third_party/ClawBio/ClawBio/skills/gwas-sumstats-harmonize/SKILL.md)|Harmonize GWAS summary statistics from any common format (GWAS-Catalog SSF, PLINK 1.9/2, REGENIE, METAL, BOLT, SAIGE) to one canonical table (SNP CHR BP EA NEA EAF BETA SE P N): column detection, BETA/SE/P derivation.|ClawBio|MIT|
|[locus-to-gene-mapper-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/locus-to-gene-mapper-skill/SKILL.md) ↗|Find genetic associations with traits in locus-to-gene-mapper.|Life Sciences Research|Unspecified|
|[snp-phewas](third_party/ClawBio/ClawBio/skills/snp-phewas/SKILL.md)|Variant PheWAS across three curated biobanks, Pan-UK Biobank, FinnGen R12 and the Million Veteran Program: one variant in, beta / SE / p / allele frequency for every outcome each biobank tested (nulls included), on one effect allele.|ClawBio|MIT|
|[tooluniverse-gene-disease-association](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-disease-association/SKILL.md)|Gene-disease association analysis across DisGeNET, OpenTargets, Monarch, OMIM, GenCC, Orphanet, Gene2Phenotype (G2P).|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-drug-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-drug-discovery/SKILL.md)|Transform GWAS signals into drug targets and repurposing opportunities.|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-finemapping](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-finemapping/SKILL.md)|Statistical fine-mapping of GWAS loci using credible sets (SuSiE, FINEMAP) and locus-to-gene scoring (Open Targets L2G).|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-snp-interpretation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-snp-interpretation/SKILL.md)|Interpret a single GWAS SNP across multiple databases — GWAS Catalog hits, LD/haplotype context, eQTL evidence, regulatory annotation, ClinVar pathogenicity, gnomAD frequency.|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-study-explorer](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-study-explorer/SKILL.md)|Compare GWAS studies, perform meta-analyses across cohorts, and assess signal replication.|ToolUniverse|Apache-2.0|
|[tooluniverse-gwas-trait-to-gene](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gwas-trait-to-gene/SKILL.md)|Discover causal genes for diseases/traits from GWAS data using Open Targets L2G (locus-to-gene) scoring — integrates eQTL, chromatin interaction, and distance evidence.|ToolUniverse|Apache-2.0|
|[tooluniverse-phewas](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-phewas/SKILL.md)|Cross-ancestry / cross-biobank phenome-wide association (PheWAS) and replication.|ToolUniverse|Apache-2.0|
|[tpmi-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/tpmi-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in tpmi-phewas.|Life Sciences Research|Unspecified|
|[tpmi-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/tpmi-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in tpmi-phewas.|Life Sciences Databases|Provider terms|
|[ukb-topmed-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ukb-topmed-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in ukb-topmed-phewas.|Life Sciences Research|Unspecified|
|[ukb-topmed-phewas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ukb-topmed-phewas-skill/SKILL.md) ↗|Find genetic associations with traits in ukb-topmed-phewas.|Life Sciences Databases|Provider terms|

</details>

<details>
<summary><strong>QTL &amp; colocalization</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[eqtl-catalogue-region-fetch](third_party/ClawBio/ClawBio/skills/eqtl-catalogue-region-fetch/SKILL.md)|Fetch a region of cis-eQTL summary statistics from EBI eQTL Catalogue v7+ via tabix-on-FTP.|ClawBio|MIT|
|[eqtl-catalogue-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eqtl-catalogue-skill/SKILL.md) ↗|Find gene expression and trait associations in eqtl-catalogue.|Life Sciences Research|Unspecified|
|[eqtl-catalogue-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/eqtl-catalogue-skill/SKILL.md) ↗|Find gene expression and trait associations in eqtl-catalogue.|Life Sciences Databases|Provider terms|
|[gtex-eqtl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gtex-eqtl-skill/SKILL.md) ↗|Find gene expression and trait associations in gtex-eqtl.|Life Sciences Research|Unspecified|
|[gtex-eqtl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/gtex-eqtl-skill/SKILL.md) ↗|Find gene expression and trait associations in gtex-eqtl.|Life Sciences Databases|Provider terms|
|[locuscompare-region-render](third_party/ClawBio/ClawBio/skills/locuscompare-region-render/SKILL.md)|Render a 4-panel regional LocusCompare diagnostic for one (lead variant, exposure study, outcome study) tuple - overlays GWAS Manhattan, QTL Manhattan, GENCODE gene track, and cross-trait scatter colored by LD r².|ClawBio|MIT|

</details>

<details>
<summary><strong>Polygenic risk</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ancestry-risk-profiler](third_party/ClawBio/ClawBio/skills/ancestry-risk-profiler/SKILL.md)|Infers genetic super-population ancestry from a 23andMe/AncestryDNA file and computes ancestry-stratified odds ratios with an exploratory Ancestry Elevation Score (AES) showing where ancestry-specific GWAS effect sizes diverge from European reference estimates.|ClawBio|MIT|
|[just-prs-mcp](third_party/ClawBio/ClawBio/skills/just-prs-mcp/SKILL.md)|Compute evidence-aware polygenic risk scores from a local VCF or WGS file through the validated just-prs engine and a pinned local just-prs MCP server.|ClawBio|MIT|
|[prs-abstain](third_party/ClawBio/ClawBio/skills/prs-abstain/SKILL.md)|Gates polygenic risk score percentiles on trait applicability, score integrity and ancestry transferability, withholding the percentile when it would be uninterpretable and attributing the error to individual SNPs.|ClawBio|MIT|
|[prs-applicability-gate](third_party/ClawBio/ClawBio/skills/prs-applicability-gate/SKILL.md)|Deterministic gate for ONE already-computed polygenic score result and ONE person: returns SUPPORTED (raw score, standardised score and reference percentile may be shown), RAW_ONLY (raw score only) or ABSTAIN (nothing).|ClawBio|MIT|
|[tooluniverse-polygenic-risk-score](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-polygenic-risk-score/SKILL.md)|Build and interpret polygenic risk scores (PRS) for complex diseases using GWAS summary statistics.|ToolUniverse|Apache-2.0|
|[wgs-prs](third_party/ClawBio/ClawBio/skills/wgs-prs/SKILL.md)|End-to-end WGS to polygenic risk score pipeline.|ClawBio|MIT|

</details>

<details>
<summary><strong>Mendelian randomization</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[mendelian-randomisation](third_party/ClawBio/ClawBio/skills/mendelian-randomisation/SKILL.md)|Two-sample Mendelian Randomisation from GWAS summary statistics with IVW, MR-Egger, weighted median/mode, and full sensitivity analysis (Cochran Q, Egger intercept, Steiger, F-statistic, leave-one-out).|ClawBio|MIT|
|[tooluniverse-mendelian-randomization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-mendelian-randomization/SKILL.md)|Mendelian randomization (MR) causal inference — does an exposure, risk factor, or biomarker CAUSALLY affect a disease/outcome, using genetic variants as instrumental variables (IEU OpenGWAS / EpiGraphDB MR-EvE).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Population genetics</strong> (10)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[archaic-introgression](third_party/ClawBio/ClawBio/skills/archaic-introgression/SKILL.md)|Detect Neanderthal and Denisovan introgression segments from modern human genomes|ClawBio|MIT|
|[claw-ancestry-pca](third_party/ClawBio/ClawBio/skills/claw-ancestry-pca/SKILL.md)|Ancestry decomposition PCA against the Simons Genome Diversity Project|ClawBio|MIT|
|[dnasp](third_party/ClawBio/ClawBio/skills/dnasp/SKILL.md)|Population genetics of pre-aligned DNA sequences or multi-sample VCFs using selected DnaSP 6 methods.|ClawBio|MIT|
|[equity-scorer](third_party/ClawBio/ClawBio/skills/equity-scorer/SKILL.md)|Compute HEIM diversity and equity metrics from VCF or ancestry data.|ClawBio|MIT|
|[ld-1000g-region-compute](third_party/ClawBio/ClawBio/skills/ld-1000g-region-compute/SKILL.md)|Compute pairwise r² between a lead variant and every variant in a window using the 1000 Genomes Phase 3 GRCh38 reference panel, ancestry-stratified.|ClawBio|MIT|
|[onekgpd](third_party/K-Dense-AI/scientific-agent-skills/skills/onekgpd/SKILL.md)|Queries the 1000 Genomes Project dataset (3,202 whole-genome-sequenced individuals, GRCh38) at the level of individual participants.|K-Dense AI|MIT|
|[recombinator](third_party/ClawBio/ClawBio/skills/recombinator/SKILL.md)|Produce offspring genomes from parent pairs via meiotic recombination, mutation, and clinical evaluation|ClawBio|MIT|
|[tooluniverse-population-genetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-population-genetics/SKILL.md)|Population genetics analysis — allele frequencies (gnomAD, 1000 Genomes), Hardy-Weinberg equilibrium testing, Fst between populations, GWAS associations, evolutionary constraint scores.|ToolUniverse|Apache-2.0|
|[tooluniverse-population-genetics-1000genomes](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-population-genetics-1000genomes/SKILL.md)|Population genetics using the 1000 Genomes Project (IGSR) — superpopulation/population search, sample metadata, variant frequencies across AFR/AMR/EAS/EUR/SAS, ancestry-specific analyses.|ToolUniverse|Apache-2.0|
|[ukb-navigator](third_party/ClawBio/ClawBio/skills/ukb-navigator/SKILL.md)|Semantic search across UK Biobank's 12,000+ data fields and publications — find the right variables for your research question.|ClawBio|MIT|

</details>

<details>
<summary><strong>Phylogeny &amp; comparative genomics</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[etetoolkit](third_party/K-Dense-AI/scientific-agent-skills/skills/etetoolkit/SKILL.md)|Parse, compare and visualize phylogenetic trees.|K-Dense AI|GPL-3.0-or-later|
|[fastreer](third_party/ClawBio/ClawBio/skills/fastreer/SKILL.md)|Compare phylogenetic distance matrices and trees from existing VCF or FASTA files.|ClawBio|GPL-3.0|
|[phylogenetics](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/phylogenetics/SKILL.md) ↗|Compare sequence alignments and interpret evolutionary trees.|K-Dense AI|Unspecified|
|[phylogenetics-builder](third_party/ClawBio/ClawBio/skills/phylogenetics-builder/SKILL.md)|End-to-end ML phylogenetic tree inference — MSA, trimming, ModelFinder, IQ-TREE2/RAxML-NG.|ClawBio|MIT|
|[tooluniverse-comparative-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-comparative-genomics/SKILL.md)|Cross-species gene comparison and ortholog analysis.|ToolUniverse|Apache-2.0|
|[tooluniverse-phylogenetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-phylogenetics/SKILL.md)|Phylogenetic analysis, de novo multiple sequence alignment (Clustal Omega/MUSCLE/MAFFT via EBI_msa_align) and neighbour-joining/UPGMA tree building (EBI_build_phylogenetic_tree) from your own sequences, plus tree analysis, treeness.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Rare disease genetics</strong> (3)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[rare-disease-rnaseq](third_party/ClawBio/ClawBio/skills/rare-disease-rnaseq/SKILL.md)|Blood RNA-seq expression-outlier detection for rare-disease diagnostics.|ClawBio|MIT|
|[tooluniverse-rare-disease-diagnosis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-rare-disease-diagnosis/SKILL.md)|Rare disease differential diagnosis from patient phenotype — HPO term matching to candidate diseases (Orphanet, OMIM), gene panel prioritization, ACMG variant interpretation, and structure-based variant analysis.|ToolUniverse|Apache-2.0|
|[tooluniverse-rare-disease-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-rare-disease-genomics/SKILL.md)|Rare disease genomics — disease identification (Orphanet), causative gene discovery, gene-disease validity (GenCC), variant interpretation (ClinVar), and translational research (ClinicalTrials.gov, drug repurposing for orphans).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Pharmacogenomics</strong> (7)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[clinpgx](third_party/ClawBio/ClawBio/skills/clinpgx/SKILL.md)|Query the ClinPGx API for pharmacogenomic gene-drug data, clinical annotations, CPIC guidelines, and FDA drug labels|ClawBio|MIT|
|[drug-photo](third_party/ClawBio/ClawBio/skills/drug-photo/SKILL.md)|Medication photo to personalised PGx dosage card via Claude vision — snap a pill, get genotype-informed guidance|ClawBio|MIT|
|[nutrigx](third_party/ClawBio/ClawBio/skills/nutrigx/SKILL.md)|Personalised nutrition report from consumer genetic data (23andMe, AncestryDNA, VCF) — interrogates nutritionally-relevant SNPs and generates actionable dietary guidance, all computed locally.|ClawBio|MIT|
|[pharmgkb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pharmgkb-skill/SKILL.md) ↗|Find pharmacogenomic evidence in pharmgkb.|Life Sciences Research|Unspecified|
|[pharmgkb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pharmgkb-skill/SKILL.md) ↗|Find pharmacogenomic evidence in pharmgkb.|Life Sciences Databases|Provider terms|
|[pharmgx-reporter](third_party/ClawBio/ClawBio/skills/pharmgx-reporter/SKILL.md)|Pharmacogenomic report from DTC genetic data (23andMe/AncestryDNA) — 12 genes, 31 SNPs, 51 drugs|ClawBio|MIT|
|[tooluniverse-pharmacogenomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pharmacogenomics/SKILL.md)|Pharmacogenomics (PGx) research — drug-gene interactions (CPIC, PharmGKB), CPIC dosing guidelines, variant-drug-response associations, ethnic-allele-frequency considerations, and metabolizer-status scoring.|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=genetics) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=genetics&rank=stars)

<a name="area-transcriptomics"></a>

## RNA & epigenomics

<details>
<summary><strong>RNA-seq &amp; differential expression</strong> (12)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bulk-rnaseq](third_party/ssinder/bioinformatics-agent-skills/skills/bulk-rnaseq/SKILL.md)|Compare expression between groups using bulk RNA-seq counts.|Bioinformatics Agent|MIT|
|[bulk-rnaseq](third_party/K-Dense-AI/scientific-agent-skills/skills/bulk-rnaseq/SKILL.md)|Prepares bulk RNA-seq FASTQ, Salmon, STAR or featureCounts output for gene-level differential expression.|K-Dense AI|MIT|
|[de-summary](third_party/ClawBio/ClawBio/skills/de-summary/SKILL.md)|Summarise pre-computed differential expression results with ranked gene lists, biological themes, and publication-ready interpretation.|ClawBio|MIT|
|[diff-visualizer](third_party/ClawBio/ClawBio/skills/diff-visualizer/SKILL.md)|Rich downstream visualisation and reporting for bulk RNA-seq differential expression and scRNA marker/contrast outputs.|ClawBio|MIT|
|[nfcore-rnaseq-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-rnaseq-wrapper/SKILL.md)|Wrapper skill for running nf-core/rnaseq bulk RNA-seq preprocessing from FASTQ or BAM inputs with strict preflight, reproducibility outputs, and downstream handoff to ClawBio bulk RNA-seq DE skills.|ClawBio|MIT|
|[ngs-bulk-rnaseq](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bulk-rnaseq/SKILL.md) ↗|Review bulk rnaseq for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-bulk-rnaseq-counts-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bulk-rnaseq-counts-qc/SKILL.md) ↗|Review bulk rnaseq counts qc for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-bulk-rnaseq-differential-expression](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-bulk-rnaseq-differential-expression/SKILL.md) ↗|Review bulk rnaseq differential expression for sequencing studies.|NGS Analysis|Unspecified|
|[pydeseq2](third_party/K-Dense-AI/scientific-agent-skills/skills/pydeseq2/SKILL.md)|Performs bulk RNA-seq differential expression analysis with PyDESeq2, including count validation, formula designs, explicit contrasts, Wald tests, FDR correction, coefficient-matched LFC shrinkage, and result visualization.|K-Dense AI|MIT|
|[rna-seq-analysis](third_party/awslabs/hcls-agent-skills/skills/rna-seq-analysis/SKILL.md)|Bulk RNA-seq analysis pipeline covering alignment (STAR), quantification (Salmon, featureCounts), and differential expression (DESeq2).|AWS HCLS|MIT-0|
|[rnaseq-de](third_party/ClawBio/ClawBio/skills/rnaseq-de/SKILL.md)|Differential expression analysis for bulk RNA-seq and pseudo-bulk count matrices with QC, PCA, and contrast testing.|ClawBio|MIT|
|[tooluniverse-rnaseq-deseq2](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-rnaseq-deseq2/SKILL.md)|RNA-seq differential expression analysis with DESeq2, edgeR, and limma-voom — DEG lists, fold changes, dispersion estimation, design formulas including covariates, multi-condition contrasts, and Venn-set operations across groups.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Splicing &amp; transcripts</strong> (1)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[gi-splice](third_party/ClawBio/ClawBio/skills/gi-splice/SKILL.md)|Detect splice donor and acceptor sites in DNA sequences using the Genomic Intelligence G0 BigBird transformer, via the hosted /v1/tasks/splice/predict API.|ClawBio|MIT|

</details>

<details>
<summary><strong>RNA structure &amp; ncRNA</strong> (5)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[nfcore-rnastructurome-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-rnastructurome-wrapper/SKILL.md)|Wrapper skill for running nf-core/rnastructurome — chemical-probing RNA structure analysis (SHAPE/DMS, RT-stop/MaP readout) from FASTQ to per-base reactivity, secondary-structure predictions, and 2D diagrams.|ClawBio|MIT|
|[oligonucleotides](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/oligonucleotides/SKILL.md)|Design small interfering RNA and antisense oligonucleotide sequences against a transcript, and screen them for the failure modes specific to nucleic-acid drugs.|K-Dense · Drug Discovery|MIT|
|[rnacentral-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rnacentral-skill/SKILL.md) ↗|Find RNA sequences in rnacentral.|Life Sciences Research|Unspecified|
|[rnacentral-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/rnacentral-skill/SKILL.md) ↗|Find RNA sequences in rnacentral.|Life Sciences Databases|Provider terms|
|[tooluniverse-noncoding-rna](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-noncoding-rna/SKILL.md)|Non-coding RNA analysis — miRNAs (miRBase, miRDB targets), lncRNAs (LNCipedia, RNAcentral), circRNAs, snoRNAs, and other ncRNA classes.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Tissue expression</strong> (15)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[arrayexpress-fetch](third_party/ClawBio/ClawBio/skills/arrayexpress-fetch/SKILL.md)|Query metadata and download data from ArrayExpress, EMBL-EBI's functional genomics collection, now hosted inside BioStudies.|ClawBio|MIT|
|[bgee-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bgee-skill/SKILL.md) ↗|Find gene expression across tissues in bgee.|Life Sciences Research|Unspecified|
|[bgee-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bgee-skill/SKILL.md) ↗|Find gene expression across tissues in bgee.|Life Sciences Databases|Provider terms|
|[biostudies-arrayexpress-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biostudies-arrayexpress-skill/SKILL.md) ↗|Find gene expression across tissues in biostudies-arrayexpress.|Life Sciences Research|Unspecified|
|[biostudies-arrayexpress-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biostudies-arrayexpress-skill/SKILL.md) ↗|Find gene expression across tissues in biostudies-arrayexpress.|Life Sciences Databases|Provider terms|
|[celltype-specificity-profiler](third_party/ClawBio/ClawBio/skills/celltype-specificity-profiler/SKILL.md)|Given a gene and a single-cell atlas, compute how cell-type-specific its expression is — the tau specificity index, Sarle's expression bimodality coefficient, and the cell types that drive the signal; a pure analytic transform that chains downstream of scrna-embedding.|ClawBio|MIT|
|[geo-fetch](third_party/ClawBio/ClawBio/skills/geo-fetch/SKILL.md)|Query metadata and download data from the NCBI Gene Expression Omnibus (GEO).|ClawBio|MIT|
|[gi-expression](third_party/ClawBio/ClawBio/skills/gi-expression/SKILL.md)|Predict tissue / cell-type expression (log TPM + TPM) from 9,198–500,000 bp of DNA around a TSS, at least 4,599 bp each side (anything but exactly 9,198 bp needs --tss-index) using the Genomic Intelligence G0 Expression model.|ClawBio|MIT|
|[gtex-database](third_party/google-deepmind/science-skills/skills/gtex_database/SKILL.md)|Use when you want to retrieve quantitative RNA expression data and variant eQTL information from the GTEx (Genotype-Tissue Expression) Project across 54 non-diseased tissue sites.|DeepMind Science|Apache-2.0|
|[hpa_expression_context](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/hpa_expression_context/SKILL.md) ↗|Use hpa expression context to explore gene expression across tissues.|VenusFactory2|VenusFactory NC|
|[human-protein-atlas-database](third_party/google-deepmind/science-skills/skills/human_protein_atlas_database/SKILL.md)|Use when you want to retrieve semi-quantitative protein expression and spatial localisation data from the Human Protein Atlas (HPA).|DeepMind Science|Apache-2.0|
|[human-protein-atlas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/human-protein-atlas-skill/SKILL.md) ↗|Find gene expression across tissues in human-protein-atlas.|Life Sciences Research|Unspecified|
|[human-protein-atlas-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/human-protein-atlas-skill/SKILL.md) ↗|Find gene expression across tissues in human-protein-atlas.|Life Sciences Databases|Provider terms|
|[tooluniverse-expression-data-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-expression-data-retrieval/SKILL.md)|Retrieve gene expression and omics datasets from ArrayExpress and BioStudies with gene disambiguation and quality assessment.|ToolUniverse|Apache-2.0|
|[xena-tcga-gene-query](third_party/ClawBio/ClawBio/skills/xena-tcga-gene-query/SKILL.md)|Query TCGA tumor biology through the ucscxenatoolspy API.|ClawBio|MIT|

</details>

<details>
<summary><strong>ATAC-seq &amp; ChIP-seq</strong> (7)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[deeptools](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/deeptools/SKILL.md) ↗|Summarize sequencing coverage and plot genomic signal profiles.|K-Dense AI|BSD|
|[encode-ccres-database](third_party/google-deepmind/science-skills/skills/encode_ccres_database/SKILL.md)|Query the ENCODE Registry of cis-Regulatory Elements (cCREs) via the SCREEN GraphQL API, or make custom queries to the ENCODE Portal REST API for experiments and files (ChIP-seq peaks, etc.).|DeepMind Science|Apache-2.0|
|[encode-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/encode-skill/SKILL.md) ↗|Find functional genomic data in encode.|Life Sciences Research|Unspecified|
|[encode-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/encode-skill/SKILL.md) ↗|Find functional genomic data in encode.|Life Sciences Databases|Provider terms|
|[ngs-atacseq-peaks-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-atacseq-peaks-qc/SKILL.md) ↗|Review atacseq peaks qc for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-chip-cutrun-peaks-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-chip-cutrun-peaks-qc/SKILL.md) ↗|Review chip cutrun peaks qc for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-epigenomics-peaks](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-epigenomics-peaks/SKILL.md) ↗|Review epigenomics peaks for sequencing studies.|NGS Analysis|Unspecified|

</details>

<details>
<summary><strong>Chromatin &amp; gene regulation</strong> (15)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[alphagenome](third_party/K-Dense-AI/scientific-agent-skills/skills/alphagenome/SKILL.md)|Compare predicted regulatory effects of variants with AlphaGenome and its atlas.|K-Dense AI|MIT|
|[alphagenome-atlas-website-links](third_party/google-deepmind/science-skills/skills/alphagenome_atlas_website_links/SKILL.md)|Constructs deep-links and URLs for the AlphaGenome Atlas website.|DeepMind Science|Apache-2.0|
|[alphagenome-single-variant-analysis](third_party/google-deepmind/science-skills/skills/alphagenome_single_variant_analysis/SKILL.md)|Analyzes genetic variant effects on gene expression (RNA-seq), chromatin accessibility (DNASE), histone marks (ChIP), and transcription factors using the AlphaGenome API.|DeepMind Science|Apache-2.0|
|[alphagenome-variant-impact-score](third_party/google-deepmind/science-skills/skills/alphagenome_variant_impact_score/SKILL.md)|Score, annotate, and analyze the functional impact of genetic variants using AlphaGenome Variant Impact (AVI) scores.|DeepMind Science|Apache-2.0|
|[arboreto](third_party/K-Dense-AI/scientific-agent-skills/skills/arboreto/SKILL.md)|Infer regulatory networks from gene expression matrices.|K-Dense AI|BSD-3-Clause|
|[gi-chromatin](third_party/ClawBio/ClawBio/skills/gi-chromatin/SKILL.md)|Predict chromatin state — histone marks, DNase, TF binding — across 919 tracks (DeepSEA-style) for DNA sequences, via the hosted Genomic Intelligence /v1/tasks/chromatin/predict API.|ClawBio|MIT|
|[gi-enhancer](third_party/ClawBio/ClawBio/skills/gi-enhancer/SKILL.md)|Predict enhancer activity in DNA sequences using the Genomic Intelligence G0 DeepSTARR model, via the hosted /v1/tasks/enhancer/predict API.|ClawBio|MIT|
|[gi-promoter](third_party/ClawBio/ClawBio/skills/gi-promoter/SKILL.md)|Detect promoter regions in DNA sequences using the Genomic Intelligence G0 transformer (GENA-LM BERT Large), via the hosted /v1/tasks/promoter/predict API.|ClawBio|MIT|
|[gtars](third_party/K-Dense-AI/scientific-agent-skills/skills/gtars/SKILL.md)|Supports Gtars for local genomic interval models and set algebra, overlaps and counts, consensus and coverage, tokenization, fragment processing, and refget/BEDbase planning across Python, Rust, and the CLI.|K-Dense AI|MIT|
|[jaspar-database](third_party/google-deepmind/science-skills/skills/jaspar_database/SKILL.md)|Query the JASPAR database for Transcription Factor (TF) binding profiles.|DeepMind Science|Apache-2.0|
|[tooluniverse-epigenomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-epigenomics/SKILL.md)|Genomics and epigenomics analysis: DNA methylation (CpG, 5mC, 5hmC, bisulfite, RRBS), m6A RNA modification (MeRIP-seq), ChIP-seq peaks, ATAC-seq accessibility, histone modifications, chromatin state, multi-omics integration.|ToolUniverse|Apache-2.0|
|[tooluniverse-epigenomics-chromatin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-epigenomics-chromatin/SKILL.md)|Histone-modification ChIP-seq, ATAC-seq accessibility, chromatin state, and TF binding analysis from ENCODE, Roadmap Epigenomics, ChIP-Atlas.|ToolUniverse|Apache-2.0|
|[tooluniverse-gene-regulatory-networks](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-regulatory-networks/SKILL.md)|Gene regulatory network analysis — TF-target inference (JASPAR motifs, ChIP-seq), motif scanning, eQTL integration, perturbation evidence (knockout/overexpression).|ToolUniverse|Apache-2.0|
|[tooluniverse-regulatory-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-regulatory-genomics/SKILL.md)|Transcription factor binding, cis-regulatory elements (cCREs), chromatin accessibility, and regulatory annotation using JASPAR (motifs), UniBind, ENCODE (cCREs, ChIP-seq), RegulomeDB (regulatory variant scoring), UCSC.|ToolUniverse|Apache-2.0|
|[unibind-database](third_party/google-deepmind/science-skills/skills/unibind_database/SKILL.md)|Queries the UniBind database for experimentally validated transcription factor (TF) binding sites.|DeepMind Science|Apache-2.0|

</details>

<details>
<summary><strong>Methylation</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[claw-methylation-cycle](third_party/ClawBio/ClawBio/skills/claw-methylation-cycle/SKILL.md)|Methylation cycle analysis — enzymatic activity profiles, Net Methylation Capacity, BH4 axis estimates, compound heterozygosity detection from SNP genotype data.|ClawBio|MIT|
|[methylation-clock](third_party/ClawBio/ClawBio/skills/methylation-clock/SKILL.md)|Compute epigenetic age from DNA methylation arrays using PyAging clocks from GEO accessions or local files.|ClawBio|MIT|

</details>

[3D genome & Hi-C](https://llm4bio.github.io/skills/?tag=chrom3d) · 1 entries filed under other tasks.

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=transcriptomics) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=transcriptomics&rank=stars)

<a name="area-cells"></a>

## Single cell & spatial

<details>
<summary><strong>Single-cell QC &amp; integration</strong> (20)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[anndata](third_party/K-Dense-AI/scientific-agent-skills/skills/anndata/SKILL.md)|Store single-cell matrices, annotations and embeddings in AnnData.|K-Dense AI|BSD-3-Clause|
|[cellxgene-census](third_party/K-Dense-AI/scientific-agent-skills/skills/cellxgene-census/SKILL.md)|Queries the CZ CELLxGENE Census programmatically for versioned public single-cell and spatial transcriptomics data.|K-Dense AI|MIT|
|[cellxgene-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cellxgene-skill/SKILL.md) ↗|Find single-cell expression datasets in cellxgene.|Life Sciences Research|Unspecified|
|[cellxgene-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cellxgene-skill/SKILL.md) ↗|Find single-cell expression datasets in cellxgene.|Life Sciences Databases|Provider terms|
|[nfcore-scrnaseq-wrapper](third_party/ClawBio/ClawBio/skills/nfcore-scrnaseq-wrapper/SKILL.md)|Wrapper skill for running nf-core/scrnaseq 4.1.0 upstream single-cell RNA-seq preprocessing from FASTQ with strict preflight, reproducibility outputs, and downstream handoff to ClawBio scRNA skills.|ClawBio|MIT|
|[ngs-scrna-seq](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-scrna-seq/SKILL.md) ↗|Review scrna seq for sequencing studies.|NGS Analysis|Unspecified|
|[scanpy](third_party/K-Dense-AI/scientific-agent-skills/skills/scanpy/SKILL.md)|Check quality, cluster cells and compare single-cell expression profiles.|K-Dense AI|BSD-3-Clause|
|[scrna-embedding](third_party/ClawBio/ClawBio/skills/scrna-embedding/SKILL.md)|Local scVI/scANVI-based single-cell latent embedding and batch-aware integration from raw-count .h5ad or 10x Matrix Market input, with stable integrated AnnData export for downstream latent analysis.|ClawBio|MIT|
|[scrna-embedding-audit](third_party/ClawBio/ClawBio/skills/scrna-embedding-audit/SKILL.md)|Score one or more single-cell embeddings stored in an h5ad (obsm) against cell-type labels and batch with scIB-style metrics, compute a PCA baseline from the same cells' raw counts in the same run.|ClawBio|MIT|
|[scrna-orchestrator](third_party/ClawBio/ClawBio/skills/scrna-orchestrator/SKILL.md)|Local Scanpy pipeline for single-cell RNA-seq QC, optional doublet detection, clustering, marker discovery, optional CellTypist annotation, optional latent downstream mode from integrated.h5ad/X_scvi.|ClawBio|MIT|
|[scrna-seq-pipeline](third_party/awslabs/hcls-agent-skills/skills/scrna-seq-pipeline/SKILL.md)|Scanpy-based single-cell RNA-seq analysis pipeline covering loading (10X, h5ad), QC, normalization, HVG selection, PCA/UMAP, Leiden clustering, differential expression, and batch correction (Harmony, scVI).|AWS HCLS|MIT-0|
|[scrna-seq-qc](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/scrna-seq-qc/SKILL.md) ↗|Review scrna seq qc for sequencing studies.|NGS Analysis|Unspecified|
|[scvelo](third_party/K-Dense-AI/scientific-agent-skills/skills/scvelo/SKILL.md)|Estimate RNA velocity from spliced and unspliced transcript counts.|K-Dense AI|BSD-3-Clause|
|[scvi-tools](third_party/K-Dense-AI/scientific-agent-skills/skills/scvi-tools/SKILL.md)|Integrate single-cell datasets and compare latent representations.|K-Dense AI|BSD-3-Clause|
|[scvi-tools](third_party/anthropics/knowledge-work-plugins/bio-research/skills/scvi-tools/SKILL.md)|Deep learning for single-cell analysis using scvi-tools.|Anthropic|Apache-2.0|
|[single-cell-rna-qc](third_party/anthropics/knowledge-work-plugins/bio-research/skills/single-cell-rna-qc/SKILL.md)|Check detected genes, read counts and mitochondrial fractions in single-cell RNA-seq data.|Anthropic|Apache-2.0|
|[single-cell-rnaseq](third_party/ssinder/bioinformatics-agent-skills/skills/single-cell-rnaseq/SKILL.md)|Assess single-cell RNA-seq quality and examine cell clusters.|Bioinformatics Agent|MIT|
|[tooluniverse-scvi-tools](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-scvi-tools/SKILL.md)|Deep learning for single-cell omics using scvi-tools, probabilistic (VAE-based) batch correction and integration with scVI, semi-supervised integration and label transfer with scANVI, CITE-seq RNA+protein joint modeling with totalVI.|ToolUniverse|Apache-2.0|
|[tooluniverse-single-cell](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-single-cell/SKILL.md)|Single-cell RNA-seq analysis with scanpy/anndata — h5ad data loading, scRNA-seq quality control and QC gating (n_genes_by_counts, total_counts, mitochondrial percent / pct_counts_mt, pct_counts_ribo, doublet detection with Scrublet/scDblFinder, ambient RNA / SoupX awareness, empty-droplet filtering, MAD-based thresholds), normalization, dimensionality reduction (PCA, UMAP, t-SNE), clustering…|ToolUniverse|Apache-2.0|
|[trajectory-analysis](third_party/awslabs/hcls-agent-skills/skills/trajectory-analysis/SKILL.md)|Single-cell trajectory inference pipeline covering diffusion pseudotime (DPT), PAGA, RNA velocity with scVelo, and fate mapping with CellRank.|AWS HCLS|MIT-0|

</details>

<details>
<summary><strong>Clustering &amp; cell annotation</strong> (1)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[cell-type-annotation](third_party/awslabs/hcls-agent-skills/skills/cell-type-annotation/SKILL.md)|Generate code to assign cell type labels to single-cell RNA-seq clusters using CellTypist, SingleR, marker-based annotation, or reference label transfer (scANVI/ingest).|AWS HCLS|MIT-0|

</details>

[Trajectories & RNA velocity](https://llm4bio.github.io/skills/?tag=traj) · 2 entries filed under other tasks.

[Cell communication](https://llm4bio.github.io/skills/?tag=talk) · 1 entries filed under other tasks.

<details>
<summary><strong>Spatial omics</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[deepspot-m](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/deepspot-m/SKILL.md) ↗|Review spatial expression patterns predicted from histology.|K-Dense AI|Noncommercial|
|[deepspot-m](third_party/ClawBio/ClawBio/skills/deepspot-m/SKILL.md)|Transcriptome-wide virtual spatial transcriptomics from H&amp;E histology with DeepSpot-M.|ClawBio|MIT|
|[marker-dominance-mapper](third_party/ClawBio/ClawBio/skills/marker-dominance-mapper/SKILL.md)|Deterministic marker-dominance region mapping from local spot-count CSVs|ClawBio|MIT|
|[spatial-transcriptomics](third_party/ClawBio/ClawBio/skills/spatial-transcriptomics/SKILL.md)|Analyse 10x Visium spatial transcriptomics: SpaceRanger outs or spatial h5ad in, then QC, Leiden clustering, Wilcoxon markers, Moran's I, neighbourhood enrichment and co-occurrence in one local report.|ClawBio|MIT|
|[tooluniverse-spatial-omics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-spatial-omics-analysis/SKILL.md)|Spatial multi-omics interpretation pipeline.|ToolUniverse|Apache-2.0|
|[tooluniverse-spatial-transcriptomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-spatial-transcriptomics/SKILL.md)|Spatial transcriptomics analysis — Visium, MERFISH, seqFISH, Slide-seq.|ToolUniverse|Apache-2.0|

</details>

[Single-cell multi-omics](https://llm4bio.github.io/skills/?tag=scmulti) · 3 entries filed under other tasks.

<details>
<summary><strong>Flow cytometry</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[flowio](third_party/K-Dense-AI/scientific-agent-skills/skills/flowio/SKILL.md)|Read and write flow cytometry data and metadata in FCS files.|K-Dense AI|BSD-3-Clause|
|[flowkit](third_party/K-Dense-AI/scientific-agent-skills/skills/flowkit/SKILL.md)|Analyzes flow cytometry data with FlowKit, including spillover compensation, logicle and biexponential transforms, hierarchical gating, GatingML strategies, and supported FlowJo 10 workspaces.|K-Dense AI|MIT|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=cells) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=cells&rank=stars)

<a name="area-omics"></a>

## Proteomics & metabolites

<details>
<summary><strong>Proteomics</strong> (13)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[affinity-proteomics](third_party/ClawBio/ClawBio/skills/affinity-proteomics/SKILL.md)|Unified analysis pipeline for affinity-based proteomics platforms — Olink (PEA, NPX) and SomaLogic SomaScan (SOMAmer, RFU).|ClawBio|MIT|
|[pride-fetch](third_party/ClawBio/ClawBio/skills/pride-fetch/SKILL.md)|Query metadata and download data from the PRIDE Archive, EMBL-EBI's proteomics identifications database, via the PRIDE Archive REST API v3.|ClawBio|MIT|
|[pride-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pride-skill/SKILL.md) ↗|Find proteomics studies in pride.|Life Sciences Research|Unspecified|
|[pride-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pride-skill/SKILL.md) ↗|Find proteomics studies in pride.|Life Sciences Databases|Provider terms|
|[proteomexchange-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/proteomexchange-skill/SKILL.md) ↗|Find proteomics studies in proteomexchange.|Life Sciences Research|Unspecified|
|[proteomexchange-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/proteomexchange-skill/SKILL.md) ↗|Find proteomics studies in proteomexchange.|Life Sciences Databases|Provider terms|
|[proteomics-clock](third_party/ClawBio/ClawBio/skills/proteomics-clock/SKILL.md)|Compute organ-specific biological age from Olink proteomic data using Goeminne et al. (2025) elastic net aging clocks.|ClawBio|MIT|
|[proteomics-de](third_party/ClawBio/ClawBio/skills/proteomics-de/SKILL.md)|Differential expression analysis for label-free quantitative (LFQ) intensity data with standard MaxQuant and DIA-NN output.|ClawBio|MIT|
|[pyopenms](third_party/K-Dense-AI/scientific-agent-skills/skills/pyopenms/SKILL.md)|Process mass spectra and inspect proteomics features.|K-Dense AI|BSD-3-Clause|
|[quantitative-proteomics](third_party/awslabs/hcls-agent-skills/skills/quantitative-proteomics/SKILL.md)|Reason about quantitative proteomics experiment design and data analysis strategy.|AWS HCLS|MIT-0|
|[tooluniverse-proteomics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-proteomics-analysis/SKILL.md)|Mass-spec proteomics analysis — protein identification, quantification (LFQ, TMT, iTRAQ), differential expression (tumor vs normal, treatment vs control), PTM identification, and pathway enrichment on protein lists.|ToolUniverse|Apache-2.0|
|[tooluniverse-proteomics-data-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-proteomics-data-retrieval/SKILL.md)|Find and retrieve proteomics datasets from MassIVE, ProteomeXchange, PRIDE Archive, and the NCI Proteomics Data Commons (PDC).|ToolUniverse|Apache-2.0|
|[ukb-ppp-region-fetch](third_party/ClawBio/ClawBio/skills/ukb-ppp-region-fetch/SKILL.md)|Fetch a regional slice of plasma pQTL summary statistics from the UK Biobank Pharma Proteomics Project (UKB-PPP; Sun 2023 Nature) for a specific (protein, ancestry) measurement.|ClawBio|MIT|

</details>

<details>
<summary><strong>Mass spectrometry</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[characterization-curation](third_party/ESRShbb/MedChemSkills/skills/characterization-curation/SKILL.md)|Curate chemical characterization evidence across NMR, IR, HRMS, HPLC and experiment records, preserving sample identity, batch provenance, selected sources and gaps.|MedChemSkills|MIT|
|[matchms](third_party/K-Dense-AI/scientific-agent-skills/skills/matchms/SKILL.md)|Processes, cleans, compares, and searches tandem mass spectra with matchms.|K-Dense AI|Apache-2.0|
|[nmrglue](third_party/K-Dense-AI/scientific-agent-skills/skills/nmrglue/SKILL.md)|Processes calibrated one-dimensional complex NMR free-induction decays with nmrglue into phased spectra, peak candidates, and signed integration regions.|K-Dense AI|MIT|
|[spectrum-atlas](third_party/ESRShbb/MedChemSkills/skills/spectrum-atlas/SKILL.md)|Assemble reviewed NMR, IR, HRMS, HPLC and record images into an editable one-image-per-page Word atlas for supporting information or archiving.|MedChemSkills|MIT|

</details>

<details>
<summary><strong>PTMs &amp; glycans</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[tooluniverse-glycobiology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-glycobiology/SKILL.md)|Glycobiology and glycomics research using GlyGen, glycan structure lookup by GlyTouCan accession, glycan search by mass/monosaccharide-count/type, glycoprotein glycosylation profiles by UniProt accession.|ToolUniverse|Apache-2.0|
|[tooluniverse-protein-modification-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-protein-modification-analysis/SKILL.md)|Post-translational modification (PTM) analysis — phosphorylation, ubiquitination, acetylation, glycosylation, methylation.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Metabolomics &amp; lipidomics</strong> (7)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[hmdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/hmdb-skill/SKILL.md) ↗|Find metabolites and metabolomics studies in hmdb.|Life Sciences Research|Unspecified|
|[metabolights-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/metabolights-skill/SKILL.md) ↗|Find metabolites and metabolomics studies in metabolights.|Life Sciences Research|Unspecified|
|[metabolights-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/metabolights-skill/SKILL.md) ↗|Find metabolites and metabolomics studies in metabolights.|Life Sciences Databases|Provider terms|
|[tooluniverse-lipidomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-lipidomics/SKILL.md)|Lipid analysis and lipid-disease associations using LIPID MAPS classification, HMDB metabolite data, KEGG/Reactome lipid pathways (sphingolipid, eicosanoid, steroid, fatty acid), and PubChem chemical info.|ToolUniverse|Apache-2.0|
|[tooluniverse-metabolomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metabolomics/SKILL.md)|Metabolomics research — metabolite identification, study analysis, and database searches across HMDB, MetaboLights, Metabolomics Workbench, KEGG.|ToolUniverse|Apache-2.0|
|[tooluniverse-metabolomics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metabolomics-analysis/SKILL.md)|Analyze metabolomics data end-to-end — metabolite identification, quantification (TIC normalization, batch correction), differential analysis, and pathway interpretation.|ToolUniverse|Apache-2.0|
|[tooluniverse-metabolomics-pathway](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metabolomics-pathway/SKILL.md)|Metabolomics pathway analysis — metabolite identification (HMDB, KEGG, ChEBI), pathway mapping (Reactome, KEGG, MetaCyc), disease associations, enzyme/gene linkage.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Metabolic flux</strong> (3)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[13c-metabolic-flux](third_party/K-Dense-AI/scientific-agent-skills/skills/13c-metabolic-flux/SKILL.md)|Estimates intracellular metabolic fluxes from steady-state carbon-13 isotope-tracing measurements using validated atom maps, mfapy isotope simulation, constrained multistart fitting, and flux-profile diagnostics.|K-Dense AI|MIT|
|[cobrapy](third_party/K-Dense-AI/scientific-agent-skills/skills/cobrapy/SKILL.md)|Analyze metabolic networks with constraint-based models and flux balance analysis.|K-Dense AI|GPL-2.0|
|[tellurium](third_party/K-Dense-AI/scientific-agent-skills/skills/tellurium/SKILL.md)|Simulates biochemical kinetic models from SBML or Antimony with Tellurium and libRoadRunner, checks model units, compares deterministic parameter perturbations, and exports and replays SBML plus SED-ML COMBINE archives.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Metabolite identification</strong> (1)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[tooluniverse-natural-product-dereplication](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-natural-product-dereplication/SKILL.md)|Dereplicate a putative natural product and assign its chemical taxonomy.|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=omics) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=omics&rank=stars)

<a name="area-ecology"></a>

## Microbiology & ecology

<details>
<summary><strong>Microbial genomics</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[pathogen-variant-surveillance](THIRD_PARTY_NOTICES.md#source-register) ↗|pathogen variant surveillance · Microbial genomics|K-Dense AI|MIT|
|[tooluniverse-microbial-genome-characterization](THIRD_PARTY_NOTICES.md#source-register) ↗|microbial genome characterization · Microbial genomics|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Metagenomics &amp; microbiomes</strong> (10)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[claw-metagenomics](third_party/ClawBio/ClawBio/skills/claw-metagenomics/SKILL.md)|Shotgun metagenomics profiling — taxonomy, resistome, and functional pathways|ClawBio|MIT|
|[mgnify-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/mgnify-skill/SKILL.md) ↗|Find microbiome datasets in mgnify.|Life Sciences Research|Unspecified|
|[mgnify-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/mgnify-skill/SKILL.md) ↗|Find microbiome datasets in mgnify.|Life Sciences Databases|Provider terms|
|[microbiome-disease-research](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/microbiome-disease-research/SKILL.md) ↗|Review microbiome disease research with Patsnap.|Patsnap|Unspecified|
|[ngs-amplicon-microbiome](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-amplicon-microbiome/SKILL.md) ↗|Review amplicon microbiome for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-shotgun-metagenomics](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-shotgun-metagenomics/SKILL.md) ↗|Review shotgun metagenomics for sequencing studies.|NGS Analysis|Unspecified|
|[qiime2-amplicon](third_party/K-Dense-AI/scientific-agent-skills/skills/qiime2-amplicon/SKILL.md)|Processes paired-end 16S amplicon reads into QIIME 2 ASVs and taxonomy with retained artifact provenance.|K-Dense AI|MIT|
|[tooluniverse-metagenomics-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-metagenomics-analysis/SKILL.md)|Microbiome and metagenomics analysis using MGnify, GTDB taxonomy, ENA sequencing data, and EuropePMC literature.|ToolUniverse|Apache-2.0|
|[tooluniverse-microbiome-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-microbiome-research/SKILL.md)|Microbiome research using MGnify, GTDB, ENA, OLS (ENVO biomes), EuropePMC, BacDive (strain phenotypes), MediaDive (growth media recipes), and GMrepo (gut microbiome disease-association counts).|ToolUniverse|Apache-2.0|
|[waypoint-bio](third_party/K-Dense-AI/scientific-agent-skills/skills/waypoint-bio/SKILL.md)|Supports work with Outpost Bio's open microbiome foundation models - the Waypoint checkpoints (Waypoint-6m, Waypoint-45m, Waypoint-170m), the Atlas pretraining corpus, the Compass eight-task benchmark, or the waypoint CLI from the waypoint-bio package.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Amplicons &amp; 16S</strong> (1)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[claw-amplicon-qc](third_party/ClawBio/ClawBio/skills/claw-amplicon-qc/SKILL.md)|16S/18S rRNA amplicon preprocessing — from raw paired-end FASTQ files through N removal and primer trimming, producing outputs ready for DADA2 quality filtering and denoising.|ClawBio|MIT|

</details>

<details>
<summary><strong>Ecology &amp; biodiversity</strong> (1)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[tooluniverse-ecology-biodiversity](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-ecology-biodiversity/SKILL.md)|Ecology, biodiversity, and conservation biology research — species identification (GBIF, NCBI Taxonomy), invasive species impact, ecosystem dynamics, conservation status (IUCN), niche ecology.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Plants &amp; model organisms</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[tooluniverse-model-organism-genetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-model-organism-genetics/SKILL.md)|Cross-species genetic analysis using model organism databases (MGI mouse, IMPC systematic knockout phenotyping, ZFIN zebrafish, FlyBase fruit fly, WormBase worm, SGD budding yeast plus protein-domain/PTM/literature detail, PomBase fission yeast, RGD rat, GeneNetwork systems-genetics/eQTL panels, HumanMine/MouseMine cross-species data-warehouse search, GBIF taxonomy) plus VEuPathDB for eukaryotic pathogens (Plasmodium, Toxoplasma, fungi, vectors).|ToolUniverse|Apache-2.0|
|[tooluniverse-plant-genomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-plant-genomics/SKILL.md)|Plant genomics and biology research — PlantReactome pathways, Ensembl Plants gene structure, POWO species taxonomy, UniProt annotation, KEGG plant pathways.|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=ecology) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=ecology&rank=stars)

<a name="area-systems"></a>

## Systems biology

<details>
<summary><strong>Pathways &amp; enrichment</strong> (9)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[kegg_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/kegg_database/SKILL.md) ↗|Use kegg database to explore biological pathways and reactions.|VenusFactory2|VenusFactory NC|
|[pathway-enricher](third_party/ClawBio/ClawBio/skills/pathway-enricher/SKILL.md)|Gene-set pathway enrichment analysis using Enrichr — queries KEGG, GO (BP/MF/CC), Reactome and WikiPathways.|ClawBio|MIT|
|[pathway-enrichment](third_party/K-Dense-AI/scientific-agent-skills/skills/pathway-enrichment/SKILL.md)|Performs pathway and gene-set enrichment analysis on gene lists or ranked gene data and interprets the results.|K-Dense AI|MIT|
|[reactome-database](third_party/google-deepmind/science-skills/skills/reactome_database/SKILL.md)|Query the Reactome database (Analysis and Content Services).|DeepMind Science|Apache-2.0|
|[reactome-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/reactome-skill/SKILL.md) ↗|Find biological pathways and reactions in reactome.|Life Sciences Research|Unspecified|
|[reactome-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/reactome-skill/SKILL.md) ↗|Find biological pathways and reactions in reactome.|Life Sciences Databases|Provider terms|
|[tooluniverse-gene-enrichment](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-enrichment/SKILL.md)|Gene-set enrichment analysis — GO (Biological Process, Molecular Function, Cellular Component), KEGG, Reactome pathway enrichment via clusterProfiler, gseapy, ORA, GSEA, plus g:Profiler for enrichment/ID conversion/ortholog mapping/SNP-to-gene annotation.|ToolUniverse|Apache-2.0|
|[tooluniverse-pathway-disease-genetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pathway-disease-genetics/SKILL.md)|Connect GWAS variants to biological pathways and druggable targets.|ToolUniverse|Apache-2.0|
|[tooluniverse-systems-biology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-systems-biology/SKILL.md)|Systems biology and pathway analysis integrating Reactome, KEGG, WikiPathways, BioCarta, NCI-Nature Pathway Interaction Database.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Networks &amp; knowledge graphs</strong> (7)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ncats-arax](third_party/K-Dense-AI/scientific-agent-skills/skills/ncats-arax/SKILL.md)|Queries the NCATS Translator ARAX production API for bounded, typed, provenance-rich one-hop and endpoint-pinned two-hop biomedical knowledge-graph relationships.|K-Dense AI|MIT|
|[ncats-arax](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/ncats-arax/SKILL.md)|Queries the NCATS Translator ARAX production API for bounded, typed, provenance-rich one-hop and endpoint-pinned two-hop biomedical knowledge-graph relationships.|K-Dense · Drug Discovery|MIT|
|[networkx](third_party/K-Dense-AI/scientific-agent-skills/skills/networkx/SKILL.md)|Analyze connectivity and paths in biological networks.|K-Dense AI|BSD-3-Clause|
|[primekg](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/primekg/SKILL.md) ↗|Explore relationships in the Precision Medicine Knowledge Graph.|K-Dense AI|Unspecified|
|[primekg](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/primekg/SKILL.md)|Query the Precision Medicine Knowledge Graph (PrimeKG) for multiscale biological relationships across genes and proteins, drugs, diseases, phenotypes, pathways, biological processes, exposures and anatomy.|K-Dense · Drug Discovery|MIT|
|[tooluniverse-network-pharmacology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-network-pharmacology/SKILL.md)|Compound-target-disease network construction and analysis for drug repurposing, polypharmacology discovery, and multi-target drug design.|ToolUniverse|Apache-2.0|
|[turingdb-graph](third_party/ClawBio/ClawBio/skills/turingdb-graph/SKILL.md)|Build, query, and analyse biomedical knowledge graphs in TuringDB, a columnar graph database with git-like versioning.|ClawBio|MIT|

</details>

<details>
<summary><strong>Multi-omics integration</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[multi-omics-integration](third_party/awslabs/hcls-agent-skills/skills/multi-omics-integration/SKILL.md)|Reasoning skill for multi-omics data integration strategy selection.|AWS HCLS|MIT-0|
|[multi-omics-pipeline](third_party/awslabs/hcls-agent-skills/skills/multi-omics-pipeline/SKILL.md)|Pipeline skill for multi-omics data processing and integration.|AWS HCLS|MIT-0|
|[omics-target-evidence-mapper](third_party/ClawBio/ClawBio/skills/omics-target-evidence-mapper/SKILL.md)|Aggregate public target-level evidence across omics and translational sources for research triage.|ClawBio|MIT|
|[tooluniverse-data-integration-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-data-integration-analysis/SKILL.md)|Integrate computed statistical results (DEGs, GWAS hits, associations) with biological context from ToolUniverse databases (UniProt, GO, Reactome, ClinVar, OpenTargets).|ToolUniverse|Apache-2.0|
|[tooluniverse-multi-omics-integration](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-multi-omics-integration/SKILL.md)|Multi-omics integration — orchestrate per-layer analysis (transcriptomics, proteomics, epigenomics, genomics, metabolomics) then perform cross-omics correlation, multi-omics clustering, and pathway-level integration.|ToolUniverse|Apache-2.0|
|[tooluniverse-multiomic-disease-characterization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-multiomic-disease-characterization/SKILL.md)|Comprehensive disease characterization across genomics, transcriptomics, proteomics, and pathways for systems-level understanding.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Functional screens &amp; CRISPR</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[crispr-screen-triage](third_party/ClawBio/ClawBio/skills/crispr-screen-triage/SKILL.md)|Deterministic CRISPR screen hit ranking from local guide-level count tables|ClawBio|MIT|
|[depmap](third_party/K-Dense-AI/scientific-agent-skills/skills/depmap/SKILL.md)|Explore cancer cell line dependencies, molecular profiles and drug responses.|K-Dense AI|CC BY 4.0|
|[depmap](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/depmap/SKILL.md)|Query the Cancer Dependency Map (DepMap) for cancer cell line gene dependency scores (CRISPR Chronos), RNAi DEMETER2 scores, PRISM compound sensitivity, and gene effect profiles across the cell-line panel.|K-Dense · Drug Discovery|MIT|
|[mageck](third_party/K-Dense-AI/scientific-agent-skills/skills/mageck/SKILL.md)|Analyzes pooled CRISPR screen FASTQ reads and guide-count matrices with MAGeCK, validates guide libraries and contrasts, measures replicate and library QC, and produces gene hit rankings with effect sizes and FDR.|K-Dense AI|MIT|
|[tooluniverse-crispr-screen-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-crispr-screen-analysis/SKILL.md)|Analyze CRISPR-Cas9 genetic screens — MAGeCK gene-level scores, sgRNA count QC, replicate correlation, hit prioritization, and pathway GSEA on screen output.|ToolUniverse|Apache-2.0|
|[tooluniverse-functional-genomics-screens](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-functional-genomics-screens/SKILL.md)|Interpret hits from CRISPR-KO/CRISPRi/shRNA screens by integrating DepMap essentiality, gnomAD constraint scores, pathway context (Reactome, STRING), druggability (DGIdb), and clinical evidence (CIViC, COSMIC).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Immune repertoires &amp; HLA</strong> (8)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[hla-typing](third_party/ClawBio/ClawBio/skills/hla-typing/SKILL.md)|HLA allele typing from WGS/WES VCF data|ClawBio|MIT|
|[ipd-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ipd-skill/SKILL.md) ↗|Find immunogenetic records in ipd.|Life Sciences Research|Unspecified|
|[ipd-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ipd-skill/SKILL.md) ↗|Find immunogenetic records in ipd.|Life Sciences Databases|Provider terms|
|[tooluniverse-hla-immunogenomics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-hla-immunogenomics/SKILL.md)|Interpret HLA alleles and evidence from immunogenomics studies.|ToolUniverse|Apache-2.0|
|[tooluniverse-immune-repertoire-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-immune-repertoire-analysis/SKILL.md)|TCR/BCR repertoire analysis — V(D)J segment usage, CDR3 sequence diversity, clonality scoring, antigen specificity matching to IEDB, public-clone identification.|ToolUniverse|Apache-2.0|
|[tooluniverse-immunology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-immunology/SKILL.md)|Review evidence about immune cells, signaling and immune responses.|ToolUniverse|Apache-2.0|
|[tooluniverse-immunotherapy-response-prediction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-immunotherapy-response-prediction/SKILL.md)|Predict patient response to immune checkpoint inhibitors (ICIs) by integrating tumor mutational burden (TMB), microsatellite instability (MSI), PD-L1 expression, HLA status, and immune-related gene expression.|ToolUniverse|Apache-2.0|
|[tooluniverse-vaccine-design](THIRD_PARTY_NOTICES.md#source-register) ↗|vaccine design · Immune repertoires &amp; HLA|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Cell models &amp; organoids</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[tooluniverse-cell-line-profiling](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cell-line-profiling/SKILL.md)|Cancer cell-line selection and profiling for experimental model choice.|ToolUniverse|Apache-2.0|
|[tooluniverse-stem-cell-organoid](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-stem-cell-organoid/SKILL.md)|Stem cell, iPSC, and organoid research — pluripotency markers, differentiation protocol pathways, lineage commitment factors, organoid model selection.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Synthetic biology</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[primer-design](THIRD_PARTY_NOTICES.md#source-register) ↗|primer design · Synthetic biology|K-Dense AI|MIT|
|[tooluniverse-molecular-cloning](THIRD_PARTY_NOTICES.md#source-register) ↗|molecular cloning · Synthetic biology|ToolUniverse|Apache-2.0|
|[tooluniverse-primer-design](THIRD_PARTY_NOTICES.md#source-register) ↗|primer design · Synthetic biology|ToolUniverse|Apache-2.0|
|[tooluniverse-synthetic-biology-parts](THIRD_PARTY_NOTICES.md#source-register) ↗|synthetic biology parts · Synthetic biology|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Lab platforms</strong> (13)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[benchling-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/benchling-integration/SKILL.md)|Benchling Python SDK and REST API integration for registry entities, inventory, ELN entries, workflows, Benchling Apps, and Data Warehouse queries.|K-Dense AI|MIT|
|[ginkgo-cloud-lab](THIRD_PARTY_NOTICES.md#source-register) ↗|ginkgo cloud lab · Lab platforms|K-Dense AI|MIT|
|[instrument-data-to-allotrope](third_party/anthropics/knowledge-work-plugins/bio-research/skills/instrument-data-to-allotrope/SKILL.md)|Convert laboratory instrument output files (PDF, CSV, Excel, TXT) to Allotrope Simple Model (ASM) JSON format or flattened 2D CSV.|Anthropic|Apache-2.0|
|[lab-hardware-cad](third_party/K-Dense-AI/scientific-agent-skills/skills/lab-hardware-cad/SKILL.md)|Designs custom laboratory hardware as parametric build123d models and exports fabrication artifacts as STEP, STL, and DXF files - microfluidic chips and molds, optomechanical mounts and breadboard adapters.|K-Dense AI|MIT|
|[labarchive-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/labarchive-integration/SKILL.md)|Integrates with the official LabArchives ELN REST-like API and Inventory API v1.|K-Dense AI|MIT|
|[labstep](third_party/ClawBio/ClawBio/skills/labstep/SKILL.md)|Query and display Labstep electronic lab notebook data — experiments, protocols, resources, and inventory — via labstepPy.|ClawBio|MIT|
|[opentrons-integration](THIRD_PARTY_NOTICES.md#source-register) ↗|opentrons integration · Lab platforms|K-Dense AI|MIT|
|[protocols-io](THIRD_PARTY_NOTICES.md#source-register) ↗|protocols io · Lab platforms|ClawBio|MIT|
|[protocolsio-integration](THIRD_PARTY_NOTICES.md#source-register) ↗|protocolsio integration · Lab platforms|K-Dense AI|MIT|
|[pylabrobot](THIRD_PARTY_NOTICES.md#source-register) ↗|pylabrobot · Lab platforms|K-Dense AI|MIT|
|[relsa-severity-assessment](third_party/K-Dense-AI/scientific-agent-skills/skills/relsa-severity-assessment/SKILL.md)|Supports multivariate severity assessment and exploratory endpoint-time score forecasting for laboratory animal studies using the RELSA (RELative Severity Assessment) score and ARIMA-based foRcast forecasting.|K-Dense AI|MIT|
|[tooluniverse-lab-data-standardization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-lab-data-standardization/SKILL.md)|Organize experimental metadata and reconcile file formats.|ToolUniverse|Apache-2.0|
|[tooluniverse-lab-protocols](THIRD_PARTY_NOTICES.md#source-register) ↗|lab protocols · Lab platforms|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=systems) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=systems&rank=stars)

<a name="area-discovery"></a>

## Drug discovery

<details>
<summary><strong>Target discovery</strong> (21)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[16_DGIdb](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/dgidb/SKILL.md) ↗|Look up drug–gene interactions and druggability records in DGIdb.|DrugClaw|Unspecified|
|[bindingdb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/bindingdb/SKILL.md) ↗|Find target–disease evidence in bindingdb.|DrugClaw|Unspecified|
|[chembl-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/chembl/SKILL.md) ↗|Find target–disease evidence in chembl.|DrugClaw|Unspecified|
|[GDKD-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/gdkd/SKILL.md) ↗|Find target–disease evidence in GDKD.|DrugClaw|Unspecified|
|[molecular-targets-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/molecular_targets/SKILL.md) ↗|Find target–disease evidence in molecular-targets.|DrugClaw|Unspecified|
|[NCI-DTP-MolTarget](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/molecular_targets_data/SKILL.md) ↗|Find target–disease evidence in NCI-DTP-MolTarget.|DrugClaw|Unspecified|
|[open-targets](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/open-targets/SKILL.md)|Query the Open Targets Platform GraphQL API for target-disease associations, genetic and clinical evidence, tractability and safety liabilities, target prioritisation metrics, known drugs and mechanisms of action, and disease ontology.|K-Dense · Drug Discovery|MIT|
|[open-targets-platform](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/open_targets/SKILL.md) ↗|Find target–disease evidence in open-targets-platform.|DrugClaw|Unspecified|
|[opentargets-database](third_party/google-deepmind/science-skills/skills/opentargets_database/SKILL.md)|Query Open Targets Platform for target-disease associations, drug target discovery, tractability/safety data, genetics/omics evidence, known drugs, for therapeutic target identification.|DeepMind Science|Apache-2.0|
|[opentargets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/opentargets-skill/SKILL.md) ↗|Find target–disease evidence in opentargets.|Life Sciences Research|Unspecified|
|[opentargets-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/opentargets-skill/SKILL.md) ↗|Find target–disease evidence in opentargets.|Life Sciences Databases|Provider terms|
|[stitch-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/stitch/SKILL.md) ↗|Find target–disease evidence in stitch.|DrugClaw|Unspecified|
|[target-discovery](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-discovery/SKILL.md) ↗|Review target discovery with Patsnap.|Patsnap|Unspecified|
|[target-safety](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/target-safety/SKILL.md)|Assemble the human genetic evidence for and against a target before a programme commits to it — the evidence class that most improves the odds of surviving clinical development.|K-Dense · Drug Discovery|MIT|
|[target-validation-scorer](third_party/ClawBio/ClawBio/skills/target-validation-scorer/SKILL.md)|Evidence-grounded target validation scoring with GO/NO-GO decisions for drug discovery campaigns|ClawBio|MIT|
|[TarKG](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/tarkg/SKILL.md) ↗|Find target–disease evidence in TarKG.|DrugClaw|Unspecified|
|[tooluniverse-drug-target-validation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-target-validation/SKILL.md)|Quantitative drug-target validation pipeline.|ToolUniverse|Apache-2.0|
|[tooluniverse-gene-liability](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-gene-liability/SKILL.md)|Evaluate the human safety liability of knocking down, knocking out, degrading, or pharmacologically inhibiting a gene.|ToolUniverse|Apache-2.0|
|[tooluniverse-peptide-target-deorphanization](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-peptide-target-deorphanization/SKILL.md)|Find the real protein target(s) of a peptide from its sequence — peptide target deorphanization / off-target identification, for ANY target class (GPCR, ion channel, protease, cytokine/growth-factor receptor, enzyme, integrin), not only GPCRs.|ToolUniverse|Apache-2.0|
|[tooluniverse-target-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-target-research/SKILL.md)|Comprehensive drug-target intelligence — tissue expression (GTEx, HPA), pathways, protein interactions (STRING), variant landscape (ClinVar, gnomAD), druggability (DGIdb, ChEMBL approved drugs). 9 parallel research paths with citations.|ToolUniverse|Apache-2.0|
|[TTD](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/dti/ttd/SKILL.md) ↗|Find target–disease evidence in TTD.|DrugClaw|Unspecified|

</details>

<details>
<summary><strong>Drug databases &amp; mechanisms</strong> (24)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[cpic](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/cpic/SKILL.md) ↗|Find drug records and mechanisms in cpic.|DrugClaw|Unspecified|
|[dailymed-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_labeling/dailymed/SKILL.md) ↗|Find drug records and mechanisms in dailymed.|DrugClaw|Unspecified|
|[drugbank-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/drugbank/SKILL.md) ↗|Find drug records and mechanisms in drugbank.|DrugClaw|Unspecified|
|[drugcentral-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/drugcentral/SKILL.md) ↗|Find drug records and mechanisms in drugcentral.|DrugClaw|Unspecified|
|[DrugComb](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_combination/drugcomb/SKILL.md) ↗|Find drug records and mechanisms in DrugComb.|DrugClaw|Unspecified|
|[drugcombdb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_combination/drugcombdb/SKILL.md) ↗|Find drug records and mechanisms in drugcombdb.|DrugClaw|Unspecified|
|[druglib-reviews](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_review/drugs_com_reviews/SKILL.md) ↗|Find drug records and mechanisms in druglib-reviews.|DrugClaw|Unspecified|
|[drugmechdb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_mechanism/drugmechdb/SKILL.md) ↗|Find drug records and mechanisms in drugmechdb.|DrugClaw|Unspecified|
|[fda-orange-book-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/fda_orange_book/SKILL.md) ↗|Find drug records and mechanisms in fda-orange-book.|DrugClaw|Unspecified|
|[indication-dossier](third_party/HughYau/AcademicForge/skills/claude-science/indication-dossier/SKILL.md)|Generate a therapeutic indication dossier.|AcademicForge|Apache-2.0|
|[iuphar-pharmacology](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/iuphar/SKILL.md) ↗|Find drug records and mechanisms in iuphar-pharmacology.|DrugClaw|Unspecified|
|[medlineplus-drug-info](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_labeling/medlineplus/SKILL.md) ↗|Find drug records and mechanisms in medlineplus-drug-info.|DrugClaw|Unspecified|
|[molclaw-drug-discovery-methodology](third_party/InternScience/MolClaw/skills/L3_methodology/molclaw-drug-discovery-methodology.md) · Method|Top-level methodology skill (Enhanced Version).|MolClaw|MIT|
|[molclaw-drug-discovery-methodology-supplement-ch8](third_party/InternScience/MolClaw/skills/L3_methodology/molclaw-drug-discovery-methodology-supplement-ch8.md) · Method|Supplementary chapter to the L3 methodology skill.|MolClaw|MIT|
|[molclaw-problem-discovery-and-feasibility-triage](third_party/InternScience/MolClaw/skills/L2_workflows/00-problem-discovery-and-feasibility-triage.md) · Workflow|Meta-workflow for autonomous scientific problem discovery and optional closed-loop execution.|MolClaw|MIT|
|[openfda-human-drug](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_labeling/openfda/SKILL.md) ↗|Find drug records and mechanisms in openfda-human-drug.|DrugClaw|Unspecified|
|[pharmgkb-clinpgx](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/pharmacogenomics/pharmgkb/SKILL.md) ↗|Find drug records and mechanisms in pharmgkb-clinpgx.|DrugClaw|Unspecified|
|[pharmkg-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/pharmkg/SKILL.md) ↗|Find drug records and mechanisms in pharmkg.|DrugClaw|Unspecified|
|[tooluniverse-drug-mechanism-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-mechanism-research/SKILL.md)|Trace drug mechanism of action — primary target → downstream signaling → pathway perturbation → tissue/organ effect → clinical outcome.|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-research/SKILL.md)|Comprehensive drug profiling — mechanism, primary/secondary targets, drug interactions, clinical-trial status, adverse events (FAERS), pharmacogenomics, and approval history.|ToolUniverse|Apache-2.0|
|[tooluniverse-kegg-disease-drug](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-kegg-disease-drug/SKILL.md)|KEGG-based disease-drug-variant network research.|ToolUniverse|Apache-2.0|
|[unid3](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/unid3/SKILL.md) ↗|Find drug records and mechanisms in unid3.|DrugClaw|Unspecified|
|[webmd-drug-reviews](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_review/webmd/SKILL.md) ↗|Find drug records and mechanisms in webmd-drug-reviews.|DrugClaw|Unspecified|
|[WHO-EML-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_knowledgebase/who_eml/SKILL.md) ↗|Find drug records and mechanisms in WHO-EML.|DrugClaw|Unspecified|

</details>

<details>
<summary><strong>Cheminformatics</strong> (55)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[analytical-method-validation](third_party/K-Dense-AI/scientific-agent-skills/skills/analytical-method-validation/SKILL.md)|Plans, executes, and documents validation, verification, and transfer of analytical procedures under the governing framework - ICH Q2(R2) and Q14, USP &lt;1220&gt;/&lt;1225&gt;/&lt;1226&gt;, ICH M10 bioanalytical, CLSI EP, or ISO/IEC 17025.|K-Dense AI|MIT|
|[chebi-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chebi-skill/SKILL.md) ↗|Find chemical compounds and their properties in chebi.|Life Sciences Research|Unspecified|
|[chebi-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chebi-skill/SKILL.md) ↗|Find chemical compounds and their properties in chebi.|Life Sciences Databases|Provider terms|
|[chembl](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/chembl/SKILL.md)|Query the ChEMBL database web services for measured bioactivity data, compound records and calculated properties, targets, assays, mechanisms of action, drug indications and warnings.|K-Dense · Drug Discovery|MIT|
|[chembl-database](third_party/google-deepmind/science-skills/skills/chembl_database/SKILL.md)|Query the ChEMBL database for bioactive molecules, drug targets, bioactivity data, approved drugs, and chemical structures.|DeepMind Science|Apache-2.0|
|[chembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chembl-skill/SKILL.md) ↗|Find chemical compounds and their properties in chembl.|Life Sciences Research|Unspecified|
|[chembl-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/chembl-skill/SKILL.md) ↗|Find chemical compounds and their properties in chembl.|Life Sciences Databases|Provider terms|
|[chembl_database](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/chembl_database/SKILL.md) ↗|Use chembl database to explore chemical compounds and their properties.|VenusFactory2|VenusFactory NC|
|[chemdraw-ole](third_party/ESRShbb/MedChemSkills/skills/chemdraw-ole/SKILL.md)|Create or revise native ChemDraw structures and reaction schemes, and audit or deliver editable ChemDraw OLE in Word or PowerPoint.|MedChemSkills|MIT|
|[chemical-space](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/chemical-space/SKILL.md)|Navigate make-on-demand catalogues — ZINC-22 through CartBlanche and Enamine REAL Space — to find compounds that can actually be ordered.|K-Dense · Drug Discovery|MIT|
|[cheminformatics](third_party/awslabs/hcls-agent-skills/skills/cheminformatics/SKILL.md)|Cheminformatics pipeline for small-molecule property calculation, filtering, and similarity analysis using RDKit.|AWS HCLS|MIT-0|
|[datamol](third_party/K-Dense-AI/scientific-agent-skills/skills/datamol/SKILL.md)|Pythonic wrapper around RDKit with simplified interface and sensible defaults.|K-Dense AI|Apache-2.0|
|[datamol](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/datamol/SKILL.md)|Pythonic wrapper around RDKit with a simplified interface and sensible defaults.|K-Dense · Drug Discovery|MIT|
|[deepchem](third_party/K-Dense-AI/scientific-agent-skills/skills/deepchem/SKILL.md)|Builds molecular property prediction and MoleculeNet workflows with DeepChem, including SMILES featurization, scaffold or grouped holdouts, masked labels, graph models and explicit pretrained encoder transfer.|K-Dense AI|MIT|
|[deepchem](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/deepchem/SKILL.md)|Molecular ML with diverse featurizers and pre-built datasets.|K-Dense · Drug Discovery|MIT|
|[kermt-add-cmim-pretrain](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-add-cmim-pretrain/SKILL.md)|Convert a grover_base checkpoint (encoder-only or encoder + vocab heads) into a hybrid checkpoint by adding a randomly-initialized cMIM decoder + latent_dist, then continue pretraining on the user's corpus as hybrid (vocab + contrast).|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-continue-pretrain](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-continue-pretrain/SKILL.md)|Continue pretraining from an existing KERMT checkpoint.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-embed](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-embed/SKILL.md)|Extract per-molecule embeddings from any encoder-bearing KERMT checkpoint (grover_base / cmim / hybrid / finetuned).|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-finetune](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-finetune/SKILL.md)|Finetune a pretrained KERMT encoder on a labeled CSV.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-infer](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-infer/SKILL.md)|Run predictions with a finetuned KERMT checkpoint on a SMILES-only CSV.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-monitor](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-monitor/SKILL.md)|Check progress for a detached KERMT run (pretrain, finetune, or any kermt_run_detached invocation).|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[kermt-pretrain-scratch](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-pretrain-scratch/SKILL.md)|Pretrain a fresh KERMT model from scratch on a user-provided corpus.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[molclaw-compound-retrieve](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-compound-retrieve/SKILL.md)|Look up SMILES by compound name in PubChem and related resources.|MolClaw|MIT|
|[molclaw-drug-likeness](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-drug-likeness/SKILL.md)|Evaluate compounds against drug-likeness criteria.|MolClaw|MIT|
|[molclaw-mol-basic-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-basic-metrics/SKILL.md)|Calculate molecular weight and composition descriptors.|MolClaw|MIT|
|[molclaw-mol-charge-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-charge-metrics/SKILL.md)|Calculate molecular partial charges and charge descriptors.|MolClaw|MIT|
|[molclaw-mol-complexity-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-complexity-metrics/SKILL.md)|Quantify molecular structural complexity.|MolClaw|MIT|
|[molclaw-mol-hbond-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-hbond-metrics/SKILL.md)|Count hydrogen bond donors and acceptors.|MolClaw|MIT|
|[molclaw-mol-hydrophobicity-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-hydrophobicity-metrics/SKILL.md)|Calculate hydrophobicity and related molecular descriptors.|MolClaw|MIT|
|[molclaw-mol-opt-physchem](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-opt-physchem/SKILL.md)|Integrating molecular property calculation tools with the reasoning capabilities of Large Language Models (LLMs) to optimize key physicochemical properties of drug molecules, such as LogP, QED, and solubility.|MolClaw|MIT|
|[molclaw-mol-similarity](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-similarity/SKILL.md)|Compare molecular fingerprints and structural similarity.|MolClaw|MIT|
|[molclaw-mol-structure-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-structure-metrics/SKILL.md)|Summarize molecular structure and composition.|MolClaw|MIT|
|[molclaw-mol-topology-metrics](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol-topology-metrics/SKILL.md)|Calculate topological descriptors for molecular graphs.|MolClaw|MIT|
|[molclaw-molecular-property-analysis-filtering](third_party/InternScience/MolClaw/skills/L2_workflows/03-molecular-property-analysis-filtering.md) · Workflow|Comprehensive small molecule property analysis, drug-likeness assessment, ADMET prediction, and compound library filtering.|MolClaw|MIT|
|[molclaw-smiles-fg-editor](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-smiles-fg-editor/SKILL.md)|Edit molecular structures in SMILES notation by adding, deleting, or replacing functional groups.|MolClaw|MIT|
|[molclaw-smiles-valid-check](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-smiles-valid-check/SKILL.md)|Check that SMILES strings parse as molecular structures.|MolClaw|MIT|
|[molfeat](third_party/K-Dense-AI/scientific-agent-skills/skills/molfeat/SKILL.md)|Featurizes small molecules with Molfeat for QSAR/QSPR, chemical similarity, virtual screening, and molecular ML.|K-Dense AI|Apache-2.0|
|[molfeat](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/molfeat/SKILL.md)|Molecular featurization hub with one consistent interface over 100+ featurizers.|K-Dense · Drug Discovery|MIT|
|[nvmolkit-usage](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/nvmolkit-usage/SKILL.md)|Use when writing or debugging nvMolKit Python code for GPU-accelerated RDKit fingerprints, similarity, conformers, clustering, and molecular searches.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[openbabel](third_party/jinzhezenggroup/computational-chemistry-agent-skills/data-processing/openbabel/SKILL.md)|A versatile CLI tool for converting molecular file formats, generating 3D atomic coordinates from SMILES, rendering 2D chemical structure images, and preparing or extracting structures for computational workflows.|Computational Chemistry|LGPL-3.0-or-later|
|[pubchem-database](third_party/google-deepmind/science-skills/skills/pubchem_database/SKILL.md)|Query PubChem, search by name/CID/SMILES, retrieve properties, similarity/substructure searches, bioactivity, for cheminformatics.|DeepMind Science|Apache-2.0|
|[pubchem-pug-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pubchem-pug-skill/SKILL.md) ↗|Find chemical compounds and their properties in pubchem-pug.|Life Sciences Research|Unspecified|
|[pubchem-pug-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/pubchem-pug-skill/SKILL.md) ↗|Find chemical compounds and their properties in pubchem-pug.|Life Sciences Databases|Provider terms|
|[pytdc](third_party/K-Dense-AI/scientific-agent-skills/skills/pytdc/SKILL.md)|Provides Therapeutics Data Commons workflows through PyTDC for registry discovery, dataset access, task-aware splits, evaluator metrics, benchmark groups, and bounded molecular-oracle scoring.|K-Dense AI|MIT|
|[pytdc](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/pytdc/SKILL.md)|Use Therapeutics Data Commons through the PyTDC Python package for registry discovery, approved dataset access, task-aware splits (scaffold, cold-start, temporal, combination), evaluator metrics, benchmark groups, and bounded molecular-oracle workflows.|K-Dense · Drug Discovery|MIT|
|[rdkit](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/rdkit/SKILL.md) ↗|Calculate molecular properties and compare chemical representations with RDKit.|VenusFactory2|VenusFactory NC|
|[rdkit](third_party/K-Dense-AI/scientific-agent-skills/skills/rdkit/SKILL.md)|Calculate molecular properties and compare chemical representations with RDKit.|K-Dense AI|BSD-3-Clause|
|[rdkit](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/rdkit/SKILL.md)|Calculate molecular properties and compare chemical representations with RDKit.|K-Dense · Drug Discovery|MIT|
|[rdkit-conf](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-conformer/rdkit-conf/SKILL.md)|A standardized CLI wrapper for RDKit 3D/2D conformer generation that samples multiple conformers per molecule (ETKDGv3, default 10), optimizes each with a force field (MMFF94s/UFF), keeps the lowest-energy conformer.|Computational Chemistry|LGPL-3.0|
|[rdkit-repr](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-representation/rdkit-repr/SKILL.md)|A standardized CLI wrapper for RDKit molecular featurization workflows that handles physicochemical descriptor computation (outputs .csv) and molecular fingerprint extraction (outputs .npy or .csv), with built-in SMILES validation.|Computational Chemistry|LGPL-3.0|
|[search-species](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/search-species/SKILL.md)|USE WHEN requesting core chemical structural data (SMILES, formula, mass, 2D images) via IUPAC, common, or multilingual names.|Computational Chemistry|LGPL-3.0-or-later|
|[tooluniverse-chemical-compound-retrieval](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-chemical-compound-retrieval/SKILL.md)|Retrieve chemical compound data from PubChem and ChEMBL with disambiguation, cross-referencing, and stereochemistry handling.|ToolUniverse|Apache-2.0|
|[tooluniverse-chemical-sourcing](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-chemical-sourcing/SKILL.md)|Find commercial sources for chemical compounds — PubChem/ChEMBL identity resolution then vendor catalog search across ZINC, Enamine, eMolecules, Mcule.|ToolUniverse|Apache-2.0|
|[torchdrug](third_party/K-Dense-AI/scientific-agent-skills/skills/torchdrug/SKILL.md)|Builds and troubleshoots TorchDrug 0.2.1 workflows for molecular graphs, property prediction, self-supervised pretraining, molecule generation, retrosynthesis, protein representation learning, and knowledge graph reasoning.|K-Dense AI|Apache-2.0|
|[unimol](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-representation/unimol/SKILL.md)|A standardized CLI wrapper for Uni-Mol molecular ML workflows that handles representation extraction (embeddings), model training (regression/classification), and property prediction with built-in RDKit SMILES validation.|Computational Chemistry|LGPL-3.0-or-later|

</details>

<details>
<summary><strong>Molecular generation</strong> (19)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[boltz-small-molecule-design](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-design/SKILL.md)|Design new small-molecule binders with Boltz.|Boltz API CLI|MIT|
|[drug-discovery-pipeline](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/drug-discovery-pipeline/SKILL.md)|Compare GenMol, DiffDock and Boltz-2 outputs through NVIDIA-hosted services.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[generative-design](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/generative-design/SKILL.md)|Generate and optimise novel small molecules with REINVENT 4 — de novo sampling from a chemical language model, scaffold decoration with LibInvent, fragment linking with LinkInvent, and similarity-constrained analogue generation with Mol2Mol.|K-Dense · Drug Discovery|MIT|
|[genmol-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/genmol-nim/SKILL.md)|Generate novel drug-like molecules using the GenMol NIM microservice.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[medchem-atom-walk](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-atom-walk/SKILL.md)|Run systematic medicinal chemistry atom and substituent walks on a SMILES: N-walk (aza-scan, single and diazine depth-2), F-walk (fluorine scan), gem-difluoro walk, Magic Methyl walk, general R-group substituent walk.|MedChem Design|MIT|
|[medchem-bioisostere](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-bioisostere/SKILL.md)|Enumerate classical and modern medicinal chemistry bioisosteric replacements for a SMILES string (halogens, carboxylic acids, amides/esters/ureas, linkers, heteroaryls, and 3D escape-from-flatland BCP/oxetane/morpholine swaps).|MedChem Design|MIT|
|[medchem-cyclization](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-cyclization/SKILL.md)|Enumerate intramolecular cyclizations and conformational locking designs from a SMILES string (3-7 membered direct ring closures, carbon or O/N heteroatom bridges, and aromatic ortho-fused 5/6-membered rings).|MedChem Design|MIT|
|[medchem-deconstruct](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-deconstruct/SKILL.md)|Medicinal chemistry molecular pruning (matched-pair deletion / minimal pharmacophore mapping) and fragment growing vector enumeration from a SMILES string.|MedChem Design|MIT|
|[medchem-design](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-design/SKILL.md)|Medicinal chemistry molecular design strategist and ideation coordinator.|MedChem Design|MIT|
|[medchem-fragment-hopping](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-fragment-hopping/SKILL.md)|BRICS fragment replacement and scaffold hopping on a SMILES string.|MedChem Design|MIT|
|[medchem-linker-design](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-linker-design/SKILL.md)|Medicinal chemistry linker optimization on a SMILES string: automatic inter-ring linker detection, homologation (+/-1 CH2), linker heteroatom swaps (CH2/O/NH/NMe/S/CO/CF2), amide/ester/sulfonamide inversion.|MedChem Design|MIT|
|[medchem-ring-morph](third_party/yangsong0626/medchem-design-skills/.agents/skills/medchem-ring-morph/SKILL.md)|Medicinal chemistry ring morphing on a SMILES string: ring expansion and contraction (4-7 membered), Escape-from-Flatland saturation/dearomatization, ring opening (de-cyclization), and spiro or bridged bicyclic ring morphing.|MedChem Design|MIT|
|[molclaw-denovo-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-denovo-sampling/SKILL.md)|Sample candidate small molecules with generative models.|MolClaw|MIT|
|[molclaw-generative-molecular-design](third_party/InternScience/MolClaw/skills/L2_workflows/04-generative-molecular-design.md) · Workflow|Generative molecular design using REINVENT4: de novo generation, mol-to-mol transformation, scaffold R-group exploration, linker design, and peptide generation.|MolClaw|MIT|
|[molclaw-iterative-molecular-optimization](third_party/InternScience/MolClaw/skills/L2_workflows/05-iterative-molecular-optimization.md) · Workflow|Target-directed multi-round iterative molecular optimization.|MolClaw|MIT|
|[molclaw-linker-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-linker-sampling/SKILL.md)|Explore candidate linkers between molecular fragments.|MolClaw|MIT|
|[molclaw-mol2mol-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mol2mol-sampling/SKILL.md)|Explore molecular analogs of a reference compound.|MolClaw|MIT|
|[molclaw-rgroup-sampling](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-rgroup-sampling/SKILL.md)|Explore alternative R groups on a molecular scaffold.|MolClaw|MIT|
|[molmim-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/molmim-nim/SKILL.md)|Use this skill for MolMIM, NVIDIA's BioNeMo NIM microservice for small-molecule latent-space generation and optimization.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|

</details>

<details>
<summary><strong>Docking &amp; virtual screening</strong> (18)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[autodock-vina](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/autodock-vina/SKILL.md)|Structure-based docking with AutoDock Vina, Vinardo, and AutoDock4 through the Meeko toolchain.|K-Dense · Drug Discovery|MIT|
|[boltz-small-molecule-screen](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-screen/SKILL.md)|Screen existing small-molecule libraries with Boltz.|Boltz API CLI|MIT|
|[diffdock](third_party/K-Dense-AI/scientific-agent-skills/skills/diffdock/SKILL.md)|Predicts protein-small-molecule binding poses with DiffDock and DiffDock-L from PDB or sequence plus SMILES/SDF/MOL2.|K-Dense AI|MIT|
|[diffdock](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/diffdock/SKILL.md)|DiffDock and DiffDock-L diffusion-based molecular docking.|K-Dense · Drug Discovery|MIT|
|[diffdock-ligand](third_party/devxia/pie-protein-design-skills/skills/diffdock-ligand/SKILL.md)|Guide for using DiffDock, an MIT-licensed diffusion-based method for blind small-molecule protein docking|PIE Protein Design|MIT|
|[diffdock-nim](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/diffdock-nim/SKILL.md)|Run DiffDock molecular docking via NVIDIA NIM to predict small-molecule binding poses against protein targets.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[molclaw-diffdock-auto](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-diffdock-auto/SKILL.md)|\[CURRENTLY UNAVAILABLE\] DiffDock protein-ligand docking.|MolClaw|MIT|
|[molclaw-docking-screening](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-docking-screening/SKILL.md)|High-level large-scale virtual screening workflow (10+ ligands) combining property filtering, QuickVina docking, EquiScore rescoring, and consensus ranking for target prioritization.|MolClaw|MIT|
|[molclaw-equiscore-docking](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-equiscore-docking/SKILL.md)|Compare docking poses with EquiScore.|MolClaw|MIT|
|[molclaw-equiscore-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-equiscore-tool/SKILL.md)|Score existing protein–ligand complexes with EquiScore.|MolClaw|MIT|
|[molclaw-karmadock-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-karmadock-tool/SKILL.md)|Compare predicted ligand poses in KarmaDock.|MolClaw|MIT|
|[molclaw-molecular-docking-screening](third_party/InternScience/MolClaw/skills/L2_workflows/02-molecular-docking-screening.md) · Workflow|Molecular docking virtual screening workflow: from protein preparation and pocket detection through docking execution, rescoring, and interaction analysis.|MolClaw|MIT|
|[molclaw-multi-target-selectivity-assessment](third_party/InternScience/MolClaw/skills/L2_workflows/11-multi-target-selectivity-assessment.md) · Workflow|Multi-target cross-docking and selectivity assessment.|MolClaw|MIT|
|[molclaw-quickvina-docking](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-quickvina-docking/SKILL.md)|Compare small-molecule docking poses and QuickVina scores.|MolClaw|MIT|
|[molecular-docking](third_party/awslabs/hcls-agent-skills/skills/molecular-docking/SKILL.md)|Molecular docking pipeline using AutoDock Vina for structure-based drug discovery.|AWS HCLS|MIT-0|
|[structure-based-drug-design](third_party/awslabs/hcls-agent-skills/skills/structure-based-drug-design/SKILL.md)|Reasoning skill for structure-based drug design strategy.|AWS HCLS|MIT-0|
|[tooluniverse-binder-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-binder-discovery/SKILL.md)|Discover novel small-molecule binders for protein targets using structure-based and ligand-based screening.|ToolUniverse|Apache-2.0|
|[tooluniverse-small-molecule-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-small-molecule-discovery/SKILL.md)|Small molecule identification, characterization, and procurement — PubChem, ChEMBL, BindingDB, ADMET-AI, SwissADME, eMolecules, Enamine.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Bioactivity &amp; SAR</strong> (11)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bindingdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bindingdb-skill/SKILL.md) ↗|Find measured bioactivity and affinity in bindingdb.|Life Sciences Research|Unspecified|
|[bindingdb-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/bindingdb-skill/SKILL.md) ↗|Find measured bioactivity and affinity in bindingdb.|Life Sciences Databases|Provider terms|
|[dose-response](third_party/RConsortium/pharma-skills/dose-response/SKILL.md)|Generates R code for dose-response ANCOVA/ANOVA analyses by extracting specifications directly from submission documents (SAP, ADRG, define.xml).|R Consortium|MIT|
|[gdsc](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_molecular_property/gdsc/SKILL.md) ↗|Find measured bioactivity and affinity in gdsc.|DrugClaw|Unspecified|
|[medchem](third_party/K-Dense-AI/scientific-agent-skills/skills/medchem/SKILL.md)|Applies medicinal chemistry filters for compound triage, using drug-likeness rules (Lipinski, Veber, CNS), structural alert catalogs (PAINS, NIBR, ChEMBL), complexity metrics, and the medchem query language for library filtering.|K-Dense AI|Apache-2.0|
|[medchem](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/medchem/SKILL.md)|Medicinal chemistry filters for compound triage.|K-Dense · Drug Discovery|MIT|
|[medchem-sar-analysis](third_party/ESRShbb/MedChemSkills/skills/medchem-sar-analysis/SKILL.md)|Explore medicinal chemistry structure-activity relationships (SAR) from local structures and measured activities.|MedChemSkills|MIT|
|[molclaw-boltz2-affinity](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-boltz2-affinity/SKILL.md)|Estimate protein–ligand affinity with Boltz-2.|MolClaw|MIT|
|[prism-ic50-analysis](third_party/ESRShbb/MedChemSkills/skills/prism-ic50-analysis/SKILL.md)|Extract GraphPad Prism PZFX concentration-response data and organize traceable IC50 analysis, native fitting verification, replicate QC and summaries.|MedChemSkills|MIT|
|[tooluniverse-dose-response](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-dose-response/SKILL.md)|Dose-response / concentration-response curve fitting — IC50, EC50, Hill slope, Emax/Emin efficacy, and relative potency from paired concentration vs response data (enzyme/cell assays, drug screening, agonist/antagonist pharmacology).|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-synergy](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-synergy/SKILL.md)|Drug-combination synergy analysis — quantify whether two drugs together are synergistic, additive, or antagonistic using the standard reference models (Bliss independence, HSA / highest single agent, Loewe additivity, ZIP, and the Chou-Talalay Combination Index).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>ADMET &amp; toxicology</strong> (11)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[48_LTKB](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/dilirank/SKILL.md) ↗|Review liver injury risk categories in the FDA Liver Toxicity Knowledge Base.|DrugClaw|Unspecified|
|[admet-prediction](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/admet-prediction/SKILL.md)|Turn a set of structures into absorption, distribution, metabolism, excretion, and toxicity estimates with ADMET-AI, and read them as a developability verdict rather than a table of numbers.|K-Dense · Drug Discovery|MIT|
|[boltz-small-molecule-adme](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-small-molecule-adme/SKILL.md)|Predict Tier-1 ADME/ADMET for small molecules with Boltz from bare SMILES — no target, no docking.|Boltz API CLI|MIT|
|[dili](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/dili/SKILL.md) ↗|Find toxicology records in dili.|DrugClaw|Unspecified|
|[livertox](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/livertox/SKILL.md) ↗|Find toxicology records in livertox.|DrugClaw|Unspecified|
|[molclaw-admet](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-admet/SKILL.md)|Estimate small-molecule absorption, distribution, metabolism, excretion and toxicity.|MolClaw|MIT|
|[tooluniverse-admet-prediction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-admet-prediction/SKILL.md)|Comprehensive ADMET (Absorption, Distribution, Metabolism, Excretion, Toxicity) profiling for drug candidates.|ToolUniverse|Apache-2.0|
|[tooluniverse-adverse-outcome-pathway](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-adverse-outcome-pathway/SKILL.md)|Map environmental and industrial chemicals to adverse outcome pathways (AOPs) — molecular initiating event to organ-level toxicity.|ToolUniverse|Apache-2.0|
|[tooluniverse-chemical-safety](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-chemical-safety/SKILL.md)|Chemical safety and toxicology assessment integrating ADMET-AI predictions, CTD toxicogenomics, PubChemTox experimental data, GHS/IARC hazard classification, and exposure-context analysis.|ToolUniverse|Apache-2.0|
|[tooluniverse-toxicology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-toxicology/SKILL.md)|Drug and chemical toxicity assessment via adverse outcome pathways (AOPs), real-world FAERS adverse event signals, FDA labels, toxicogenomic associations, and EPA CompTox quantitative hazard/high-throughput bioactivity data.|ToolUniverse|Apache-2.0|
|[unitox-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_toxicity/unitox/SKILL.md) ↗|Find toxicology records in unitox.|DrugClaw|Unspecified|

</details>

<details>
<summary><strong>PK &amp; PD</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[admiral-adpc](third_party/RConsortium/pharma-skills/admiral/admiral-adpc/SKILL.md)|Derives an ADaM Pharmacokinetic Concentrations Analysis Dataset (ADPC, also called ADNCA when used as non-compartmental analysis input) using the {admiral} R package.|R Consortium|MIT|
|[pkpd-modeling](third_party/K-Dense-AI/scientific-agent-skills/skills/pkpd-modeling/SKILL.md)|Pharmacokinetic and pharmacodynamic modelling and simulation - non-compartmental analysis, compartmental and population PK, PK/PD and exposure-response, TMDD, PBPK orientation, bioequivalence, allometric scaling and first-in-human dose.|K-Dense AI|MIT|
|[pkpd-translation](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/pkpd-translation/SKILL.md)|Turn in vitro potency and animal pharmacokinetics into a defensible human dose projection — the arithmetic that decides whether a compound can reach its target concentration safely.|K-Dense · Drug Discovery|MIT|
|[tooluniverse-pharmacokinetics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pharmacokinetics/SKILL.md)|Pharmacokinetic (PK) analysis of concentration-time data — non-compartmental analysis (NCA) for Cmax, Tmax, AUC (0-t and 0-∞), terminal half-life, clearance (CL), volume of distribution (Vd), MRT, and absolute bioavailability (F).|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Repurposing &amp; combinations</strong> (14)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[DDInter](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/ddi/ddinter/SKILL.md) ↗|Find drug interactions and combinations in DDInter.|DrugClaw|Unspecified|
|[drkg-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/drkg/SKILL.md) ↗|Find drug interactions and combinations in drkg.|DrugClaw|Unspecified|
|[drug-combination-synergy](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/drug-combination-synergy/SKILL.md) ↗|Review drug combination synergy with Patsnap.|Patsnap|Unspecified|
|[drug-repurposing](third_party/awslabs/hcls-agent-skills/skills/drug-repurposing/SKILL.md)|Reason about drug repurposing strategies in HCLS, choosing between target-based and phenotype-based approaches, evaluating mechanism-of-action overlap, querying drug-gene interaction databases, assessing clinical translatability.|AWS HCLS|MIT-0|
|[Drug-Repurposing-Hub](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/repurposing_hub/SKILL.md) ↗|Find drug interactions and combinations in Drug-Repurposing-Hub.|DrugClaw|Unspecified|
|[drug-repurposing-screen](third_party/ClawBio/ClawBio/skills/drug-repurposing-screen/SKILL.md)|Objective-driven pooled viability screen analysis: QC, hit calling, context-selectivity, biomarker sweep, and ranked repurposing candidates.|ClawBio|MIT|
|[DrugRepoBank-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/drugrepobank/SKILL.md) ↗|Find drug interactions and combinations in DrugRepoBank.|DrugClaw|Unspecified|
|[kegg_drug](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/ddi/kegg_drug/SKILL.md) ↗|Find drug interactions and combinations in kegg drug.|DrugClaw|Unspecified|
|[mecddi-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/ddi/mecddi/SKILL.md) ↗|Find drug interactions and combinations in mecddi.|DrugClaw|Unspecified|
|[oregano-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/oregano/SKILL.md) ↗|Find drug interactions and combinations in oregano.|DrugClaw|Unspecified|
|[repodb-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/repodb/SKILL.md) ↗|Find drug interactions and combinations in repodb.|DrugClaw|Unspecified|
|[RepurposeDrugs-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_repurposing/repurposedrugs/SKILL.md) ↗|Find drug interactions and combinations in RepurposeDrugs.|DrugClaw|Unspecified|
|[tooluniverse-drug-drug-interaction](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-drug-interaction/SKILL.md)|Assess drug-drug interactions — CYP metabolic interactions (substrate/inhibitor/inducer), transporter (P-gp, BCRP, OATP) effects, pharmacodynamic synergy/antagonism, and what FDA labels and DrugBank say about the pair, quoted sentence by sentence.|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-repurposing](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-repurposing/SKILL.md)|Identify drug repurposing candidates via target-based, compound-based, and disease-based strategies.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Synthesis &amp; reactions</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[nmr-processing](third_party/ESRShbb/MedChemSkills/skills/nmr-processing/SKILL.md)|Inventory NMR sources, export existing MestReNova pages, and guide evidence-based 1D NMR processing or interpretation on working copies.|MedChemSkills|MIT|
|[retrosynthesis](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/retrosynthesis/SKILL.md)|Plan synthetic routes and judge whether a proposed molecule can actually be made, using AiZynthFinder's Monte-Carlo tree search over template-derived reactions and a purchasable building-block stock.|K-Dense · Drug Discovery|MIT|
|[tooluniverse-organic-chemistry](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-organic-chemistry/SKILL.md)|Organic chemistry reasoning guide for reaction product prediction, mechanism analysis (electrophilic/nucleophilic substitution, addition, elimination, pericyclic, radical), and spectroscopy interpretation (1H/13C NMR, IR, MS).|ToolUniverse|Apache-2.0|
|[tooluniverse-reaction-engineering](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-reaction-engineering/SKILL.md)|Chemical reaction engineering for reactor sizing and design — rate laws (zero/first/second order), CSTR/PFR/batch reactor sizing, conversion, residence time, space time, and Arrhenius activation energy.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Patents &amp; pipelines</strong> (63)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[adc-landscape-monitoring](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/adc-landscape-monitoring/SKILL.md) ↗|Review ADC landscape monitoring with Patsnap.|Patsnap|Unspecified|
|[adc-patent-monitoring](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/adc-patent-monitoring/SKILL.md) ↗|Review ADC patent monitoring with Patsnap.|Patsnap|Unspecified|
|[adc-patent-weekly-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/adc-patent-weekly-report/SKILL.md) ↗|Review ADC patent weekly report with Patsnap.|Patsnap|Unspecified|
|[antibody-sequence-fto](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/antibody-sequence-fto/SKILL.md) ↗|Review antibody sequence FTO with Patsnap.|Patsnap|Unspecified|
|[assess-target-drug-bd-opportunities-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-target-drug-bd-opportunities-ls/SKILL.md) ↗|Review assess target drug bd opportunities with Patsnap.|Patsnap|Unspecified|
|[biopharma-asset-valuation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biopharma-asset-valuation/SKILL.md) ↗|Review biopharma asset valuation with Patsnap.|Patsnap|Unspecified|
|[biopharma-fto-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biopharma-fto-analysis/SKILL.md) ↗|Review biopharma FTO analysis with Patsnap.|Patsnap|Unspecified|
|[biopharma-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biopharma-patent-landscape/SKILL.md) ↗|Review biopharma patent landscape with Patsnap.|Patsnap|Unspecified|
|[biotech-pipeline-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/biotech-pipeline-landscape/SKILL.md) ↗|Review biotech pipeline landscape with Patsnap.|Patsnap|Unspecified|
|[cn-biopharma-patent-drafting](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/cn-biopharma-patent-drafting/SKILL.md) ↗|Review cn biopharma patent drafting with Patsnap.|Patsnap|Unspecified|
|[create-life-sciences-patent-report-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-life-sciences-patent-report-ls/SKILL.md) ↗|Review create life sciences patent report with Patsnap.|Patsnap|Unspecified|
|[degraders](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/degraders/SKILL.md)|Work on bifunctional degraders and molecular glues, where potency comes from a ternary complex rather than occupancy.|K-Dense · Drug Discovery|MIT|
|[drug-lifecycle-evaluation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/drug-lifecycle-evaluation/SKILL.md) ↗|Review drug lifecycle evaluation with Patsnap.|Patsnap|Unspecified|
|[drug-potential-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/drug-potential-assessment/SKILL.md) ↗|Review drug potential assessment with Patsnap.|Patsnap|Unspecified|
|[generic-drug-scout](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/generic-drug-scout/SKILL.md) ↗|Review generic drug scout with Patsnap.|Patsnap|Unspecified|
|[generic-fto-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/generic-fto-report/SKILL.md) ↗|Review generic FTO report with Patsnap.|Patsnap|Unspecified|
|[mab-fto-check](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/mab-fto-check/SKILL.md) ↗|Review mab FTO check with Patsnap.|Patsnap|Unspecified|
|[map-small-rna-patent-landscape-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/map-small-rna-patent-landscape-ls/SKILL.md) ↗|Review map small rna patent landscape with Patsnap.|Patsnap|Unspecified|
|[monitor-adc-patents-weekly-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-adc-patents-weekly-ls/SKILL.md) ↗|Review monitor ADC patents weekly with Patsnap.|Patsnap|Unspecified|
|[patent-landscape](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/patent-landscape/SKILL.md)|Find out whether a chemical series is already claimed, using SureChEMBL's patent-extracted compound corpus and, where a key is available, PatentsView for legal status and assignee history.|K-Dense · Drug Discovery|MIT|
|[patsnap-lifescience-biomarker-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-biomarker-analysis/SKILL.md)|Review biomarker analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-biomarker-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-biomarker-analysis-zhcn/SKILL.md)|Review biomarker analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-catalyst-events](third_party/patsnap/skills/life-sciences/patsnap-lifescience-catalyst-events/SKILL.md)|Review catalyst events with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-catalyst-events-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-catalyst-events-zhcn/SKILL.md)|Review catalyst events with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-clinical-outcome-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-clinical-outcome-analysis/SKILL.md)|Review clinical outcome analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-clinical-outcome-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-clinical-outcome-analysis-zhcn/SKILL.md)|Review clinical outcome analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-commercial-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-commercial-analysis/SKILL.md)|Review commercial analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-commercial-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-commercial-analysis-zhcn/SKILL.md)|Review commercial analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-company-profiling](third_party/patsnap/skills/life-sciences/patsnap-lifescience-company-profiling/SKILL.md)|Review company profiling with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-company-profiling-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-company-profiling-zhcn/SKILL.md)|Review company profiling with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-deal-intelligence](third_party/patsnap/skills/life-sciences/patsnap-lifescience-deal-intelligence/SKILL.md)|Review deal intelligence with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-deal-intelligence-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-deal-intelligence-zhcn/SKILL.md)|Review deal intelligence with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-disease-investigation](third_party/patsnap/skills/life-sciences/patsnap-lifescience-disease-investigation/SKILL.md)|Review disease investigation with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-disease-investigation-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-disease-investigation-zhcn/SKILL.md)|Review disease investigation with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-drug-development-pathway](third_party/patsnap/skills/life-sciences/patsnap-lifescience-drug-development-pathway/SKILL.md)|Review drug development pathway with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-drug-development-pathway-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-drug-development-pathway-zhcn/SKILL.md)|Review drug development pathway with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-epidemiology-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-epidemiology-analysis/SKILL.md)|Review epidemiology analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-epidemiology-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-epidemiology-analysis-zhcn/SKILL.md)|Review epidemiology analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-gwas-target-discovery](third_party/patsnap/skills/life-sciences/patsnap-lifescience-gwas-target-discovery/SKILL.md)|Review GWAS target discovery with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-gwas-target-discovery-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-gwas-target-discovery-zhcn/SKILL.md)|Review GWAS target discovery with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-patent-intelligence](third_party/patsnap/skills/life-sciences/patsnap-lifescience-patent-intelligence/SKILL.md)|Review patent intelligence with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-patent-intelligence-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-patent-intelligence-zhcn/SKILL.md)|Review patent intelligence with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-pharmaceuticals-exploration](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmaceuticals-exploration/SKILL.md)|Review pharmaceuticals exploration with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-pharmaceuticals-exploration-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmaceuticals-exploration-zhcn/SKILL.md)|Review pharmaceuticals exploration with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-pharmacovigilance](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmacovigilance/SKILL.md)|Review pharmacovigilance with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-pharmacovigilance-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-pharmacovigilance-zhcn/SKILL.md)|Review pharmacovigilance with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-precision-oncology](third_party/patsnap/skills/life-sciences/patsnap-lifescience-precision-oncology/SKILL.md)|Review precision oncology with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-precision-oncology-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-precision-oncology-zhcn/SKILL.md)|Review precision oncology with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-regulatory-analysis](third_party/patsnap/skills/life-sciences/patsnap-lifescience-regulatory-analysis/SKILL.md)|Review regulatory analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-regulatory-analysis-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-regulatory-analysis-zhcn/SKILL.md)|Review regulatory analysis with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-target-intelligence](third_party/patsnap/skills/life-sciences/patsnap-lifescience-target-intelligence/SKILL.md)|Review target intelligence with Patsnap.|Patsnap|MIT|
|[patsnap-lifescience-target-intelligence-zhcn](third_party/patsnap/skills/life-sciences/patsnap-lifescience-target-intelligence-zhcn/SKILL.md)|Review target intelligence with Patsnap.|Patsnap|MIT|
|[pharma-company-intelligence](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-company-intelligence/SKILL.md) ↗|Review pharma company intelligence with Patsnap.|Patsnap|Unspecified|
|[pharma-conference-insight-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-conference-insight-report/SKILL.md) ↗|Review pharma conference insight report with Patsnap.|Patsnap|Unspecified|
|[pharma-intelligence-brief](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-intelligence-brief/SKILL.md) ↗|Review pharma intelligence brief with Patsnap.|Patsnap|Unspecified|
|[pharma-project-initiation-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pharma-project-initiation-report/SKILL.md) ↗|Review pharma project initiation report with Patsnap.|Patsnap|Unspecified|
|[prioritize-drug-targets-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/prioritize-drug-targets-ls/SKILL.md) ↗|Review prioritize drug targets with Patsnap.|Patsnap|Unspecified|
|[screen-mab-fto-risk-ls](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/screen-mab-fto-risk-ls/SKILL.md) ↗|Review screen mab FTO risk with Patsnap.|Patsnap|Unspecified|
|[small-molecule-rd-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/small-molecule-rd-analysis/SKILL.md) ↗|Review small molecule rd analysis with Patsnap.|Patsnap|Unspecified|
|[small-rna-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/small-rna-patent-landscape/SKILL.md) ↗|Review small rna patent landscape with Patsnap.|Patsnap|Unspecified|
|[target-drug-asset-bp](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-drug-asset-bp/SKILL.md) ↗|Review target drug asset bp with Patsnap.|Patsnap|Unspecified|
|[target-drug-bd-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-drug-bd-assessment/SKILL.md) ↗|Review target drug bd assessment with Patsnap.|Patsnap|Unspecified|
|[target-drug-evidence-evaluation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/target-drug-evidence-evaluation/SKILL.md) ↗|Review target drug evidence evaluation with Patsnap.|Patsnap|Unspecified|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=discovery) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=discovery&rank=stars)

<a name="area-chemistry"></a>

## Simulation & chemistry

<details>
<summary><strong>Molecular dynamics</strong> (27)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bioemu-ensemble](third_party/devxia/pie-protein-design-skills/skills/bioemu-ensemble/SKILL.md)|Guide for using Microsoft BioEmu to generate protein equilibrium conformational ensembles from sequence alone|PIE Protein Design|MIT|
|[bioemu-sample](third_party/matsunagalab/mdclaw/skills/bioemu-sample/SKILL.md)|Generate monomer conformational source candidates with BioEmu, then hand them to MDClaw preparation.|MDClaw|MIT|
|[common](third_party/matsunagalab/mdclaw/skills/common/SKILL.md)|Display existing molecular structures, MD trajectories, or the progress of a running job: route prepared full-system views, playback and interactive rotation to Molstar (MCP viewer in Codex, an Artifact page in Claude Code, or a local browser), still images to PyMOL, and troubleshoot remote Molstar display.|MDClaw|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/md/SKILL.md)|Prepare ASE molecular-dynamics workflow tasks with backend-agnostic controls.|Computational Chemistry / ase-workflows|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/md/SKILL.md)|Prepare ABINIT molecular-dynamics task inputs from a user-provided structure and MD controls.|Computational Chemistry / dft-abinit|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/md/SKILL.md)|Prepare CP2K molecular-dynamics task inputs from a user-provided structure and MD controls.|Computational Chemistry / dft-cp2k|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/md/SKILL.md)|Prepare SIESTA molecular-dynamics task inputs from a user-provided structure and MD controls.|Computational Chemistry / dft-siesta|MIT|
|[md](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/md/SKILL.md)|Prepare DFTB+ molecular-dynamics task inputs from a user-provided structure and MD controls.|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[md-abfe](third_party/matsunagalab/mdclaw/skills/md-abfe/SKILL.md)|Absolute binding free energy of one neutral, non-covalent ligand to a protein by double decoupling with MDClaw CLI tools and OpenMM.|MDClaw|MIT|
|[md-analyze](third_party/matsunagalab/mdclaw/skills/md-analyze/SKILL.md)|Molecular dynamics trajectory analysis using MDClaw CLI tools.|MDClaw|MIT|
|[md-equilibration](third_party/matsunagalab/mdclaw/skills/md-equilibration/SKILL.md)|Standalone minimization plus equilibration of a prepared MD system using MDClaw CLI tools, including low-temperature NVT warmup, NVT heating, and optional NPT density.|MDClaw|MIT|
|[md-fep](third_party/matsunagalab/mdclaw/skills/md-fep/SKILL.md)|Relative free energy of a single point mutation (ddG of folding stability) by hybrid-topology FEP with MDClaw CLI tools and OpenMM.|MDClaw|MIT|
|[md-prepare](third_party/matsunagalab/mdclaw/skills/md-prepare/SKILL.md)|Molecular dynamics preparation with MDClaw CLI tools: acquisition, molecule selection, cleaning, solvation, and topology.|MDClaw|MIT|
|[md-production](third_party/matsunagalab/mdclaw/skills/md-production/SKILL.md)|Production molecular dynamics simulation using MDClaw CLI tools and OpenMM.|MDClaw|MIT|
|[md-report](third_party/matsunagalab/mdclaw/skills/md-report/SKILL.md)|Review existing MDClaw DAG results, explain calculation history, write evidence-backed Methods with BibTeX, or prepare an offline MDDB deposit bundle.|MDClaw|MIT|
|[md-study](third_party/matsunagalab/mdclaw/skills/md-study/SKILL.md)|Study-level planning and workflow routing for MDClaw.|MDClaw|MIT|
|[md-we](third_party/matsunagalab/mdclaw/skills/md-we/SKILL.md)|Weighted ensemble (WE) kinetics with MDClaw CLI tools and OpenMM: rate constants and mean first-passage times of folding, conformational change, ligand unbinding or binding, from unbiased dynamics.|MDClaw|MIT|
|[molclaw-goca-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-goca-tool/SKILL.md)|Organize coarse-grained GoCa simulations and review output.|MolClaw|MIT|
|[molclaw-openawsem-tool](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-openawsem-tool/SKILL.md)|Organize coarse-grained protein simulations in OpenAWSEM.|MolClaw|MIT|
|[molclaw-protein-openmm](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-openmm/SKILL.md)|Analyze protein dynamics with OpenMM.|MolClaw|MIT|
|[molclaw-run-bioemu](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-run-bioemu/SKILL.md)|Sample protein conformational ensembles with BioEmu.|MolClaw|MIT|
|[molecular-dynamics](third_party/ssinder/bioinformatics-agent-skills/skills/molecular-dynamics/SKILL.md)|Use when trajectory RMSD or RMSF, PCA, conformational clustering, hydrogen-bond occupancy, Ramachandran plots or solvent-accessible surface analysis is requested.|Bioinformatics Agent|MIT|
|[molecular-dynamics](third_party/K-Dense-AI/scientific-agent-skills/skills/molecular-dynamics/SKILL.md)|Runs and analyzes molecular dynamics simulations with OpenMM and MDAnalysis.|K-Dense AI|MIT|
|[molecular-dynamics](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/molecular-dynamics/SKILL.md)|Run and analyze molecular dynamics simulations with OpenMM and MDAnalysis.|K-Dense · Drug Discovery|MIT|
|[openmm](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/SKILL.md) ↗|Review OpenMM models, force fields, integrators and simulation performance.|OpenMM · AREX|Mixed|
|[simulation-workflows](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/simulation-workflows/SKILL.md) ↗|Review OpenMM simulation workflows for molecular simulations.|OpenMM · AREX|Mixed|
|[tooluniverse-computational-biophysics](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-computational-biophysics/SKILL.md)|Solve quantitative problems in biophysics — pharmacokinetics (PK volume of distribution, clearance, half-life), epidemiology (R0, attack rate), toxicology (LD50, NOAEL), population genetics (Hardy-Weinberg, Fst), enzyme kinetics (Michaelis-Menten), thermodynamics.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Conformations &amp; trajectories</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[alphaflow-ensemble](third_party/devxia/pie-protein-design-skills/skills/alphaflow-ensemble/SKILL.md)|Conformational ensemble generation with AlphaFlow — flow-matching-based AlphaFold for generating diverse protein conformations and dynamics (AlphaFlow-PDB, AlphaFlow-MD, ESMFlow)|PIE Protein Design|MIT|
|[molclaw-conformational-sampling-analysis](third_party/InternScience/MolClaw/skills/L2_workflows/07-conformational-sampling-analysis.md) · Workflow|Protein conformational sampling and analysis: coarse-grained and all-atom simulation, full-atom reconstruction, multi-conformation pocket identification, and cryptic pocket discovery.|MolClaw|MIT|

</details>

<details>
<summary><strong>Free energy</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[free-energy-perturbation](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/free-energy-perturbation/SKILL.md)|Compute relative and absolute binding free energies with the Open Free Energy toolkit — the rigorous alchemical alternative to docking scores when a congeneric series needs reliable potency ranking.|K-Dense · Drug Discovery|MIT|
|[molclaw-binding-free-energy-calculation](third_party/InternScience/MolClaw/skills/L2_workflows/06-binding-free-energy-calculation.md) · Workflow|Binding free energy calculation using MD simulation and MM-PBSA/GBSA methods.|MolClaw|MIT|
|[molclaw-mmpbsa-toolkit](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-mmpbsa-toolkit/SKILL.md)|Estimate molecular binding free energy with MM/PBSA.|MolClaw|MIT|
|[molclaw-protein-ligand-mmpbsa](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-protein-ligand-mmpbsa/SKILL.md)|Execution-ready protein-ligand MM/GB(PB)SA workflow with explicit MCP handoffs and optional analysis.|MolClaw|MIT|

</details>

<details>
<summary><strong>Force fields</strong> (10)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[antechamber](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-dynamics/antechamber/SKILL.md)|A command-line tool in AmberTools for preparing small molecules or non-standard residues within GAFF/AMBER-compatible chemical space for molecular mechanics simulations, by automating atom/bond typing, charge generation or import.|Computational Chemistry|LGPL-3.0-or-later|
|[cupotential-benchmark](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-benchmark/SKILL.md)|Benchmark cuPotential against stock OpenMM on a user's molecular system while checking accuracy and matching simulation settings.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cupotential-custom-potentials](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-custom-potentials/SKILL.md)|Build and validate cuPotential custom pair potentials through its OpenMM expression API, including WCA, LJ fusion, soft-core interactions and live globals.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cupotential-openmm](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-openmm/SKILL.md)|Adapt an OpenMM simulation to cuPotential, run NVT or NPT, and save or resume checkpoints while preserving the supplied force field and simulation settings.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cupotential-validate](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-validate/SKILL.md)|Investigate cuPotential energy or force differences, validate a converted simulation, and assess numerical or physical simulation failures.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[custom-forces-integrators](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/custom-forces-integrators/SKILL.md) ↗|Review OpenMM custom forces integrators for molecular simulations.|OpenMM · AREX|Mixed|
|[development-extensions](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/development-extensions/SKILL.md) ↗|Review OpenMM development extensions for molecular simulations.|OpenMM · AREX|Mixed|
|[force-fields-modeling](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/force-fields-modeling/SKILL.md) ↗|Review OpenMM force fields modeling for molecular simulations.|OpenMM · AREX|Mixed|
|[packmol-generate-mixture](third_party/jinzhezenggroup/computational-chemistry-agent-skills/data-processing/packmol-generate-mixture/SKILL.md)|A tool for generating initial packed molecular configurations (XYZ format) from single-molecule structures by calculating box dimensions, writing input scripts, and executing Packmol.|Computational Chemistry|LGPL-3.0-or-later|
|[platforms-performance](https://github.com/VectorSpaceLab/AREX-Skill/blob/ac3fe1afa80fb9a09775ecfb2b6cc3ba850a2db6/skills/repositories/repo-skills/openmm/sub-skills/platforms-performance/SKILL.md) ↗|Review OpenMM platforms performance for molecular simulations.|OpenMM · AREX|Mixed|

</details>

<details>
<summary><strong>Quantum chemistry &amp; materials</strong> (57)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[alloy-composition-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/alloy-composition-search/SKILL.md) ↗|Review alloy composition search with Patsnap.|Patsnap|Unspecified|
|[alloy-composition-search-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/alloy-composition-search-zhcn/SKILL.md) ↗|Review alloy composition search with Patsnap.|Patsnap|Unspecified|
|[ase](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/SKILL.md)|Unified ASE router skill with a tree of subskills for static/relax/MD/NEB workflows and backend adapters (GPAW, MACE).|Computational Chemistry|MIT|
|[ase-calculators](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-calculators/SKILL.md)|Route ASE calculator-backend requests to adapter subskills based on backend choice.|Computational Chemistry|MIT|
|[ase-workflows](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/SKILL.md)|Route ASE atomistic workflow requests to task-specific subskills based on user intent.|Computational Chemistry|MIT|
|[band](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/band/SKILL.md)|Prepare GPAW band-structure workflow scripts from existing ground-state context and user-specified k-path settings.|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[band](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/band/SKILL.md)|Prepare VASP band-structure workflow inputs from existing SCF context and user-specified band-path settings.|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[dft-abinit](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/SKILL.md)|Route ABINIT requests to task-specific subskills based on user intent.|Computational Chemistry|MIT|
|[dft-cp2k](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/SKILL.md)|Route CP2K requests to task-specific subskills based on user intent.|Computational Chemistry|MIT|
|[dft-gpaw](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/SKILL.md)|Route GPAW DFT requests to task-specific subskills based on user intent.|Computational Chemistry|LGPL-3.0-or-later|
|[dft-qe](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-qe/SKILL.md)|Generate Quantum ESPRESSO DFT input tasks from a user-provided structure plus user-specified DFT settings.|Computational Chemistry|LGPL-3.0-or-later|
|[dft-siesta](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/SKILL.md)|Route SIESTA requests to task-specific subskills based on user intent.|Computational Chemistry|MIT|
|[dft-vasp](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/SKILL.md)|Route VASP DFT requests to task-specific subskills based on user intent.|Computational Chemistry|LGPL-3.0-or-later|
|[dftbplus](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/SKILL.md)|Route DFTB+ requests to task-specific subskills based on user intent.|Computational Chemistry|LGPL-3.0-or-later|
|[dos](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/dos/SKILL.md)|Prepare GPAW DOS workflow scripts from existing ground-state context and user-specified DOS settings.|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[dos](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/dos/SKILL.md)|Prepare VASP DOS workflow inputs from existing SCF artifacts and user-specified DOS settings.|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/electronic/SKILL.md)|Prepare ABINIT electronic-analysis task inputs from prior converged context.|Computational Chemistry / dft-abinit|MIT|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/electronic/SKILL.md)|Prepare CP2K electronic-analysis task inputs from prior converged context.|Computational Chemistry / dft-cp2k|MIT|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/electronic/SKILL.md)|Prepare SIESTA electronic-analysis task inputs from prior converged context.|Computational Chemistry / dft-siesta|MIT|
|[electronic](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/electronic/SKILL.md)|Prepare DFTB+ electronic-analysis task inputs based on prior ground-state context.|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[gjf-flux](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/gjf-flux/SKILL.md)|Assemble and extract Gaussian .gjf input file sections (directives, route, title, molecule blocks, appendices) and build single- or multi-step Link1 jobs from modular component files.|Computational Chemistry|LGPL-3.0-or-later|
|[gpaw](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-calculators/gpaw/SKILL.md)|Configure ASE GPAW calculator adapter settings for ASE workflows.|Computational Chemistry|MIT|
|[mace](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-calculators/mace/SKILL.md)|Configure ASE MACE calculator adapter settings for ASE workflows.|Computational Chemistry|MIT|
|[neb](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/neb/SKILL.md)|Prepare ASE NEB workflow tasks with backend-agnostic controls.|Computational Chemistry|MIT|
|[phonopy](third_party/jinzhezenggroup/computational-chemistry-agent-skills/analysis/phonopy/SKILL.md)|General phonon-workflow skill built around phonopy, independent of force backend.|Computational Chemistry|LGPL-3.0-or-later|
|[pycalphad](third_party/K-Dense-AI/scientific-agent-skills/skills/pycalphad/SKILL.md)|Computes finite-temperature CALPHAD equilibria, phase fractions, and phase compositions from thermodynamic TDB databases using pycalphad.|K-Dense AI|MIT|
|[pymatgen](third_party/K-Dense-AI/scientific-agent-skills/skills/pymatgen/SKILL.md)|Analyzes, validates, converts, and transforms materials structures and computed materials data with pymatgen.|K-Dense AI|MIT|
|[pymatgen-structure](third_party/jinzhezenggroup/computational-chemistry-agent-skills/data-processing/pymatgen-structure/SKILL.md)|Structure manipulation and crystal analysis workflows based on pymatgen.|Computational Chemistry|LGPL-3.0-or-later|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/relax/SKILL.md)|Prepare ASE geometry-optimization workflow tasks with backend-agnostic controls.|Computational Chemistry / ase-workflows|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/relax/SKILL.md)|Prepare ABINIT geometry-relaxation task inputs from a user-provided structure and optimization settings.|Computational Chemistry / dft-abinit|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/relax/SKILL.md)|Prepare CP2K geometry-relaxation task inputs from a user-provided structure and optimization settings.|Computational Chemistry / dft-cp2k|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/relax/SKILL.md)|Prepare GPAW geometry-relaxation task inputs/scripts from a user-provided structure and essential optimization settings.|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/relax/SKILL.md)|Prepare SIESTA geometry-relaxation task inputs from a user-provided structure and optimization settings.|Computational Chemistry / dft-siesta|MIT|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/relax/SKILL.md)|Prepare VASP geometry-relaxation input tasks from a user-provided structure and essential DFT settings.|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[relax](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/relax/SKILL.md)|Prepare DFTB+ geometry-relaxation task inputs from a user-provided structure and optimization settings.|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[rowan](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/rowan/SKILL.md) ↗|Review molecular models and simulation results in the Rowan platform.|K-Dense AI|Proprietary|
|[rowan](https://github.com/K-Dense-AI/drug-discovery-agent-skills/blob/bad5374b43ee2f76692fcb01f182f4440218909a/skills/rowan/SKILL.md) ↗|Review molecular models and simulation results in the Rowan platform.|K-Dense · Drug Discovery|Proprietary|
|[run-gauss](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/run-gauss/SKILL.md)|Acts as a knowledge base providing environment checklists, directory/scratch management, and bash command templates.|Computational Chemistry|LGPL-3.0-or-later|
|[scout-tech-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/scout-tech-landscape/SKILL.md) ↗|Review scout tech landscape with Patsnap.|Patsnap|Unspecified|
|[scout-tech-landscape-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/scout-tech-landscape-zhcn/SKILL.md) ↗|Review scout tech landscape with Patsnap.|Patsnap|Unspecified|
|[solve-tech-problems](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/solve-tech-problems/SKILL.md) ↗|Review solve tech problems with Patsnap.|Patsnap|Unspecified|
|[solve-tech-problems-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/solve-tech-problems-zhcn/SKILL.md) ↗|Review solve tech problems with Patsnap.|Patsnap|Unspecified|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/atomistic-workflows/ase/ase-workflows/static/SKILL.md)|Prepare ASE static (single-point) workflow tasks with backend-agnostic workflow controls.|Computational Chemistry / ase-workflows|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-abinit/static/SKILL.md)|Prepare ABINIT single-point (static) task inputs from a user-provided structure and essential DFT settings.|Computational Chemistry / dft-abinit|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-cp2k/static/SKILL.md)|Prepare CP2K single-point (static) task inputs from a user-provided structure and essential DFT settings.|Computational Chemistry / dft-cp2k|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-gpaw/static/SKILL.md)|Prepare GPAW static SCF task inputs/scripts from a user-provided structure and essential DFT settings.|Computational Chemistry / dft-gpaw|LGPL-3.0-or-later|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-siesta/static/SKILL.md)|Prepare SIESTA single-point (static) task inputs from a user-provided structure and essential DFT settings.|Computational Chemistry / dft-siesta|MIT|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dft-vasp/static/SKILL.md)|Prepare VASP static SCF input tasks from a user-provided structure and essential DFT settings.|Computational Chemistry / dft-vasp|LGPL-3.0-or-later|
|[static](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/dftbplus/static/SKILL.md)|Prepare DFTB+ single-point (static) task inputs from a user-provided structure and essential SCC/settings choices.|Computational Chemistry / dftbplus|LGPL-3.0-or-later|
|[tech-to-product](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/tech-to-product/SKILL.md) ↗|Review tech to product with Patsnap.|Patsnap|Unspecified|
|[tech-to-product-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/tech-to-product-zhcn/SKILL.md) ↗|Review tech to product with Patsnap.|Patsnap|Unspecified|
|[tooluniverse-inorganic-physical-chemistry](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-inorganic-physical-chemistry/SKILL.md)|Inorganic chemistry, physical chemistry, and materials science — crystal structures, coordination chemistry, lattice parameters, thermodynamic properties, electronic structure.|ToolUniverse|Apache-2.0|
|[understand-technology](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/understand-technology/SKILL.md) ↗|Review understand technology with Patsnap.|Patsnap|Unspecified|
|[understand-technology-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/materials/understand-technology-zhcn/SKILL.md) ↗|Review understand technology with Patsnap.|Patsnap|Unspecified|
|[xtb](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/xtb/SKILL.md)|Prepare and explain xTB semiempirical quantum-chemistry workflows for single-point energy, forces, charges, dipole, geometry optimization, and molecular dynamics.|Computational Chemistry|LGPL-3.0-or-later|
|[xtbloom-integrate-ase-dpdata](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/xtbloom-integrate-ase-dpdata/SKILL.md)|Integrate xTBloom with ASE or dpdata for molecular energy, force, charge, labeling, relaxation, optimizer, or dynamics workflows.|Computational Chemistry|LGPL-3.0|
|[xtbloom-run-python-inference](third_party/jinzhezenggroup/computational-chemistry-agent-skills/quantum-chemistry/xtbloom-run-python-inference/SKILL.md)|Write, review, and run high-level xTBloom Python GFN2-xTB inference with Calculator, Structure, and BatchCalculator, including single systems, repeated geometry updates, heterogeneous ragged batches, backend selection, units.|Computational Chemistry|LGPL-3.0|

</details>

<details>
<summary><strong>Machine learning potentials</strong> (11)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[deepmd-finetune-dpa3](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/deepmd-finetune-dpa3/SKILL.md)|Fine-tune a DPA3 model in DeePMD-kit using the PyTorch backend.|Computational Chemistry|LGPL-3.0-or-later|
|[deepmd-python-inference](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/deepmd-python-inference/SKILL.md)|Run Python inference with DeePMD-kit models using the DeepPot API.|Computational Chemistry|LGPL-3.0-or-later|
|[deepmd-train](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/deepmd-train/SKILL.md)|Train DeePMD-kit models with progressive disclosure.|Computational Chemistry|LGPL-3.0-or-later|
|[dpdata-cli](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdata-cli/SKILL.md)|Convert and manipulate atomic simulation data formats using dpdata CLI.|Computational Chemistry|LGPL-3.0|
|[dpdata-driver](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdata-driver/SKILL.md)|Use dpdata Python Driver plugins to label systems (energies/forces/virials) via System.predict(), list available drivers, and build Driver objects (ase/deepmd/gaussian/sqm/hybrid).|Computational Chemistry|LGPL-3.0-or-later|
|[dpdata-minimizer](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdata-minimizer/SKILL.md)|Minimize geometries with dpdata minimizer plugins via System.minimize(), including how minimizers relate to drivers (ASEMinimizer needs a dpdata Driver) and how to list supported minimizers (ase/sqm).|Computational Chemistry|LGPL-3.0|
|[dpdisp-submit](third_party/jinzhezenggroup/computational-chemistry-agent-skills/tools/dpdisp-submit/SKILL.md)|Run Shell commands as computational jobs, on local machines or HPC clusters, through Shell, Slurm, PBS, LSF, Bohrium, etc.|Computational Chemistry|LGPL-3.0-or-later|
|[dpgen-simplify](third_party/jinzhezenggroup/computational-chemistry-agent-skills/machine-learning-potentials/dpgen-simplify/SKILL.md)|Prepare, explain, validate, and run DP-GEN simplify workflows for reducing repeated or redundant DeepMD datasets.|Computational Chemistry|LGPL-3.0-or-later|
|[lammps-deepmd](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-dynamics/lammps-deepmd/SKILL.md)|A tool and knowledge base for running molecular dynamics (MD) simulations in LAMMPS with the DeePMD-kit plugin.|Computational Chemistry|LGPL-3.0-or-later|
|[lammps-reaxff](third_party/jinzhezenggroup/computational-chemistry-agent-skills/molecular-dynamics/lammps-reaxff/SKILL.md)|Run reactive molecular dynamics simulations in LAMMPS with the ReaxFF potential, including preparing input scripts (pair_style reaxff + fix qeq/reaxff), mapping LAMMPS atom types to elements via pair_coeff.|Computational Chemistry|LGPL-3.0-or-later|
|[reacnetgenerator](third_party/jinzhezenggroup/computational-chemistry-agent-skills/analysis/reacnetgenerator/SKILL.md)|Run ReacNetGenerator on reactive MD trajectories to generate reaction networks and reports.|Computational Chemistry|LGPL-3.0-or-later|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=chemistry) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=chemistry&rank=stars)

<a name="area-clinical"></a>

## Clinical research

<details>
<summary><strong>Disease &amp; phenotype</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[sematyp](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_disease/sematyp/SKILL.md) ↗|Find disease associations in sematyp.|DrugClaw|Unspecified|
|[tooluniverse-aging-senescence](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-aging-senescence/SKILL.md)|Aging biology, cellular senescence, and longevity research.|ToolUniverse|Apache-2.0|
|[tooluniverse-disease-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-disease-research/SKILL.md)|Generate comprehensive disease research reports covering genetics (causal genes, GWAS, OMIM), pathways (Reactome, KEGG), drugs (existing therapies, repurposing candidates), clinical trials, epidemiology (prevalence, incidence), and phenotypes (HPO).|ToolUniverse|Apache-2.0|
|[tooluniverse-infectious-disease](THIRD_PARTY_NOTICES.md#source-register) ↗|infectious disease · Disease &amp; phenotype|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Precision oncology</strong> (5)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[cbioportal-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cbioportal-skill/SKILL.md) ↗|Find cancer genomics studies in cbioportal.|Life Sciences Research|Unspecified|
|[cbioportal-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/cbioportal-skill/SKILL.md) ↗|Find cancer genomics studies in cbioportal.|Life Sciences Databases|Provider terms|
|[tooluniverse-cancer-classification](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cancer-classification/SKILL.md)|Translate free-text tumor descriptions to OncoTree codes and resolve cancer subtypes/tissue hierarchy.|ToolUniverse|Apache-2.0|
|[tooluniverse-cancer-genomics-tcga](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cancer-genomics-tcga/SKILL.md)|TCGA/GDC cancer genomics analysis — cohort construction, clinical metadata retrieval, somatic mutation frequencies, survival analysis, and multi-omics integration.|ToolUniverse|Apache-2.0|
|[tooluniverse-precision-oncology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-precision-oncology/SKILL.md)|Cancer treatment recommendations from molecular profile (mutations + cancer type + biomarkers) — FDA-approved + investigational therapies, resistance mechanisms, matching clinical trials, prognosis.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Biomarkers &amp; diagnostics</strong> (5)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[biomarker-discovery](third_party/awslabs/hcls-agent-skills/skills/biomarker-discovery/SKILL.md)|Reason about biomarker discovery and validation in HCLS — classifying biomarker intent, choosing feature-selection and cross-validation strategies, avoiding leakage, and planning external replication.|AWS HCLS|MIT-0|
|[organ-aging-studio](third_party/ClawBio/ClawBio/skills/organ-aging-studio/SKILL.md)|Interactive Goeminne proteomic aging clock with organ filters and per-protein contribution breakdown (protein NPX × coefficient).|ClawBio|MIT|
|[tooluniverse-diagnostic-test-evaluation](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-diagnostic-test-evaluation/SKILL.md)|Diagnostic test / biomarker accuracy — sensitivity, specificity, PPV, NPV, likelihood ratios, accuracy from a 2x2 table; ROC curve, AUC, and the optimal cutoff (Youden) for a continuous biomarker; and post-test probability via Bayes.|ToolUniverse|Apache-2.0|
|[tooluniverse-precision-medicine-stratification](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-precision-medicine-stratification/SKILL.md)|Patient stratification for precision medicine — integrate genomic, clinical, and therapeutic data to split patients into responder/non-responder groups, risk tiers, or treatment-decision groups.|ToolUniverse|Apache-2.0|
|[translational-research](third_party/awslabs/hcls-agent-skills/skills/translational-research/SKILL.md)|Reason about translational research problems in HCLS — especially neurology and hypothesis validation.|AWS HCLS|MIT-0|

</details>

<details>
<summary><strong>Clinical trials</strong> (14)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[cdisc-compliance](third_party/awslabs/hcls-agent-skills/skills/cdisc-compliance/SKILL.md)|Reason about CDISC SDTM and ADaM implementation for regulatory submissions.|AWS HCLS|MIT-0|
|[clinical-data-standards](third_party/awslabs/hcls-agent-skills/skills/clinical-data-standards/SKILL.md)|Reason about clinical data terminology standards — MedDRA hierarchy (LLT→PT→HLT→HLGT→SOC), ICD-10 code structure and grouping, SNOMED CT concept model, LOINC panel relationships, and mapping decisions between systems.|AWS HCLS|MIT-0|
|[clinical-trial-finder](third_party/ClawBio/ClawBio/skills/clinical-trial-finder/SKILL.md)|Find clinical trials for a gene, variant, or condition from ClinicalTrials.gov + EUCTR, with FHIR R4 output|ClawBio|MIT|
|[clinical-trial-ipd-sim](third_party/RConsortium/pharma-skills/clinical-trial-ipd-sim/SKILL.md)|End-to-end R workflow to simulate individual patient data (IPD) for a registered clinical trial using a g-formula causal-DAG simulator.|R Consortium|MIT|
|[clinical-trials-database](third_party/google-deepmind/science-skills/skills/clinical_trials_database/SKILL.md)|Query ClinicalTrials.gov via APIv2.|DeepMind Science|Apache-2.0|
|[clinicaltrials](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/clinicaltrials/SKILL.md)|Search the ClinicalTrials.gov registry through its version 2 REST API for interventional and observational studies, their phases, enrolment, endpoints, sponsors, and posted results.|K-Dense · Drug Discovery|MIT|
|[clinicaltrials-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinicaltrials-skill/SKILL.md) ↗|Find trial registrations and outcomes in clinicaltrials.|Life Sciences Research|Unspecified|
|[clinicaltrials-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/clinicaltrials-skill/SKILL.md) ↗|Find trial registrations and outcomes in clinicaltrials.|Life Sciences Databases|Provider terms|
|[edc-data-validation](third_party/awslabs/hcls-agent-skills/skills/edc-data-validation/SKILL.md)|Generate code for EDC export validation, clinical data range checks, cross-form consistency checks, SDTM structure validation, controlled terminology verification, and define.xml generation.|AWS HCLS|MIT-0|
|[gsdose](third_party/RConsortium/pharma-skills/gsdose/SKILL.md)|Design and analyze inferentially seamless phase 2/3 adaptive trials with dose selection in the phase 2 part, multi-arm multi-stage (MAMS) group sequential designs for oncology survival endpoints.|R Consortium|MIT|
|[paperclip](third_party/K-Dense-AI/scientific-agent-skills/skills/paperclip/SKILL.md)|Searches and reads biomedical papers, FDA/PMDA/EMA documents, clinical trials, and protein records with the GXL Paperclip CLI and Python SDK.|K-Dense AI|MIT|
|[tooluniverse-clinical-trial-design](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-trial-design/SKILL.md)|Strategic clinical trial design feasibility assessment.|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-trial-matching](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-trial-matching/SKILL.md)|AI-driven patient-to-trial matching for precision oncology and rare-disease care.|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-trial-protocol](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-trial-protocol/SKILL.md)|Generate a full clinical trial protocol document (ICH E6(R2)/FDA-style) for a drug or medical device, including background, objectives/endpoints, study design, population/eligibility, intervention details, assessment schedule.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Real-world data &amp; epidemiology</strong> (5)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[pharmacoepidemiology](third_party/awslabs/hcls-agent-skills/skills/pharmacoepidemiology/SKILL.md)|Reason about pharmacoepidemiologic study design for causal inference from real-world data, choosing active comparator new-user designs, emulating target trials, avoiding immortal time bias.|AWS HCLS|MIT-0|
|[rwd-cohort-analysis](third_party/awslabs/hcls-agent-skills/skills/rwd-cohort-analysis/SKILL.md)|Real-world data cohort analysis pipeline for claims and EHR data, cohort identification with ICD-10, NDC, and CPT codes, medication adherence metrics (PDC/MPR), propensity score estimation and balance diagnostics.|AWS HCLS|MIT-0|
|[tooluniverse-clinical-data-integration](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-data-integration/SKILL.md)|End-to-end drug safety review integrating FDA labels, FAERS adverse event reports, PRR/ROR disproportionality, pharmacogenomic biomarkers, clinical trial data, and published literature.|ToolUniverse|Apache-2.0|
|[tooluniverse-cost-effectiveness](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cost-effectiveness/SKILL.md)|Health-economic / cost-effectiveness analysis (CEA) for comparing health interventions by cost and health benefit (QALYs).|ToolUniverse|Apache-2.0|
|[tooluniverse-epidemiological-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-epidemiological-analysis/SKILL.md)|End-to-end observational epidemiology analysis — from research question (PECO Population/Exposure/Comparator/Outcome) to publication-ready statistical report.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Clinical informatics</strong> (21)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[claims-analytics](third_party/awslabs/hcls-agent-skills/skills/claims-analytics/SKILL.md)|Pipeline skill for healthcare claims data parsing, analysis, and fraud detection.|AWS HCLS|MIT-0|
|[claims-billing-rules](third_party/awslabs/hcls-agent-skills/skills/claims-billing-rules/SKILL.md)|Reasoning skill for healthcare claims billing rules and fraud detection logic.|AWS HCLS|MIT-0|
|[clinical-decision-support](third_party/K-Dense-AI/scientific-agent-skills/skills/clinical-decision-support/SKILL.md)|Prepares and validates research-only clinical decision-support evaluation, evidence-profile, cohort, survival, biomarker/model, privacy, and governance artifacts.|K-Dense AI|MIT|
|[clinical-reports](third_party/K-Dense-AI/scientific-agent-skills/skills/clinical-reports/SKILL.md)|Creates safety-bounded draft structures and runs local deterministic checks for clinical case, diagnostic, trial, safety, and aggregate research reports.|K-Dense AI|MIT|
|[coordination-of-benefits](third_party/awslabs/hcls-agent-skills/skills/coordination-of-benefits/SKILL.md)|Reasoning skill for Coordination of Benefits (COB) determination in healthcare claims.|AWS HCLS|MIT-0|
|[ehr-data-parsing](third_party/awslabs/hcls-agent-skills/skills/ehr-data-parsing/SKILL.md)|Parse and extract clinical data from HL7v2 messages and FHIR R4 resources using Python.|AWS HCLS|MIT-0|
|[hedis-measure-specification](third_party/awslabs/hcls-agent-skills/skills/hedis-measure-specification/SKILL.md)|Reasoning skill for HEDIS measure specification, enrollment logic, exclusion evaluation, NCQA audit requirements, and care gap prioritization.|AWS HCLS|MIT-0|
|[ncbi-clinicaltables-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-clinicaltables-skill/SKILL.md) ↗|Find clinical vocabulary and codes in ncbi-clinicaltables.|Life Sciences Research|Unspecified|
|[ncbi-clinicaltables-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-clinicaltables-skill/SKILL.md) ↗|Find clinical vocabulary and codes in ncbi-clinicaltables.|Life Sciences Databases|Provider terms|
|[pa-clinical-policy](third_party/awslabs/hcls-agent-skills/skills/pa-clinical-policy/SKILL.md)|Reasoning skill for prior authorization clinical policy evaluation.|AWS HCLS|MIT-0|
|[pa-decision-automation](third_party/awslabs/hcls-agent-skills/skills/pa-decision-automation/SKILL.md)|Pipeline skill for automating prior authorization decision workflows.|AWS HCLS|MIT-0|
|[provider-denial-workup](third_party/awslabs/hcls-agent-skills/skills/provider-denial-workup/SKILL.md)|Reasoning skill for healthcare revenue cycle denial management.|AWS HCLS|MIT-0|
|[pyhealth](third_party/K-Dense-AI/scientific-agent-skills/skills/pyhealth/SKILL.md)|Organize electronic health records for clinical machine learning studies.|K-Dense AI|MIT|
|[quality-measures](third_party/awslabs/hcls-agent-skills/skills/quality-measures/SKILL.md)|Pipeline skill for computing HEDIS quality measures from claims and clinical data.|AWS HCLS|MIT-0|
|[risk-adjustment](third_party/awslabs/hcls-agent-skills/skills/risk-adjustment/SKILL.md)|Pipeline skill for CMS-HCC risk adjustment calculation and coding gap identification.|AWS HCLS|MIT-0|
|[risk-adjustment-strategy](third_party/awslabs/hcls-agent-skills/skills/risk-adjustment-strategy/SKILL.md)|Reasoning skill for CMS-HCC risk adjustment strategy and methodology.|AWS HCLS|MIT-0|
|[risk-stratification-indices](third_party/awslabs/hcls-agent-skills/skills/risk-stratification-indices/SKILL.md)|Reasoning skill for clinical risk stratification index selection and interpretation.|AWS HCLS|MIT-0|
|[tooluniverse-clinical-guidelines](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-guidelines/SKILL.md)|Search and retrieve clinical practice guidelines from 12+ authoritative sources — NICE, WHO, NCCN, AHA, ADA, SIGN, USPSTF, IDSA, NIH consensus, ESMO/ESC/EASL European societies, and US specialty associations.|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-risk-scoring](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-risk-scoring/SKILL.md)|Compute and interpret validated bedside clinical risk scores and pretest probabilities for an INDIVIDUAL patient — pick the right score for the scenario, gather inputs, run the deterministic calculator tool, and read the result against an interpretation table.|ToolUniverse|Apache-2.0|
|[tooluniverse-clinical-terminology-lookup](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-clinical-terminology-lookup/SKILL.md)|Fast autocomplete/normalization lookups against the NLM Clinical Table Search Service, resolve a partial or informal drug name to its RxTerms display name and RxCUI.|ToolUniverse|Apache-2.0|
|[treatment-plans](third_party/K-Dense-AI/scientific-agent-skills/skills/treatment-plans/SKILL.md)|Formats and structurally validates local treatment-plan documentation after clinical decisions have already been supplied and verified by authorized licensed professionals.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Regulation &amp; safety</strong> (20)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[admiral](third_party/RConsortium/pharma-skills/admiral/SKILL.md)|Find ADaM derivation conventions and select a dataset-specific admiral guide.|R Consortium|MIT|
|[admiral-adae](third_party/RConsortium/pharma-skills/admiral/admiral-adae/SKILL.md)|Derives an ADaM Adverse Events Analysis Dataset (ADAE) using the {admiral} R package and pharmaverse ecosystem.|R Consortium|MIT|
|[admiral-adrs](third_party/RConsortium/pharma-skills/admiral/admiral-adrs/SKILL.md)|Derives an ADaM Tumor Response Analysis Dataset (ADRS) using the {admiral} and {admiralonco} R packages.|R Consortium|MIT|
|[admiral-adsl](third_party/RConsortium/pharma-skills/admiral/admiral-adsl/SKILL.md)|Derives an ADaM Subject-Level Analysis Dataset (ADSL) using the {admiral} R package and pharmaverse ecosystem.|R Consortium|MIT|
|[admiral-adtte](third_party/RConsortium/pharma-skills/admiral/admiral-adtte/SKILL.md)|Derives an ADaM Time-to-Event Analysis Dataset (ADTTE) using the {admiral} R package.|R Consortium|MIT|
|[admiral-bds](third_party/RConsortium/pharma-skills/admiral/admiral-bds/SKILL.md)|Derives ADaM Basic Data Structure (BDS) datasets using the {admiral} R package.|R Consortium|MIT|
|[ADReCS-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/adrecs/SKILL.md) ↗|Find safety reports and regulatory records in ADReCS.|DrugClaw|Unspecified|
|[faers-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/faers/SKILL.md) ↗|Find safety reports and regulatory records in faers.|DrugClaw|Unspecified|
|[fda](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/fda/SKILL.md) ↗|Use fda to explore safety reports and regulatory records.|VenusFactory2|VenusFactory NC|
|[medical-device-software-compliance](third_party/awslabs/hcls-agent-skills/skills/medical-device-software-compliance/SKILL.md)|Reason about SaMD (Software as a Medical Device) regulatory compliance for FDA, EU MDR, and global submissions.|AWS HCLS|MIT-0|
|[nsides-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/nsides/SKILL.md) ↗|Find safety reports and regulatory records in nsides.|DrugClaw|Unspecified|
|[openfda](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/openfda/SKILL.md)|Query the FDA's public openFDA APIs for post-market drug data — FAERS adverse-event reports, Drugs@FDA approval and submission history, Structured Product Labels including boxed warnings, the National Drug Code directory, recall enforcement reports, and drug shortages.|K-Dense · Drug Discovery|MIT|
|[openfda-database](third_party/google-deepmind/science-skills/skills/openfda_database/SKILL.md)|Query, search, and download data from the openFDA API for drugs, devices, foods, tobacco, cosmetics, animal and veterinary products, substances, and transparency data.|DeepMind Science|Apache-2.0|
|[sdtm-oak](third_party/RConsortium/pharma-skills/sdtm-oak/SKILL.md)|Derives CDISC SDTM domains from raw clinical (EDC/eCRF) data using the {sdtm.oak} R package.|R Consortium|MIT|
|[sider](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/adr/sider/SKILL.md) ↗|Find safety reports and regulatory records in sider.|DrugClaw|Unspecified|
|[submission-reviewability](third_party/RConsortium/pharma-skills/submission-reviewability/SKILL.md)|Check whether an R-based regulatory submission package (ADaM/TLF programs, analysis scripts, renv/package lists, ADRG) can be reproduced and inspected by an FDA reviewer.|R Consortium|MIT|
|[tooluniverse-adverse-event-detection](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-adverse-event-detection/SKILL.md)|Detect and analyze adverse drug event signals using FDA FAERS reports, drug labels, and disproportionality statistics (PRR, ROR, IC).|ToolUniverse|Apache-2.0|
|[tooluniverse-drug-regulatory](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-drug-regulatory/SKILL.md)|Drug regulatory and approval research — FDA substance registry, ATC/EPC classification, EMA decisions, generic-drug status, FDA Orange Book exclusivity, NDA/BLA pathways.|ToolUniverse|Apache-2.0|
|[tooluniverse-pharmacovigilance](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-pharmacovigilance/SKILL.md)|Drug safety and adverse event analysis — FAERS spontaneous-report mining, FDA black-box warnings, signal detection (PRR, ROR, IC), risk factors by demographic/comorbidity, label change tracking, and SIDER curated label-derived side-effect frequencies.|ToolUniverse|Apache-2.0|
|[tooluniverse-product-safety-surveillance](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-product-safety-surveillance/SKILL.md)|Post-market safety surveillance and recall/adverse-event RETRIEVAL across the full spectrum of FDA-regulated products that are NOT covered by the drug-AE signal skills: medical devices, food / dietary supplements / cosmetics.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Health &amp; nutrition</strong> (2)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[profile-report](third_party/ClawBio/ClawBio/skills/profile-report/SKILL.md)|Unified personal genomic profile report — reads a PatientProfile JSON and synthesizes all skill results into a single "Your Genomic Profile" document.|ClawBio|MIT|
|[tooluniverse-nutrition-food-composition](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-nutrition-food-composition/SKILL.md)|Look up nutrient composition, ingredients, allergens, additives, and processing-level classification for foods and branded products via USDA FoodData Central (authoritative US nutrient values, generic + branded foods) and Open Food Facts (crowdsourced global product database — barcode lookup, allergens, additives, Nutri-Score, NOVA processing classification).|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=clinical) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=clinical&rank=stars)

<a name="area-imaging"></a>

## Imaging & neuroscience

<details>
<summary><strong>Microscopy</strong> (4)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[cell-detection](third_party/ClawBio/ClawBio/skills/cell-detection/SKILL.md)|Cell segmentation in fluorescence microscopy images.|ClawBio|MIT|
|[cellprofiler](third_party/K-Dense-AI/scientific-agent-skills/skills/cellprofiler/SKILL.md)|Runs reproducible CellProfiler microscopy pipelines for nuclear segmentation, cell counts, and per-object fluorescence measurements.|K-Dense AI|MIT|
|[omero-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/omero-integration/SKILL.md)|Inspects and automates microscopy data workflows against OMERO.server with omero-py, BlitzGateway, OMERO CLI, tables, annotations, ROIs, rendering, and documented OMERO.web APIs.|K-Dense AI|MIT|
|[tooluniverse-image-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-image-analysis/SKILL.md)|Microscopy and quantitative imaging analysis — colony morphometry, fluorescence intensity quantification, cell-count statistics, dose-response curves, and ANOVA/Dunnett on image-derived measurements.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Digital pathology</strong> (3)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[digital-pathology](third_party/awslabs/hcls-agent-skills/skills/digital-pathology/SKILL.md)|Generate correct code for whole-slide image (WSI) analysis using TIAToolbox and foundation models (H-optimus-0, UNI, Prov-GigaPath).|AWS HCLS|MIT-0|
|[histolab](third_party/K-Dense-AI/scientific-agent-skills/skills/histolab/SKILL.md)|Extracts and preprocesses whole-slide histology image tiles with Histolab.|K-Dense AI|Apache-2.0|
|[pathml](third_party/K-Dense-AI/scientific-agent-skills/skills/pathml/SKILL.md)|Supports local computational pathology research with PathML: slide loading and tiling, preprocessing and QC, h5path storage, multiplex quantification, spatial graphs, and bounded model inference.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Medical imaging</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[dicom-processing](third_party/awslabs/hcls-agent-skills/skills/dicom-processing/SKILL.md)|DICOM and NIfTI medical image processing pipeline.|AWS HCLS|MIT-0|
|[imaging-data-commons](third_party/K-Dense-AI/scientific-agent-skills/skills/imaging-data-commons/SKILL.md)|Find cancer imaging collections and DICOM metadata in NCI IDC.|K-Dense AI|MIT|
|[imaging-study-design](third_party/awslabs/hcls-agent-skills/skills/imaging-study-design/SKILL.md)|Reasoning skill for medical imaging study design and biomarker selection.|AWS HCLS|MIT-0|
|[pydicom](third_party/K-Dense-AI/scientific-agent-skills/skills/pydicom/SKILL.md)|Reads, inspects, writes, transforms, and preflights local DICOM datasets and pixel data.|K-Dense AI|MIT|
|[radiology-preprocessing](third_party/awslabs/hcls-agent-skills/skills/radiology-preprocessing/SKILL.md)|Structural MRI/CT preprocessing pipeline for radiology workflows covering skull stripping, bias field correction, registration, and intensity normalization.|AWS HCLS|MIT-0|
|[tooluniverse-medical-imaging-radiology](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-medical-imaging-radiology/SKILL.md)|Find public radiology collections and inspect study metadata in TCIA.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Neuroscience &amp; electrophysiology</strong> (6)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bids](third_party/K-Dense-AI/scientific-agent-skills/skills/bids/SKILL.md)|Organize and validate neuroimaging files against the BIDS specification.|K-Dense AI|CC BY 4.0|
|[neurokit2](third_party/K-Dense-AI/scientific-agent-skills/skills/neurokit2/SKILL.md)|Builds and audits reproducible NeuroKit2 research workflows for physiological time-series preprocessing, event/interval analysis, multimodal alignment, variability, and complexity.|K-Dense AI|MIT|
|[neuropixels-analysis](third_party/K-Dense-AI/scientific-agent-skills/skills/neuropixels-analysis/SKILL.md)|Analyzes Neuropixels extracellular recordings end-to-end with SpikeInterface.|K-Dense AI|MIT|
|[nwb-conversion](third_party/K-Dense-AI/scientific-agent-skills/skills/nwb-conversion/SKILL.md)|Converts neuroscience acquisition data to Neurodata Without Borders files with NeuroConv and PyNWB, preserves metadata and timebases, checks evidence-based clock alignment, and produces schema validation, NWB Inspector findings and round-trip checks.|K-Dense AI|MIT|
|[tooluniverse-neuroscience](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-neuroscience/SKILL.md)|Neuroscience research workflows: neuroanatomy, neural circuits, neurotransmitter biology, neurological/psychiatric disease genetics, neural-protein function.|ToolUniverse|Apache-2.0|
|[tooluniverse-neurosynth-meta-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-neurosynth-meta-analysis/SKILL.md)|Meta-analytic decoding of human fMRI coordinates using the Neurosynth coordinate database (14,371 studies, ~3,228 cognitive/neuroscience terms), given an MNI brain coordinate.|ToolUniverse|Apache-2.0|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=imaging) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=imaging&rank=stars)

<a name="area-methods"></a>

## Research methods

<details>
<summary><strong>Datasets &amp; ontologies</strong> (24)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[27_ATC_DDD](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/atc/SKILL.md) ↗|Look up ATC classes and defined daily dose records.|DrugClaw|Unspecified|
|[52_NDF_RT](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/ndfrt/SKILL.md) ↗|Look up drug classes and pharmacological relationships in NDF-RT.|DrugClaw|Unspecified|
|[bio-database-fetch](third_party/ssinder/bioinformatics-agent-skills/skills/bio-database-fetch/SKILL.md)|Use when looking up compound properties by PubChem CID, retrieving CAS registry numbers, resolving NCBI Taxonomy IDs to species names, or collecting chemical and taxonomic reference data in bulk.|Bioinformatics Agent|MIT|
|[bioproject-search](third_party/ssinder/bioinformatics-agent-skills/skills/bioproject-search/SKILL.md)|Use when looking up what a BioProject or PRJNA/PRD accession contains, retrieving sequencing project descriptions, or collecting BioProject metadata in bulk.|Bioinformatics Agent|MIT|
|[bioservices](third_party/K-Dense-AI/scientific-agent-skills/skills/bioservices/SKILL.md)|Query biological databases and reconcile identifiers from Python.|K-Dense AI|GPL-3.0|
|[biostudies-fetch](third_party/ClawBio/ClawBio/skills/biostudies-fetch/SKILL.md)|Query metadata and download data from EMBL-EBI BioStudies, the database that describes biological studies and links their data across collections (ArrayExpress, BioImages, BioModels, EGA-linked studies and standalone submissions).|ClawBio|MIT|
|[chebi-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/chebi/SKILL.md) ↗|Find research data and identifiers in chebi.|DrugClaw|Unspecified|
|[database-lookup](third_party/K-Dense-AI/scientific-agent-skills/skills/database-lookup/SKILL.md)|Queries documented public database APIs with explicit endpoints, filters, pagination, and provenance.|K-Dense AI|MIT|
|[datalad](third_party/K-Dense-AI/scientific-agent-skills/skills/datalad/SKILL.md)|Retrieves, versions, and publishes scientific datasets with DataLad and git-annex, and captures computational provenance with datalad run, rerun, and containers-run.|K-Dense AI|MIT|
|[efo-ontology-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/efo-ontology-skill/SKILL.md) ↗|Find research data and identifiers in efo-ontology.|Life Sciences Research|Unspecified|
|[efo-ontology-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/efo-ontology-skill/SKILL.md) ↗|Find research data and identifiers in efo-ontology.|Life Sciences Databases|Provider terms|
|[embl-ebi-ols](third_party/google-deepmind/science-skills/skills/embl_ebi_ols/SKILL.md)|Query and search the EMBL-EBI Ontology Lookup Service (OLS) for biomedical ontology terms, definitions, and hierarchies across 250+ ontologies (e.g., GO, DOID, HP).|DeepMind Science|Apache-2.0|
|[ena-download](third_party/ssinder/bioinformatics-agent-skills/skills/ena-download/SKILL.md)|Use when fetching raw sequencing reads by SRA/ERR/DRR accession, retrieving FASTQ files for an RNA-seq project, or collecting run metadata and read counts.|Bioinformatics Agent|MIT|
|[ena-fetch](third_party/ClawBio/ClawBio/skills/ena-fetch/SKILL.md)|Query metadata and download sequencing data from the European Nucleotide Archive (ENA) via the Portal and Browser APIs.|ClawBio|MIT|
|[hugging-science](third_party/K-Dense-AI/scientific-agent-skills/skills/hugging-science/SKILL.md)|Evaluate research datasets, models and methods on Hugging Face.|K-Dense AI|MIT|
|[lamindb](third_party/K-Dense-AI/scientific-agent-skills/skills/lamindb/SKILL.md)|Manages biological datasets and models with LaminDB, including artifact registration, lineage tracking, schema validation, Bionty ontology annotation, query/search, collections, branches, storage, and workflow integrations.|K-Dense AI|Apache-2.0|
|[ncbi-entrez-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) ↗|Find research data and identifiers in ncbi-entrez.|Life Sciences Research|Unspecified|
|[ncbi-entrez-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) ↗|Find research data and identifiers in ncbi-entrez.|Life Sciences Databases|Provider terms|
|[ncbi-entrez-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-entrez-skill/SKILL.md) ↗|Find research data and identifiers in ncbi-entrez.|Life Sciences Literature|Provider terms|
|[ontology-term-resolution](third_party/K-Dense-AI/scientific-agent-skills/skills/ontology-term-resolution/SKILL.md)|Resolves free-text scientific labels to ontology term IDs and validates existing CURIEs against the EBI Ontology Lookup Service (OLS4).|K-Dense AI|MIT|
|[roda-open-data](third_party/awslabs/hcls-agent-skills/skills/roda-open-data/SKILL.md)|Search, filter, and inspect public datasets in the Registry of Open Data on AWS (RODA), including life-sciences, genomics, imaging, and health collections, and preview what is inside a public S3 bucket.|AWS HCLS|MIT-0|
|[rxnorm-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_ontology/rxnorm/SKILL.md) ↗|Find research data and identifiers in rxnorm.|DrugClaw|Unspecified|
|[tooluniverse-bioinformatics-resource-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-bioinformatics-resource-discovery/SKILL.md)|Discover which bioinformatics software tool, biomedical REST API, R/Bioconductor package, CRAN package, or training material exists for a task, before writing analysis code or building a pipeline.|ToolUniverse|Apache-2.0|
|[tooluniverse-dataset-discovery](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-dataset-discovery/SKILL.md)|Find and evaluate research datasets for any scientific question.|ToolUniverse|Apache-2.0|

</details>

<details>
<summary><strong>Pipelines &amp; reproducibility</strong> (24)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[bio-orchestrator](third_party/ClawBio/ClawBio/skills/bio-orchestrator/SKILL.md)|Meta-agent that routes bioinformatics requests to specialised sub-skills.|ClawBio|MIT|
|[bioconductor-bridge](third_party/ClawBio/ClawBio/skills/bioconductor-bridge/SKILL.md)|Bioconductor package discovery, workflow recommendation, setup inspection, and starter code generation grounded in official Bioconductor containers and BiocManager.|ClawBio|MIT|
|[bioinformatics-on-healthomics](third_party/awslabs/hcls-agent-skills/skills/bioinformatics-on-healthomics/SKILL.md)|Guides users through bioinformatics analysis on AWS HealthOmics.|AWS HCLS|MIT-0|
|[design-ngs-analysis](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|Plan a sequencing analysis around available files and a research question.|NGS Analysis Workbench|Provider terms|
|[dnanexus-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/dnanexus-integration/SKILL.md)|Builds and operates reproducible genomics workloads on DNAnexus with the dx CLI, dxpy, apps/applets, native workflows, dxCompiler, and Nextflow.|K-Dense AI|MIT|
|[flow-bio](third_party/ClawBio/ClawBio/skills/flow-bio/SKILL.md)|Flow.bio API bridge — authenticate, browse pipelines/samples/projects, search, upload data, launch pipeline executions, and check run status on any Flow instance.|ClawBio|MIT|
|[galaxy-bridge](third_party/ClawBio/ClawBio/skills/galaxy-bridge/SKILL.md)|Galaxy tool discovery, intelligent recommendation, and execution — 8,000+ bioinformatics tools from usegalaxy.org with multi-signal scoring and workflow suggestions|ClawBio|MIT|
|[illumina-bridge](third_party/ClawBio/ClawBio/skills/illumina-bridge/SKILL.md)|Import DRAGEN-exported Illumina result bundles into ClawBio for local tertiary analysis and downstream routing.|ClawBio|MIT|
|[latchbio-integration](third_party/K-Dense-AI/scientific-agent-skills/skills/latchbio-integration/SKILL.md)|Builds, registers, debugs, and operates bioinformatics workflows on Latch using the Python SDK, CLI, Latch Data and Registry, Nextflow, Snakemake, programmatic execution, and Latch MCP.|K-Dense AI|MIT|
|[next-steps](third_party/devxia/pie-protein-design-skills/skills/next-steps/SKILL.md)|Decide what command to run next at any point in the protein design pipeline based on completed stages and current outputs|PIE Protein Design|MIT|
|[nextflow](third_party/K-Dense-AI/scientific-agent-skills/skills/nextflow/SKILL.md)|Builds, runs, and debugs Nextflow DSL2 pipelines and nf-core workflows.|K-Dense AI|Apache-2.0|
|[nextflow-development](third_party/anthropics/knowledge-work-plugins/bio-research/skills/nextflow-development/SKILL.md)|Run nf-core bioinformatics pipelines (rnaseq, sarek, atacseq) on sequencing data.|Anthropic|Apache-2.0|
|[ngs-analysis-router](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-analysis-router/SKILL.md) ↗|Review analysis router for sequencing studies.|NGS Analysis|Unspecified|
|[ngs-analysis-workbench](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|Navigate sequencing data, analyses and results in the NGS workbench.|NGS Analysis Workbench|Provider terms|
|[periodic-summary](third_party/devxia/pie-protein-design-skills/skills/periodic-summary/SKILL.md)|Guide users on setting up periodic progress summaries for protein design pipelines with artifact counts, quality metrics, and notifications|PIE Protein Design|MIT|
|[polars-bio](third_party/K-Dense-AI/scientific-agent-skills/skills/polars-bio/SKILL.md)|Performs genomic interval overlap, nearest, merge, coverage, complement and subtraction on Polars DataFrames, and reads or writes BED, VCF, BCF, BAM, CRAM, GFF, GTF, FASTA and FASTQ data.|K-Dense AI|Apache-2.0|
|[polars-bio](third_party/ClawBio/ClawBio/skills/polars-bio/SKILL.md)|Fast genomic interval operations (overlap, nearest, merge, coverage, cluster, complement, subtract, count-overlaps), multi-format bioinformatics I/O, DataFusion SQL, and pileup on Polars DataFrames via polars-bio.|ClawBio|Apache-2.0|
|[quickstart-guide](third_party/devxia/pie-protein-design-skills/skills/quickstart-guide/SKILL.md)|Zero-to-first-design quick start guide — the fastest way to go from nothing to your first protein design|PIE Protein Design|MIT|
|[repro-enforcer](third_party/ClawBio/ClawBio/skills/repro-enforcer/SKILL.md)|Export any bioinformatics analysis as a reproducible bundle with Conda environment, Singularity container definition, and Nextflow pipeline.|ClawBio|MIT|
|[run-ngs-analysis](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|Manage an existing sequencing analysis and track its results.|NGS Analysis Workbench|Provider terms|
|[tooluniverse-data-wrangling](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-data-wrangling/SKILL.md)|Universal data access patterns for downloading and parsing scientific data when ToolUniverse tools don't cover the source, only return metadata, or you need bulk records.|ToolUniverse|Apache-2.0|
|[tooluniverse-nfcore-pipelines](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-nfcore-pipelines/SKILL.md)|Run real end-to-end bioinformatics pipelines (nf-core rnaseq, sarek, atacseq) via Nextflow + Docker/Singularity, for raw FASTQ/BAM data — either local files or public GEO/SRA datasets.|ToolUniverse|Apache-2.0|
|[understand-ngs-data](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|Identify sequencing file types and study structure.|NGS Analysis Workbench|Provider terms|
|[understand-ngs-results](https://openai.com/business/plugins/ngs-analysis-workbench/) ↗|Interpret sequencing quality metrics and study outputs.|NGS Analysis Workbench|Provider terms|

</details>

<details>
<summary><strong>Biostatistics &amp; study design</strong> (15)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[clinical-trial-simulation](third_party/RConsortium/pharma-skills/clinical-trial-simulation/SKILL.md)|Design and simulate clinical trials using the TrialSimulator R package and produce a QC-ready build-order-spine report that pairs each block of code with rationale, parameters, and operating characteristics.|R Consortium|MIT|
|[experimental-design](third_party/K-Dense-AI/scientific-agent-skills/skills/experimental-design/SKILL.md)|Designs experiments and studies BEFORE data is collected — choosing a design, randomizing, blocking, and laying out treatment combinations so results are interpretable.|K-Dense AI|MIT|
|[exploratory-data-analysis](third_party/K-Dense-AI/scientific-agent-skills/skills/exploratory-data-analysis/SKILL.md)|Performs bounded, local exploratory analysis of explicitly supported scientific files.|K-Dense AI|MIT|
|[group-sequential-design](third_party/RConsortium/pharma-skills/group-sequential-design/SKILL.md)|Design group sequential clinical trials for survival endpoints (OS, PFS, DFS) with interim analyses, spending functions, boundaries, multiplicity, and event/enrollment prediction.|R Consortium|MIT|
|[km-digitizer](third_party/RConsortium/pharma-skills/km-digitizer/SKILL.md)|Digitize Kaplan-Meier survival curves from PNG images, reconstruct individual patient-level time-to-event data (IPDfromKM), and generate Word reports with KM comparison plots, survival statistics, and hazard rate curves.|R Consortium|MIT|
|[pymc](third_party/K-Dense-AI/scientific-agent-skills/skills/pymc/SKILL.md)|Builds and checks Bayesian models with PyMC, including hierarchical models, NUTS MCMC, variational inference, mutable-data predictions, posterior predictive checks, diagnostics, and PSIS-LOO model comparison.|K-Dense AI|Apache-2.0|
|[rounding](third_party/RConsortium/pharma-skills/rounding/SKILL.md)|Audit R code that prepares CSR/TLF statistics for SAS-compatible rounding compliance (ties away from zero, round-once-at-display, fixed trailing-zero precision).|R Consortium|MIT|
|[scikit-survival](third_party/K-Dense-AI/scientific-agent-skills/skills/scikit-survival/SKILL.md)|Builds, evaluates, and audits right-censored or competing-risk survival workflows with scikit-survival, including leakage-safe preprocessing, model selection, probability prediction, and censoring-aware metrics.|K-Dense AI|MIT|
|[statistical-analysis](third_party/K-Dense-AI/scientific-agent-skills/skills/statistical-analysis/SKILL.md)|Guided statistical analysis for research data - test selection, assumption checking, effect sizes, power analysis, Bayesian alternatives, and APA-formatted reporting.|K-Dense AI|MIT|
|[statistical-power](third_party/K-Dense-AI/scientific-agent-skills/skills/statistical-power/SKILL.md)|Calculates sample sizes and statistical power for study planning.|K-Dense AI|MIT|
|[statistical-reviewer](https://github.com/RConsortium/pharma-skills/blob/48a5a3b4cb58bec76d0df601d300802585242c00/statistical-reviewer/SKILL.md) ↗|Cross-check trial tables, source datasets and analysis outputs.|R Consortium|Unspecified|
|[statsmodels](third_party/K-Dense-AI/scientific-agent-skills/skills/statsmodels/SKILL.md)|Fit statistical models and inspect estimates and diagnostics.|K-Dense AI|BSD-3-Clause|
|[tooluniverse-meta-analysis](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-meta-analysis/SKILL.md)|Meta-analysis / evidence synthesis — pool effect sizes across studies (odds ratios, risk ratios, hazard ratios, mean differences, correlations, GWAS betas) with fixed- or random-effects models, quantify heterogeneity (Q, I², τ²), and build a forest plot.|ToolUniverse|Apache-2.0|
|[tooluniverse-statistical-modeling](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-statistical-modeling/SKILL.md)|Statistical modeling — linear/logistic/ordinal/Poisson regression, ANOVA, Kruskal-Wallis, chi-square, Mann-Whitney, Cox survival, spline fits (R ns()), odds ratios, Cohen's d, F-statistic, p-value computation.|ToolUniverse|Apache-2.0|
|[uncertainty-and-units](third_party/K-Dense-AI/scientific-agent-skills/skills/uncertainty-and-units/SKILL.md)|Tracks physical units and propagates measurement uncertainty in scientific calculations using pint and uncertainties.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Machine learning &amp; evaluation</strong> (19)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[aeon](third_party/K-Dense-AI/scientific-agent-skills/skills/aeon/SKILL.md)|Analyze, classify and forecast time series.|K-Dense AI|BSD-3-Clause|
|[arbor](third_party/K-Dense-AI/scientific-agent-skills/skills/arbor/SKILL.md)|Applies Arbor Hypothesis Tree Refinement to research artifacts with repeatable evaluators, including model training, agent harnesses, data synthesis and benchmark optimization.|K-Dense AI|MIT|
|[cuequivariance](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cuequivariance/SKILL.md)|Use when defining cuEquivariance groups and irreps, building equivariant tensor products, or validating segmented polynomials with NumPy.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cuequivariance-jax](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cuequivariance-jax/SKILL.md)|Use when writing or debugging cuEquivariance JAX polynomials, irrep dictionaries, Flax NNX layers, or CPU/CUDA execution and layouts.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[cuequivariance-torch](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cuequivariance-torch/SKILL.md)|Use when building or debugging cuEquivariance PyTorch tensor products or equivariant GNNs, especially CPU references, layouts, indexing, and gradients.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[geomaster](third_party/K-Dense-AI/scientific-agent-skills/skills/geomaster/SKILL.md)|Supports geospatial research workflows for remote sensing, vector and raster GIS, spatial statistics, terrain and network analysis, and machine learning for Earth observation.|K-Dense AI|MIT|
|[ml-researcher](third_party/awslabs/hcls-agent-skills/skills/ml-researcher/SKILL.md)|Reason about ML experiment design for healthcare and life sciences data.|AWS HCLS|MIT-0|
|[protenix-training](third_party/devxia/pie-protein-design-skills/skills/protenix-training/SKILL.md)|Fine-tuning and training Protenix models — the only open-source AlphaFold3 reproduction with full training support|PIE Protein Design|MIT|
|[pufferlib](third_party/K-Dense-AI/scientific-agent-skills/skills/pufferlib/SKILL.md)|Version-aware guidance for PufferLib reinforcement-learning environments, vectorization, policies, PuffeRL training, evaluation, and safe checkpoint review.|K-Dense AI|MIT|
|[pymoo](third_party/K-Dense-AI/scientific-agent-skills/skills/pymoo/SKILL.md)|Solves and validates single-, multi-, and many-objective optimization with pymoo, including NSGA-II, NSGA-III, MOEA/D, constraints, Pareto approximations, reference directions, and ZDT/DTLZ benchmarks for engineering and research problems.|K-Dense AI|Apache-2.0|
|[pytorch-lightning](third_party/K-Dense-AI/scientific-agent-skills/skills/pytorch-lightning/SKILL.md)|Deep learning framework (PyTorch Lightning / lightning package).|K-Dense AI|Apache-2.0|
|[scikit-learn](third_party/K-Dense-AI/scientific-agent-skills/skills/scikit-learn/SKILL.md)|Train and evaluate statistical learning models.|K-Dense AI|BSD-3-Clause|
|[shap](third_party/K-Dense-AI/scientific-agent-skills/skills/shap/SKILL.md)|Explain and audit machine-learning predictions with SHAP.|K-Dense AI|MIT|
|[stable-baselines3](third_party/K-Dense-AI/scientific-agent-skills/skills/stable-baselines3/SKILL.md)|Trains and evaluates single-agent reinforcement learning with Stable Baselines3 (PPO, SAC, DQN, TD3, DDPG, A2C), Gymnasium custom environments, vectorized rollouts, callbacks, and checkpoint normalization.|K-Dense AI|MIT|
|[timesfm-forecasting](third_party/K-Dense-AI/scientific-agent-skills/skills/timesfm-forecasting/SKILL.md)|Performs zero-shot time-series forecasting with Google's TimesFM, including regular-grid CSV preparation, quantile forecasts, XReg covariates, and held-out evaluation.|K-Dense AI|Apache-2.0|
|[tooluniverse-ml-inference-utility](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-ml-inference-utility/SKILL.md)|Generic ML/NLP/vision inference against any HuggingFace-hosted model (serverless hf-inference provider), text classification/sentiment, dense text embeddings for semantic similarity.|ToolUniverse|Apache-2.0|
|[torch-geometric](third_party/K-Dense-AI/scientific-agent-skills/skills/torch-geometric/SKILL.md)|Supports PyTorch Geometric (PyG) graph neural networks — node/link/graph classification, message passing (GCN, GAT, GraphSAGE, GIN), heterogeneous graphs, neighbor sampling, and custom datasets.|K-Dense AI|MIT|
|[transformers](third_party/K-Dense-AI/scientific-agent-skills/skills/transformers/SKILL.md)|Hugging Face Transformers for loading Hub models, running pipeline inference, text generation, and Trainer fine-tuning on NLP, vision, audio, and multimodal tasks.|K-Dense AI|Apache-2.0|
|[umap-learn](third_party/K-Dense-AI/scientific-agent-skills/skills/umap-learn/SKILL.md)|Visualize high-dimensional observations in a lower-dimensional embedding.|K-Dense AI|BSD-3-Clause|

</details>

<details>
<summary><strong>Compute &amp; deployment</strong> (100)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[agent-taskboard-manifest](third_party/jinzhezenggroup/computational-chemistry-agent-skills/agent-workflow/agent-taskboard-manifest/SKILL.md)|It is a specification for semantic workflows used by agents to plan, generate, formalize, summarize, and execute complex tasks, projects, experiments,and research efforts for agents, requiring explicit structure.|Computational Chemistry|LGPL-3.0-or-later|
|[batch-submission](third_party/devxia/pie-protein-design-skills/skills/batch-submission/SKILL.md)|Efficient batch job submission and management for large-scale protein design screening|PIE Protein Design|MIT|
|[boltz-check-status](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-check-status/SKILL.md)|Boltz job status and result recovery.|Boltz API CLI|MIT|
|[boltz-cli-setup](third_party/openai/plugins/plugins/boltz-api-cli/skills/boltz-cli-setup/SKILL.md)|Boltz CLI setup and auth.|Boltz API CLI|MIT|
|[codonfm-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/codonfm-setup/SKILL.md)|Set up the public CodonFM v1 repository and download public Encodon checkpoints.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[complexa-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/complexa-setup/SKILL.md)|First-time setup, environment configuration, and model-weight installation for Proteina-Complexa.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[config-management](third_party/devxia/pie-protein-design-skills/skills/config-management/SKILL.md)|Manage plugin configuration through natural language|PIE Protein Design|MIT|
|[credentials](third_party/google-deepmind/science-skills/skills/credentials/SKILL.md)|Instructions for handling API keys and credentials safely, verifying their presence, and prompting the user to add them if missing using a safe protocol.|DeepMind Science|Apache-2.0|
|[cupotential-install](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/cupotential-install/SKILL.md)|Install cuPotential's OpenMM plugin in a selected Python environment, verify CUDA execution, and diagnose driver, package, or shared-library loading problems.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[error-recovery](third_party/devxia/pie-protein-design-skills/skills/error-recovery/SKILL.md)|Recover from failed protein design pipeline jobs and common errors without restarting the entire workflow|PIE Protein Design|MIT|
|[get-available-resources](third_party/K-Dense-AI/scientific-agent-skills/skills/get-available-resources/SKILL.md)|Detects host inventory and effective CPU, memory, disk, scheduler, container, and accelerator limits when a user asks for resource-aware planning or before a clearly resource-sensitive local workload.|K-Dense AI|MIT|
|[host-and-share-remote-tool](third_party/mims-harvard/ToolUniverse/skills/host-and-share-remote-tool/SKILL.md)|Host, validate, and privately share a user's own model, Python function, workflow, or existing Streamable HTTP MCP endpoint through ToolUniverse Platform.|ToolUniverse|Apache-2.0|
|[hpc-run](third_party/matsunagalab/mdclaw/skills/hpc-run/SKILL.md)|SLURM-based HPC submission for MDClaw workflow nodes.|MDClaw|MIT|
|[install-guide](third_party/devxia/pie-protein-design-skills/skills/install-guide/SKILL.md)|Step-by-step installation guide for third-party protein design tools|PIE Protein Design|MIT|
|[kermt-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/kermt-setup/SKILL.md)|Bootstrap the KERMT agent environment — verify host docker + nvidia-container-toolkit, build the kermt:latest image from the repo's Dockerfile if it doesn't yet exist, and run a GPU smoke test inside the container.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[modal](third_party/K-Dense-AI/scientific-agent-skills/skills/modal/SKILL.md)|Modal is a serverless cloud platform for running Python on demand, including on-demand GPUs.|K-Dense AI|Apache-2.0|
|[ngs-runtime-env](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/ngs-analysis/skills/ngs-runtime-env/SKILL.md) ↗|Review runtime env for sequencing studies.|NGS Analysis|Unspecified|
|[optimize-for-gpu](third_party/K-Dense-AI/scientific-agent-skills/skills/optimize-for-gpu/SKILL.md)|GPU-accelerates scientific Python on NVIDIA hardware and verifies that the result is correct and faster.|K-Dense AI|MIT|
|[pyrosetta-setup](third_party/ekko8600/enzyme_design_harness/src/enzyme_core/skills/utilities/pyrosetta-setup/SKILL.md)|Set up PyRosetta, check initialization and diagnose runtime or license issues.|Enzyme Design Harness|Apache-2.0|
|[research-router-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/research-router-skill/SKILL.md) ↗|Identify the relevant database for a life sciences research question.|Life Sciences Research|Unspecified|
|[rfd4-proteina-setup](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-proteina-setup/SKILL.md)|Use when installing or troubleshooting the RFD4-Proteina runtime, checkpoints, data paths, or GPU preflight.|NVIDIA BioNeMo|CC BY 4.0 + BSD-3|
|[rfd4-studio-chat](third_party/NVIDIA-BioNeMo/bionemo-agent-toolkit/skills/bionemo-agent-toolkit/skills/rfd4-studio-chat/SKILL.md)|Run a saved RFD4 Studio design request on a user-chosen SSH host.|NVIDIA BioNeMo|CC BY 4.0 + Apache-2.0|
|[setup](third_party/Mistletoe-git/protein-binder-design-skills/skills/setup/SKILL.md)|Choose an interpreter and inspect the local scientific tools available to this skill.|Protein Binder Design|MIT|
|[setup](third_party/adaptyvbio/protein-design-skills/skills/setup/SKILL.md)|First-time setup for protein design tools.|Proteinbase|MIT|
|[setup-af2ig-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-af2ig-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the AlphaFold 2 initial-guess (dl_binder_design) ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-af3_jax-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-af3_jax-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the AlphaFold 3 (JAX fork) ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-af3_torch-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-af3_torch-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the AF3-torch ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-apnovo-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-apnovo-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the AlphaProtein Novo (de novo enzyme design) ToolUniverse remote tool.|ToolUniverse|Apache-2.0|
|[setup-atlasfold-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-atlasfold-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the AtlasFold ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-bioemu2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-bioemu2-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the BioEmu-2 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-boltz-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-boltz-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Boltz-2 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-boltzgen-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-boltzgen-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the BoltzGen ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-borzoi-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-borzoi-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Borzoi ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-borzoi_calico-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-borzoi_calico-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the calico/borzoi variant-scoring (SAD/logSAD/D2/logD2) ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-carbonx-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-carbonx-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Carbon-X ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-cell2location-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-cell2location-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the cell2location ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-cellrank-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-cellrank-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the CellRank ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-celltypist-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-celltypist-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the CellTypist ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-chai1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-chai1-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Chai-1 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-chrombpnet-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-chrombpnet-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ChromBPNet ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-colabdesign-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-colabdesign-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ColabDesign (BindCraft binder design) ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-colabfold-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-colabfold-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ColabFold (AlphaFold2-Multimer) ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-complexa-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-complexa-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Proteina-Complexa ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-depmap-24q2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-depmap-24q2-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the DepMap 24Q2 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-e1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-e1-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Profluent E1 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-ef2inv-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-ef2inv-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ESMFold2-binder-design ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-enformer-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-enformer-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Enformer ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-enformer_deepmind-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-enformer_deepmind-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the official DeepMind Enformer (TF-Hub SavedModel) genomic track prediction ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-esm-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esm-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ESM ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-esm_if1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esm_if1-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ESM-IF1 inverse-folding ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-esmc-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esmc-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ESM Cambrian ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-esmfold2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-esmfold2-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ESMFold2 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-evo2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-evo2-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Evo 2 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-expert-feedback-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-expert-feedback-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Human expert feedback ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-genie3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-genie3-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Genie 3 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-gpnstar-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-gpnstar-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the GPN-Star ToolUniverse remote tool (single-nucleotide variant effect scores from a multi-species-alignment language model) and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-harmony-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-harmony-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Harmony ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-immune-compass-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-immune-compass-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the immune COMPASS ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-ldsc-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-ldsc-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the LDSC ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-liana-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-liana-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the LIANA ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-macs3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-macs3-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the MACS3 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-milo-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-milo-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Milo ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-mofa-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-mofa-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the MOFA+ ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-monocle3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-monocle3-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Monocle 3 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-mosaic-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-mosaic-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the mosaic (Boltz-2 binder hallucination) ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-opendde-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-opendde-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the OpenDDE ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-openfold3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-openfold3-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the OpenFold3 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-openfold3_ob0-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-openfold3_ob0-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the OpenFold3 OpenBind-0 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-paga-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-paga-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the PAGA ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-pinnacle-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-pinnacle-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the PINNACLE ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-progen2-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-progen2-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ProGen2 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-proteinmpnn-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-proteinmpnn-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the ProteinMPNN / SolubleMPNN fixed-backbone sequence-design ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-protenix_v1-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-protenix_v1-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Protenix ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-rfd4_proteina-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rfd4_proteina-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the RFD4-Proteina ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-rfdiffusion3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rfdiffusion3-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the RFdiffusion3 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-rosettafold3-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rosettafold3-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the RoseTTAFold3 ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-rxn-sandbox-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-rxn-sandbox-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the IBM RXN (rxn-sandbox) ToolUniverse remote tool for reaction prediction and retrosynthesis, and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-scanvi-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scanvi-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the scANVI ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-scrublet-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scrublet-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Scrublet ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-scvelo-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scvelo-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the scVelo ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-scvi-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-scvi-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the scVI ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-singler-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-singler-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the SingleR ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-slingshot-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-slingshot-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Slingshot ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-squidpy-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-squidpy-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Squidpy ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-tangram-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-tangram-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the Tangram ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-tooluniverse](third_party/mims-harvard/ToolUniverse/skills/setup-tooluniverse/SKILL.md)|Install and configure ToolUniverse for any use case — MCP server (chat-based), CLI (command line with 15 subcommands), or Python SDK (Coding API with 3 calling patterns).|ToolUniverse|Apache-2.0|
|[setup-transcriptformer-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-transcriptformer-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the TranscriptFormer ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[setup-uspto-downloader-remote-tool](third_party/mims-harvard/ToolUniverse/skills/setup-uspto-downloader-remote-tool/SKILL.md)|Set up, launch, validate, and troubleshoot the USPTO downloader ToolUniverse remote tool and optionally relay it through ToolUniverse Connect.|ToolUniverse|Apache-2.0|
|[start](third_party/anthropics/knowledge-work-plugins/bio-research/skills/start/SKILL.md)|Set up your bio-research environment and explore available tools.|Anthropic / bio-research|Apache-2.0|
|[tamarind](third_party/K-Dense-AI/scientific-agent-skills/skills/tamarind/SKILL.md)|Provides access to a collection of open-source molecular design and structural biology tools on the Tamarind Bio platform, via its REST API or MCP server — no local GPUs required.|K-Dense AI|MIT|
|[tamarind](third_party/K-Dense-AI/drug-discovery-agent-skills/skills/tamarind/SKILL.md)|Access a collection of open-source molecular design and structural biology tools on the Tamarind Bio platform, via its REST API or MCP server — no local GPUs required.|K-Dense · Drug Discovery|MIT|
|[tooluniverse](third_party/mims-harvard/ToolUniverse/skills/tooluniverse/SKILL.md)|ToolUniverse plugin router.|ToolUniverse|Apache-2.0|
|[tooluniverse-connect](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-connect/SKILL.md)|How to use ToolUniverse Connect (connect.aiscientist.tools), the hosted ToolUniverse service, and when to use it instead of ToolUniverse installed on this computer.|ToolUniverse|Apache-2.0|
|[tooluniverse-cs-setup](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-cs-setup/SKILL.md)|Install or update ToolUniverse in Claude Science — create the conda env, install the tooluniverse pip package, and (re)build the tooluniverse-research skill by fetching the current workflow library from GitHub.|ToolUniverse|Apache-2.0|
|[tooluniverse-database-logins](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-database-logins/SKILL.md)|Help the user add the login (API key) that a ToolUniverse tool needs for a database such as NCBI/PubMed, OMIM, DisGeNET, UMLS or OpenAlex, without the key ever passing through the chat.|ToolUniverse|Apache-2.0|
|[tooluniverse-publish-tool](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-publish-tool/SKILL.md)|Help the user publish one tool from their shared computer to ToolUniverse so other scientists' AI scientists can find and run it, choosing whether only they, specific colleagues, or everyone can use it.|ToolUniverse|Apache-2.0|
|[tooluniverse-sdk](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-sdk/SKILL.md)|Build AI scientist systems with the ToolUniverse Python SDK for scientific research.|ToolUniverse|Apache-2.0|
|[tooluniverse-share-computer](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-share-computer/SKILL.md)|Share tools that live on this computer (the user's own Python function, script or notebook code, a model, a program they already run, or ToolUniverse's reviewed GPU models) so the user's and their colleagues' AI scientists can use them through ToolUniverse.|ToolUniverse|Apache-2.0|
|[tooluniverse-use-shared-computer](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-use-shared-computer/SKILL.md)|Use tools that run on a colleague's computer (for example models on their lab GPU) or tools other scientists published, through ToolUniverse.|ToolUniverse|Apache-2.0|
|[troubleshooting](third_party/devxia/pie-protein-design-skills/skills/troubleshooting/SKILL.md)|Comprehensive troubleshooting guide for protein design pipeline issues|PIE Protein Design|MIT|

</details>

<details>
<summary><strong>Literature search</strong> (45)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ade_corpus](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/ade_corpus/SKILL.md) ↗|Find publications and research records in ade corpus.|DrugClaw|Unspecified|
|[article-data-fetcher](third_party/ClawBio/ClawBio/skills/article-data-fetcher/SKILL.md)|Given an article DOI or PubMed ID, discover and download the genomics data files deposited by the authors (VCF, FASTA, H5AD, CSV, JSON, BAM, etc.) from public repositories such as GEO, ENA, Zenodo, Figshare, Dryad, and OSF.|ClawBio|MIT|
|[arxiv](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/arxiv/SKILL.md) ↗|Use arxiv to explore publications and research records.|VenusFactory2|VenusFactory NC|
|[bgpt-mcp](third_party/ClawBio/ClawBio/skills/bgpt-mcp/SKILL.md)|Search scientific papers via the BGPT MCP server and retrieve structured experimental data — methods, results, conclusions, quality scores, and 25+ metadata fields per paper.|ClawBio|MIT|
|[bgpt-paper-search](third_party/K-Dense-AI/scientific-agent-skills/skills/bgpt-paper-search/SKILL.md)|Searches BGPT scientific papers by topic or DOI and retrieves claim-level evidence extracted from full text, including experiments, reported statistics, scope, limitations, and provenance.|K-Dense AI|MIT|
|[biorxiv](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/biorxiv/SKILL.md) ↗|Use biorxiv to explore publications and research records.|VenusFactory2|VenusFactory NC|
|[biorxiv-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biorxiv-skill/SKILL.md) ↗|Find publications and research records in biorxiv.|Life Sciences Research|Unspecified|
|[biorxiv-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/biorxiv-skill/SKILL.md) ↗|Find publications and research records in biorxiv.|Life Sciences Literature|Provider terms|
|[cadec-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/cadec/SKILL.md) ↗|Find publications and research records in cadec.|DrugClaw|Unspecified|
|[citation-management](third_party/K-Dense-AI/scientific-agent-skills/skills/citation-management/SKILL.md)|Comprehensive citation management for academic research.|K-Dense AI|MIT|
|[claw-semantic-sim](third_party/ClawBio/ClawBio/skills/claw-semantic-sim/SKILL.md)|Semantic Similarity Index for disease research literature using PubMedBERT embeddings|ClawBio|MIT|
|[ddi_corpus](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/ddi_corpus/SKILL.md) ↗|Find publications and research records in ddi corpus.|DrugClaw|Unspecified|
|[deep-research](third_party/InternScience/MolClaw/skills/LR_research/workflows/deep-research.md) · Workflow|Execute autonomous multi-step deep research on any topic.|MolClaw|MIT|
|[drugprot](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/drugprot/SKILL.md) ↗|Find publications and research records in drugprot.|DrugClaw|Unspecified|
|[exa-search](third_party/K-Dense-AI/scientific-agent-skills/skills/exa-search/SKILL.md)|Searches scientific and technical web content with Exa and extracts page or PDF text from URLs in batches.|K-Dense AI|MIT|
|[lit-synthesizer](third_party/ClawBio/ClawBio/skills/lit-synthesizer/SKILL.md)|Search PubMed and bioRxiv for bioinformatics literature, synthesise results into a structured report, and build a citation graph — all locally, with a reproducibility bundle.|ClawBio|MIT|
|[literature-review](third_party/K-Dense-AI/scientific-agent-skills/skills/literature-review/SKILL.md)|Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other appropriate sources.|K-Dense AI|MIT|
|[literature-review](third_party/HughYau/AcademicForge/skills/claude-science/literature-review/SKILL.md)|Find, verify, and synthesize scientific literature — from "what's the seminal paper for X" through full multi-source reviews.|AcademicForge|Apache-2.0|
|[literature-search](third_party/ssinder/bioinformatics-agent-skills/skills/literature-search/SKILL.md)|Use when mining academic literature from PubMed, OpenAlex or Semantic Scholar, searching by topic or keywords, deduplicating multi-source results, filtering by relevance or citation count, enriching missing abstracts, and exporting RIS.|Bioinformatics Agent|MIT|
|[literature-search-arxiv](third_party/google-deepmind/science-skills/skills/literature_search_arxiv/SKILL.md)|Search for scientific papers, preprints, and publications on arXiv.|DeepMind Science|Apache-2.0|
|[literature-search-biorxiv](third_party/google-deepmind/science-skills/skills/literature_search_biorxiv/SKILL.md)|Browse and filter life sciences, biology, and medical preprints from bioRxiv and medRxiv.|DeepMind Science|Apache-2.0|
|[literature-search-europepmc](third_party/google-deepmind/science-skills/skills/literature_search_europepmc/SKILL.md)|Search Europe PMC for scientific literature and download open-access full texts and PDFs.|DeepMind Science|Apache-2.0|
|[literature-search-openalex](third_party/google-deepmind/science-skills/skills/literature_search_openalex/SKILL.md)|Query the OpenAlex scholarly database for research papers, authors, institutions, topics, sources, publishers, funders, geo-locations, and keywords.|DeepMind Science|Apache-2.0|
|[medchem-journal-seminar](third_party/ESRShbb/MedChemSkills/skills/medchem-journal-seminar/SKILL.md)|Screen original research from a journal and date window or a selected bibliography, prioritize reading by a research question, and prepare evidence-linked journal club notes from verified PDFs.|MedChemSkills|MIT|
|[multi-search-engine](third_party/InternScience/MolClaw/skills/LR_research/tools/multi-search-engine/SKILL.md)|Multi search engine integration with 17 engines (8 CN + 9 Global).|MolClaw|MIT|
|[ncbi-pmc-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-pmc-skill/SKILL.md) ↗|Find publications and research records in ncbi-pmc.|Life Sciences Research|Unspecified|
|[ncbi-pmc-skill](https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/life-science-research/skills/ncbi-pmc-skill/SKILL.md) ↗|Find publications and research records in ncbi-pmc.|Life Sciences Literature|Provider terms|
|[openalex](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/openalex/SKILL.md) ↗|Use openalex to explore publications and research records.|VenusFactory2|VenusFactory NC|
|[paper-fulltext-extract](third_party/ssinder/bioinformatics-agent-skills/skills/paper-fulltext-extract/SKILL.md)|Use when extracting structured full text from scientific PDF papers, parsing section trees and figures, building a searchable corpus across many papers, or pulling lead sentences for rapid paper triage.|Bioinformatics Agent|MIT|
|[paper-lookup](third_party/K-Dense-AI/scientific-agent-skills/skills/paper-lookup/SKILL.md)|Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA status, and returns results with reproducible provenance.|K-Dense AI|MIT|
|[parallel-web](third_party/K-Dense-AI/scientific-agent-skills/skills/parallel-web/SKILL.md)|Uses Parallel CLI for web search, URL extraction, deep research, structured data enrichment, entity discovery, and recurring web monitoring.|K-Dense AI|MIT|
|[pdf-explore](third_party/HughYau/AcademicForge/skills/claude-science/pdf-explore/SKILL.md)|Use this skill when the user has attached a PDF, paper, report, or other document and the answer needs content from more than one place in it: summarize the methods or any other section, compare sections.|AcademicForge|Apache-2.0|
|[phee-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/phee/SKILL.md) ↗|Find publications and research records in phee.|DrugClaw|Unspecified|
|[psytar-query](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/psytar/SKILL.md) ↗|Find publications and research records in psytar.|DrugClaw|Unspecified|
|[pubmed](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/pubmed/SKILL.md) ↗|Use pubmed to explore publications and research records.|VenusFactory2|VenusFactory NC|
|[pubmed-database](third_party/google-deepmind/science-skills/skills/pubmed_database/SKILL.md)|Search PubMed for scientific literature, including published clinical trials.|DeepMind Science|Apache-2.0|
|[pubmed-search](third_party/InternScience/MolClaw/skills/LR_research/tools/pubmed-search/SKILL.md)|Search PubMed for scientific literature.|MolClaw|MIT|
|[pubmed-summariser](third_party/ClawBio/ClawBio/skills/pubmed-summariser/SKILL.md)|Search PubMed, preserve complete abstracts and sections, and produce research briefings with abstract openings or optional OpenAI/Ollama summaries.|ClawBio|MIT|
|[pyzotero](third_party/K-Dense-AI/scientific-agent-skills/skills/pyzotero/SKILL.md)|Manages Zotero reference libraries using the pyzotero Python client: retrieves, creates, updates, and deletes items, collections, tags, and attachments via the Zotero Web API v3 or local API.|K-Dense AI|MIT|
|[research-lookup](third_party/K-Dense-AI/scientific-agent-skills/skills/research-lookup/SKILL.md)|Compiles current scholarly evidence for a scientific manuscript or research brief when the user explicitly asks to gather literature, references, background evidence, competing findings, or a manuscript research packet.|K-Dense AI|MIT|
|[tac2017-adr](https://github.com/QSong-github/DrugClaw/blob/bc7b93ede2159e505e4e5b431ed75316913fa6f3/skills/drug_nlp/tac2017/SKILL.md) ↗|Find publications and research records in tac2017-adr.|DrugClaw|Unspecified|
|[tooluniverse-biomedical-fact-lookup](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-biomedical-fact-lookup/SKILL.md)|Answer biomedical FACTUAL / recall / multiple-choice questions by querying ToolUniverse database tools instead of answering from memory.|ToolUniverse|Apache-2.0|
|[tooluniverse-literature-deep-research](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-literature-deep-research/SKILL.md)|Deep literature review — PubMed, EuropePMC, bioRxiv preprints, citation networks, evidence synthesis.|ToolUniverse|Apache-2.0|
|[wikipedia-search](third_party/InternScience/MolClaw/skills/LR_research/tools/wikipedia-search/SKILL.md)|Search and fetch structured content from Wikipedia using the MediaWiki API for reliable, encyclopedic information|MolClaw|MIT|
|[Zotero](https://openai.com/business/plugins/zotero/) ↗|Manage references, collections and citations in Zotero.|Zotero|Provider terms|

</details>

<details>
<summary><strong>Writing &amp; peer review</strong> (19)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[hypogenic](third_party/K-Dense-AI/scientific-agent-skills/skills/hypogenic/SKILL.md)|Plans and audits use of ChicagoHAI HypoGeniC/HypoRefine for LLM-assisted hypothesis generation from labeled text datasets.|K-Dense AI|MIT|
|[hypothesis-generation](third_party/K-Dense-AI/scientific-agent-skills/skills/hypothesis-generation/SKILL.md)|Formulates evidence-bounded scientific questions, candidate hypotheses, rival explanations, causal or associational claims, discriminating predictions, measurements, and preregistration-ready analysis plans.|K-Dense AI|MIT|
|[nature_polishing](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/nature_polishing/SKILL.md) ↗|Edit English research prose and improve transitions.|VenusFactory2|VenusFactory NC|
|[nature_writing](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/nature_writing/SKILL.md) ↗|Organize results and discussion for a scientific manuscript.|VenusFactory2|VenusFactory NC|
|[paper-narrative](third_party/HughYau/AcademicForge/skills/claude-science/paper-narrative/SKILL.md)|Judge and reshape the STORY a paper's figures tell.|AcademicForge|Apache-2.0|
|[paperzilla](third_party/K-Dense-AI/scientific-agent-skills/skills/paperzilla/SKILL.md)|Reads projects, searches project feeds, and retrieves recommendations and canonical papers in Paperzilla through the pz CLI.|K-Dense AI|MIT|
|[peer-review](third_party/K-Dense-AI/scientific-agent-skills/skills/peer-review/SKILL.md)|Prepares evidence-bounded, constructive peer-review drafts and structured manuscript assessments.|K-Dense AI|MIT|
|[research-grants](third_party/K-Dense-AI/scientific-agent-skills/skills/research-grants/SKILL.md)|Supports research proposal preparation and review for NSF, NIH, DOE, DARPA, and Taiwan NSTC, including opportunity-specific requirements, aims, review criteria, budgets, broader impacts, forms, and resubmissions.|K-Dense AI|MIT|
|[scholar-evaluation](third_party/K-Dense-AI/scientific-agent-skills/skills/scholar-evaluation/SKILL.md)|Provides qualitative-first, evidence-traceable developmental review of scholarly works and audit low-stakes research-assessment rubrics with optional local quality controls.|K-Dense AI|MIT|
|[scientific-brainstorming](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-brainstorming/SKILL.md)|Facilitates evidence-aware scientific ideation with independent generation, structured discussion, explicit assumptions, transparent evaluation, adversarial review, and decision logs.|K-Dense AI|MIT|
|[scientific-critical-thinking](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-critical-thinking/SKILL.md)|Evaluates scientific claims and evidence quality.|K-Dense AI|MIT|
|[scientific-problem-selection](third_party/anthropics/knowledge-work-plugins/bio-research/skills/scientific-problem-selection/SKILL.md)|This skill should be used when scientists need help with research problem selection, project ideation, troubleshooting stuck projects, or strategic scientific decisions.|Anthropic|Apache-2.0|
|[scientific-slides](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-slides/SKILL.md)|Builds slide decks and presentations for research talks.|K-Dense AI|MIT|
|[scientific-writing](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-writing/SKILL.md)|Drafts, revises, and audits scientific manuscripts or reports with explicit evidence provenance, reporting-guideline coverage, authorship accountability, confidentiality controls, and local consistency checks.|K-Dense AI|MIT|
|[tooluniverse-nih-funding-landscape](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-nih-funding-landscape/SKILL.md)|Analyze NIH grant portfolios and funding history using the OpenNIH FY1985-present corpus, then connect grants to investigators, institutions, publications, clinical trials, patents, targets, or drugs with ToolUniverse.|ToolUniverse|Apache-2.0|
|[tooluniverse-scientific-peer-review](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-scientific-peer-review/SKILL.md)|Review scientific manuscripts, abstracts, methods, statistical analyses, results, discussions, protocols, and experimental designs using calibrated rubrics and prioritized revision advice.|ToolUniverse|Apache-2.0|
|[tooluniverse-scientific-problem-selection](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-scientific-problem-selection/SKILL.md)|Conversational framework for choosing what scientific problem to work on, pitching a new project idea, troubleshooting a stuck project, or making a strategic research decision.|ToolUniverse|Apache-2.0|
|[venue-templates](third_party/K-Dense-AI/scientific-agent-skills/skills/venue-templates/SKILL.md)|Prepares journal manuscripts, conference papers, research posters, and grant documents using venue-specific formatting guidance and bundled LaTeX scaffolds.|K-Dense AI|MIT|
|[what-if-oracle](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/what-if-oracle/SKILL.md) ↗|Explore how alternative assumptions change a research argument.|K-Dense AI|CC BY-NC-SA 4.0|

</details>

<details>
<summary><strong>Figures &amp; reporting</strong> (16)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[figure-composer](third_party/HughYau/AcademicForge/skills/claude-science/figure-composer/SKILL.md)|Compose one publication-grade multi-panel figure.|AcademicForge|Apache-2.0|
|[figure-style](third_party/HughYau/AcademicForge/skills/claude-science/figure-style/SKILL.md)|Publication-grade figure correctness and legibility rules.|AcademicForge|Apache-2.0|
|[illustrator-scientific-figure](third_party/ESRShbb/MedChemSkills/skills/illustrator-scientific-figure/SKILL.md)|Assemble, revise and verify editable scientific figures in Adobe Illustrator, preserving source mapping, native objects, linked images, fonts and color settings.|MedChemSkills|MIT|
|[infographics](third_party/K-Dense-AI/scientific-agent-skills/skills/infographics/SKILL.md)|Present research results as annotated infographics.|K-Dense AI|MIT|
|[latex-posters](third_party/K-Dense-AI/scientific-agent-skills/skills/latex-posters/SKILL.md)|Prepare a scientific poster in LaTeX.|K-Dense AI|MIT|
|[matplotlib](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/matplotlib/SKILL.md) ↗|Use matplotlib to explore figures &amp; reporting.|VenusFactory2|VenusFactory NC|
|[matplotlib](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/matplotlib/SKILL.md) ↗|Plot scientific data and control figure layout in Python.|K-Dense AI|Per entry|
|[nature_figure](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/nature_figure/SKILL.md) ↗|Review the formatting and legibility of scientific figures.|VenusFactory2|VenusFactory NC|
|[pptx-posters](third_party/K-Dense-AI/scientific-agent-skills/skills/pptx-posters/SKILL.md)|Creates and audits editable scientific posters in macro-free PowerPoint (.pptx) from author-approved local content and assets.|K-Dense AI|MIT|
|[scientific-figure-format](third_party/ESRShbb/MedChemSkills/skills/scientific-figure-format/SKILL.md)|Review and specify scientific figure layout, labels, typography and visual integrity across Western blots, quantitative plots, microscopy and chemical or mechanistic diagrams.|MedChemSkills|MIT|
|[scientific-figures](third_party/ssinder/bioinformatics-agent-skills/skills/scientific-figures/SKILL.md)|Use when generating publication-ready scientific figures: ROC curves, confusion matrix heatmaps, docking binding-energy heatmaps, pLDDT confidence histograms, SHAP summary beeswarms, or class distribution charts.|Bioinformatics Agent|MIT|
|[scientific-schematics](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-schematics/SKILL.md)|Generates scientific diagram drafts using Nano Banana 2 AI with smart iterative refinement.|K-Dense AI|MIT|
|[scientific-visualization](third_party/K-Dense-AI/scientific-agent-skills/skills/scientific-visualization/SKILL.md)|Creates and audits truthful, accessible, publication-ready scientific figures with Matplotlib, Seaborn, or Plotly.|K-Dense AI|MIT|
|[scientific-visualization](third_party/HughYau/AcademicForge/skills/scientific-visualization/SKILL.md)|Prepare scientific figures and check typography, colors and export settings.|AcademicForge|MIT|
|[seaborn](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/seaborn/SKILL.md) ↗|Use seaborn to explore figures &amp; reporting.|VenusFactory2|VenusFactory NC|
|[seaborn](third_party/K-Dense-AI/scientific-agent-skills/skills/seaborn/SKILL.md)|Plot statistical distributions and relationships in Python.|K-Dense AI|BSD-3-Clause|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=methods) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=methods&rank=stars)

<a name="area-tools"></a>

## General tools

<details>
<summary><strong>Agent development</strong> (24)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[autoskill](third_party/K-Dense-AI/scientific-agent-skills/skills/autoskill/SKILL.md)|Analyzes user-requested Screenpipe history windows to detect repeated research workflows, match existing scientific skills, and stage new skill drafts or composition recipes for review.|K-Dense AI|MIT|
|[aws-genai-ml-architect](third_party/awslabs/hcls-agent-skills/skills/aws-genai-ml-architect/SKILL.md)|Reasoning skill for designing AWS GenAI and ML architectures for healthcare and life sciences workloads.|AWS HCLS|MIT-0|
|[benchmark-runner](third_party/RConsortium/pharma-skills/_automation/benchmark-runner/SKILL.md) · Support|Auto-discover all skills with evals in RConsortium/pharma-skills, benchmark each with vs. without skill using matched isolated sessions, and post scored results to the linked GitHub issue.|R Consortium|MIT|
|[benchmark-summary](https://github.com/RConsortium/pharma-skills/blob/48a5a3b4cb58bec76d0df601d300802585242c00/_automation/benchmark-summary/SKILL.md) ↗ · Support|Summarize skill evaluations and recurrent failure patterns.|R Consortium|Unspecified|
|[clawpathy-autoresearch](third_party/ClawBio/ClawBio/skills/clawpathy-autoresearch/SKILL.md)|Eval-driven skill tuning.|ClawBio|MIT|
|[create-tooluniverse-skill](third_party/mims-harvard/ToolUniverse/skills/create-tooluniverse-skill/SKILL.md)|Create high-quality ToolUniverse skills following test-driven, implementation-agnostic methodology.|ToolUniverse|Apache-2.0|
|[devtu-benchmark-harness](third_party/mims-harvard/ToolUniverse/skills/devtu-benchmark-harness/SKILL.md)|Continuous improvement system for ToolUniverse tools, skills, and plugin.|ToolUniverse|Apache-2.0|
|[gen-docs](third_party/devxia/pie-protein-design-skills/.agents/skills/gen-docs/SKILL.md) · Support|Generate and maintain human-facing product documentation for the protein-design-skills plugin.|PIE Protein Design|MIT|
|[issue-to-eval](third_party/RConsortium/pharma-skills/_automation/issue-to-eval/SKILL.md) · Support|Converts one or more GitHub Issues into standardized benchmark data using automated scripts.|R Consortium|MIT|
|[molclaw-draft-workflow-authoring](third_party/InternScience/MolClaw/skills/L2_workflows/13-draft-workflow-authoring.md) · Workflow|Meta-workflow for autonomous draft workflow authoring.|MolClaw|MIT|
|[molclaw-skill-crystallization](third_party/InternScience/MolClaw/skills/L2_workflows/12-skill-crystallization.md) · Workflow|Meta-workflow for extracting reusable skill documents from successful execution traces.|MolClaw|MIT|
|[molclaw-skill-template-writer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-skill-template-writer/SKILL.md)|Formats extracted execution patterns into standard MolClaw skill documents.|MolClaw|MIT|
|[pi-agent](third_party/K-Dense-AI/scientific-agent-skills/skills/pi-agent/SKILL.md)|Builds with and operates Pi, the minimal terminal coding harness.|K-Dense AI|MIT|
|[skill-builder](third_party/ClawBio/ClawBio/skills/skill-builder/SKILL.md)|Scaffold a new ClawBio skill from a spec file (JSON/YAML) or interactively — generates SKILL.md, Python skeleton, tests, and updates catalog.json|ClawBio|MIT|
|[sync-changelog](third_party/devxia/pie-protein-design-skills/.agents/skills/sync-changelog/SKILL.md) · Support|Generate and sync the project changelog from git commit history into docs/en/release-notes/changelog.md and docs/zh/release-notes/changelog.md.|PIE Protein Design|MIT|
|[tooluniverse-antigravity-plugin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-antigravity-plugin/SKILL.md)|Install, set up, verify, update, pin, uninstall, or troubleshoot the ToolUniverse plugin on Google Antigravity (AGY / Antigravity IDE / Antigravity 2.0).|ToolUniverse|Apache-2.0|
|[tooluniverse-claude-code-plugin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-claude-code-plugin/SKILL.md)|Install the ToolUniverse Claude Code plugin in one step — provides MCP server with 2,700+ scientific tools, 160+ research skills, slash commands, hooks, and the research agent.|ToolUniverse|Apache-2.0|
|[tooluniverse-codex-plugin](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-codex-plugin/SKILL.md)|Install, set up, verify, update, pin, uninstall, or troubleshoot the ToolUniverse plugin on OpenAI Codex.|ToolUniverse|Apache-2.0|
|[tooluniverse-custom-tool](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-custom-tool/SKILL.md)|Add custom local tools to ToolUniverse alongside the 2,700+ built-in tools.|ToolUniverse|Apache-2.0|
|[tooluniverse-install-skills](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-install-skills/SKILL.md)|Detect and auto-install missing ToolUniverse research skills.|ToolUniverse|Apache-2.0|
|[tooluniverse-self-review](third_party/mims-harvard/ToolUniverse/skills/tooluniverse-self-review/SKILL.md)|Review existing work against the user's actual goal and surface evidence-backed strengths, gaps, risks, and next fixes.|ToolUniverse|Apache-2.0|
|[translate-docs](third_party/devxia/pie-protein-design-skills/.agents/skills/translate-docs/SKILL.md) · Support|Translate and sync bilingual documentation between docs/en/ and docs/zh/, and between README.md and README.zh.md, following source-of-truth rules and terminology table below.|PIE Protein Design|MIT|
|[weekly-summary](third_party/RConsortium/pharma-skills/_automation/weekly-summary/SKILL.md) · Support|Generate a concise weekly progress summary for the pharma_skills repository.|R Consortium|MIT|
|[workflow_skill_creator](https://github.com/ai4protein/VenusFactory2/blob/7febdd6afbc76d9fd90e414406875e84685895f5/src/agent/skills/workflow_skill_creator/SKILL.md) ↗|Organize a workflow as a reusable skill.|VenusFactory2|VenusFactory NC|

</details>

<details>
<summary><strong>Data processing</strong> (18)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[analyze](third_party/anthropics/knowledge-work-plugins/data/skills/analyze/SKILL.md)|Answer data questions -- from quick lookups to full analyses.|Anthropic|Apache-2.0|
|[bigquery-public](third_party/ClawBio/ClawBio/skills/bigquery-public/SKILL.md)|Run read-only SQL against BigQuery public datasets with local result capture, cost safeguards, and reproducibility outputs.|ClawBio|MIT|
|[build-dashboard](third_party/anthropics/knowledge-work-plugins/data/skills/build-dashboard/SKILL.md)|Build an interactive HTML dashboard with charts, filters, and tables.|Anthropic|Apache-2.0|
|[create-viz](third_party/anthropics/knowledge-work-plugins/data/skills/create-viz/SKILL.md)|Create publication-quality visualizations with Python.|Anthropic|Apache-2.0|
|[dask](third_party/K-Dense-AI/scientific-agent-skills/skills/dask/SKILL.md)|Process large datasets with parallel arrays and data frames.|K-Dense AI|BSD-3-Clause|
|[data-context-extractor](third_party/anthropics/knowledge-work-plugins/data/skills/data-context-extractor/SKILL.md)|Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts.|Anthropic|Apache-2.0|
|[data-extractor](third_party/ClawBio/ClawBio/skills/data-extractor/SKILL.md)|Extract numerical data from scientific figure images using Claude vision + OpenCV calibration.|ClawBio|MIT|
|[data-visualization](third_party/anthropics/knowledge-work-plugins/data/skills/data-visualization/SKILL.md)|Create effective data visualizations with Python (matplotlib, seaborn, plotly).|Anthropic|Apache-2.0|
|[explore-data](third_party/anthropics/knowledge-work-plugins/data/skills/explore-data/SKILL.md)|Profile and explore a dataset to understand its shape, quality, and patterns.|Anthropic|Apache-2.0|
|[matlab](third_party/K-Dense-AI/scientific-agent-skills/skills/matlab/SKILL.md)|Builds, reviews, migrates, and plans MATLAB or GNU Octave numerical workflows.|K-Dense AI|MIT|
|[polars](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/polars/SKILL.md) ↗|Query and transform tabular data in Polars.|K-Dense AI|Per entry|
|[sql-queries](third_party/anthropics/knowledge-work-plugins/data/skills/sql-queries/SKILL.md)|Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.).|Anthropic|Apache-2.0|
|[statistical-analysis](third_party/anthropics/knowledge-work-plugins/data/skills/statistical-analysis/SKILL.md)|Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing.|Anthropic|Apache-2.0|
|[sympy](https://github.com/K-Dense-AI/scientific-agent-skills/blob/cf1d86a151032053f89089b79f24642240b754cb/skills/sympy/SKILL.md) ↗|Perform symbolic algebra and calculus in Python.|K-Dense AI|Per entry|
|[vaex](third_party/K-Dense-AI/scientific-agent-skills/skills/vaex/SKILL.md)|Processes large tabular scientific datasets with Vaex expressions, filtered views, streamed statistics, binned visualizations, and file conversion.|K-Dense AI|MIT|
|[validate-data](third_party/anthropics/knowledge-work-plugins/data/skills/validate-data/SKILL.md)|QA an analysis before sharing -- methodology, accuracy, and bias checks.|Anthropic|Apache-2.0|
|[write-query](third_party/anthropics/knowledge-work-plugins/data/skills/write-query/SKILL.md)|Write optimized SQL for your dialect with best practices.|Anthropic|Apache-2.0|
|[zarr-python](third_party/K-Dense-AI/scientific-agent-skills/skills/zarr-python/SKILL.md)|Stores and queries chunked N-D scientific arrays with Zarr-Python 3, including codecs, sharding, S3/GCS storage, and NumPy/Dask/Xarray integration.|K-Dense AI|MIT|

</details>

<details>
<summary><strong>Patent &amp; industry analysis</strong> (189)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[ai-amazing-tech](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/ai-amazing-tech/SKILL.md) ↗|Review ai amazing tech with Patsnap.|Patsnap|Unspecified|
|[altshuller-perspective](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/altshuller-perspective/SKILL.md) ↗|Review altshuller perspective with Patsnap.|Patsnap|Unspecified|
|[analyze-digital-construction-technologies-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-digital-construction-technologies-rd/SKILL.md) ↗|Review analyze digital construction technologies rd with Patsnap.|Patsnap|Unspecified|
|[analyze-patent-family-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-patent-family-ip/SKILL.md) ↗|Review analyze patent family ip with Patsnap.|Patsnap|Unspecified|
|[analyze-patent-search-results-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-patent-search-results-ip/SKILL.md) ↗|Review analyze patent search results ip with Patsnap.|Patsnap|Unspecified|
|[analyze-technology-patent-trends-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/analyze-technology-patent-trends-ip/SKILL.md) ↗|Review analyze technology patent trends ip with Patsnap.|Patsnap|Unspecified|
|[applicant-tech-patent-retrieval](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/applicant-tech-patent-retrieval/SKILL.md) ↗|Review applicant tech patent retrieval with Patsnap.|Patsnap|Unspecified|
|[apply-altshuller-triz-thinking-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/apply-altshuller-triz-thinking-rd/SKILL.md) ↗|Review apply altshuller triz thinking rd with Patsnap.|Patsnap|Unspecified|
|[assess-automotive-lighting-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-automotive-lighting-ip/SKILL.md) ↗|Review assess automotive lighting ip with Patsnap.|Patsnap|Unspecified|
|[assess-high-value-patent-portfolio-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-high-value-patent-portfolio-ip/SKILL.md) ↗|Review assess high value patent portfolio ip with Patsnap.|Patsnap|Unspecified|
|[assess-technology-market-and-patent-landscape-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/assess-technology-market-and-patent-landscape-ip/SKILL.md) ↗|Review assess technology market and patent landscape ip with Patsnap.|Patsnap|Unspecified|
|[asset-dashboard-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/asset-dashboard-search/SKILL.md) ↗|Review asset dashboard search with Patsnap.|Patsnap|Unspecified|
|[audit-catalyst-experimental-methods-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/audit-catalyst-experimental-methods-rd/SKILL.md) ↗|Review audit catalyst experimental methods rd with Patsnap.|Patsnap|Unspecified|
|[auto-industry-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/auto-industry-report/SKILL.md) ↗|Review auto industry report with Patsnap.|Patsnap|Unspecified|
|[auto-lamp-ip-advisor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/auto-lamp-ip-advisor/SKILL.md) ↗|Review auto lamp ip advisor with Patsnap.|Patsnap|Unspecified|
|[automotive-patent-valuation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/automotive-patent-valuation/SKILL.md) ↗|Review automotive patent valuation with Patsnap.|Patsnap|Unspecified|
|[base-station-antenna-monitor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/base-station-antenna-monitor/SKILL.md) ↗|Review base station antenna monitor with Patsnap.|Patsnap|Unspecified|
|[build-oled-technology-intelligence-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/build-oled-technology-intelligence-rd/SKILL.md) ↗|Review build oled technology intelligence rd with Patsnap.|Patsnap|Unspecified|
|[build-patent-asset-dashboard-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/build-patent-asset-dashboard-ip/SKILL.md) ↗|Review build patent asset dashboard ip with Patsnap.|Patsnap|Unspecified|
|[catalyst-method-auditor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/catalyst-method-auditor/SKILL.md) ↗|Review catalyst method auditor with Patsnap.|Patsnap|Unspecified|
|[ceae-skill](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/ceae-skill/SKILL.md) ↗|Trace the root causes of hardware performance problems.|Patsnap|Unspecified|
|[classify-technical-evidence-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/classify-technical-evidence-ip/SKILL.md) ↗|Review classify technical evidence ip with Patsnap.|Patsnap|Unspecified|
|[client-demo-portal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/client-demo-portal/SKILL.md) ↗|Review client demo portal with Patsnap.|Patsnap|Unspecified|
|[cn-patent-oa-response](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/cn-patent-oa-response/SKILL.md) ↗|Review cn patent oa response with Patsnap.|Patsnap|Unspecified|
|[company-innovation-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/company-innovation-assessment/SKILL.md) ↗|Review company innovation assessment with Patsnap.|Patsnap|Unspecified|
|[company-tech-profile](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/company-tech-profile/SKILL.md) ↗|Review company tech profile with Patsnap.|Patsnap|Unspecified|
|[company-tech-profile-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/company-tech-profile-zhcn/SKILL.md) ↗|Review company tech profile with Patsnap.|Patsnap|Unspecified|
|[competitive-intel-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitive-intel-report/SKILL.md) ↗|Review competitive intel report with Patsnap.|Patsnap|Unspecified|
|[competitive-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/competitive-landscape/SKILL.md) ↗|Review competitive landscape with Patsnap.|Patsnap|Unspecified|
|[competitive-landscape-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/competitive-landscape-zhcn/SKILL.md) ↗|Review competitive landscape with Patsnap.|Patsnap|Unspecified|
|[competitive-patent-analysis](third_party/patsnap/skills/ip/competitive-patent-analysis/SKILL.md)|Review competitive patent analysis with Patsnap.|Patsnap|Apache-2.0|
|[competitive-patent-analysis-zhcn](third_party/patsnap/skills/ip/competitive-patent-analysis-zhcn/SKILL.md)|Review competitive patent analysis with Patsnap.|Patsnap|Apache-2.0|
|[competitive-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitive-patent-landscape/SKILL.md) ↗|Review competitive patent landscape with Patsnap.|Patsnap|Unspecified|
|[competitor-patent-landscape](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitor-patent-landscape/SKILL.md) ↗|Review competitor patent landscape with Patsnap.|Patsnap|Unspecified|
|[competitor-skill](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/competitor-skill/SKILL.md) ↗|Compare competitors using a patent search query.|Patsnap|Unspecified|
|[complete-invention-disclosures-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/complete-invention-disclosures-rd/SKILL.md) ↗|Review complete invention disclosures rd with Patsnap.|Patsnap|Unspecified|
|[conduct-patent-research-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/conduct-patent-research-ip/SKILL.md) ↗|Review conduct patent research ip with Patsnap.|Patsnap|Unspecified|
|[corp-innovation-brief](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/corp-innovation-brief/SKILL.md) ↗|Review corp innovation brief with Patsnap.|Patsnap|Unspecified|
|[cost-case-apps](third_party/patsnap/skills/engineering/cost-case-apps/SKILL.md)|Review cost case apps with Patsnap.|Patsnap|Apache-2.0|
|[cost-case-apps-zhcn](third_party/patsnap/skills/engineering/cost-case-apps-zhcn/SKILL.md)|Review cost case apps with Patsnap.|Patsnap|Apache-2.0|
|[create-company-patent-profile-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-company-patent-profile-ip/SKILL.md) ↗|Review create company patent profile ip with Patsnap.|Patsnap|Unspecified|
|[create-fto-screening-report-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-fto-screening-report-ip/SKILL.md) ↗|Review create FTO screening report ip with Patsnap.|Patsnap|Unspecified|
|[create-patent-based-rd-briefing-rd](third_party/patsnap/skills/open-platform/create-patent-based-rd-briefing-rd/SKILL.md)|Review create patent based rd briefing rd with Patsnap.|Patsnap|MIT|
|[create-patent-landscape-overview-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-patent-landscape-overview-ip/SKILL.md) ↗|Review create patent landscape overview ip with Patsnap.|Patsnap|Unspecified|
|[create-patent-search-report-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-patent-search-report-ip/SKILL.md) ↗|Review create patent search report ip with Patsnap.|Patsnap|Unspecified|
|[create-technology-competitive-intelligence-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-technology-competitive-intelligence-rd/SKILL.md) ↗|Review create technology competitive intelligence rd with Patsnap.|Patsnap|Unspecified|
|[create-technology-insight-report-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-technology-insight-report-rd/SKILL.md) ↗|Review create technology insight report rd with Patsnap.|Patsnap|Unspecified|
|[create-technology-intelligence-briefing-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/create-technology-intelligence-briefing-ip/SKILL.md) ↗|Review create technology intelligence briefing ip with Patsnap.|Patsnap|Unspecified|
|[cross-border-patent-risk-screen](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/cross-border-patent-risk-screen/SKILL.md) ↗|Review cross border patent risk screen with Patsnap.|Patsnap|Unspecified|
|[deepcost-apps](third_party/patsnap/skills/engineering/deepcost-apps/SKILL.md)|Review deepcost apps with Patsnap.|Patsnap|Apache-2.0|
|[deepcost-apps-zhcn](third_party/patsnap/skills/engineering/deepcost-apps-zhcn/SKILL.md)|Review deepcost apps with Patsnap.|Patsnap|Apache-2.0|
|[design-around-multiple-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/design-around-multiple-patents-ip/SKILL.md) ↗|Review design around multiple patents ip with Patsnap.|Patsnap|Unspecified|
|[design-fto-search-mcp](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/ip-design-fto-search/SKILL.md) ↗|Review design FTO search mcp with Patsnap.|Patsnap / EN|Unspecified|
|[design-fto-search-mcp](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/ip-design-fto-search-zhcn/SKILL.md) ↗|Review design FTO search mcp with Patsnap.|Patsnap / ZH|Unspecified|
|[develop-patent-design-arounds-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/develop-patent-design-arounds-ip/SKILL.md) ↗|Review develop patent design arounds ip with Patsnap.|Patsnap|Unspecified|
|[diagnose-hardware-root-causes-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/diagnose-hardware-root-causes-rd/SKILL.md) ↗|Review diagnose hardware root causes rd with Patsnap.|Patsnap|Unspecified|
|[disclosure-completion-assistant](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/disclosure-completion-assistant/SKILL.md) ↗|Review disclosure completion assistant with Patsnap.|Patsnap|Unspecified|
|[discover-patent-white-space-opportunities](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/discover-patent-white-space-opportunities/SKILL.md) ↗|Review discover patent white space opportunities with Patsnap.|Patsnap|Unspecified|
|[enterprise-carbon-credit-rating](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/enterprise-carbon-credit-rating/SKILL.md) ↗|Review enterprise carbon credit rating with Patsnap.|Patsnap|Unspecified|
|[enterprise-patent-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/enterprise-patent-report/SKILL.md) ↗|Review enterprise patent report with Patsnap.|Patsnap|Unspecified|
|[european-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/european-patent-claims-review/SKILL.md) ↗|Review european patent claims review with Patsnap.|Patsnap|Unspecified|
|[evaluate-patent-transfer-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/evaluate-patent-transfer-ip/SKILL.md) ↗|Review evaluate patent transfer ip with Patsnap.|Patsnap|Unspecified|
|[evidence-based-labeling](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/evidence-based-labeling/SKILL.md) ↗|Review evidence based labeling with Patsnap.|Patsnap|Unspecified|
|[experiment-dataset-costing](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/experiment-dataset-costing/SKILL.md) ↗|Review experiment dataset costing with Patsnap.|Patsnap|Unspecified|
|[external-tech-acquisition](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/external-tech-acquisition/SKILL.md) ↗|Review external tech acquisition with Patsnap.|Patsnap|Unspecified|
|[feasibility-mcpapps](third_party/patsnap/skills/engineering/feasibility-mcpapps/SKILL.md)|Review feasibility mcpapps with Patsnap.|Patsnap|Apache-2.0|
|[feasibility-mcpapps-zhcn](third_party/patsnap/skills/engineering/feasibility-mcpapps-zhcn/SKILL.md)|Review feasibility mcpapps with Patsnap.|Patsnap|Apache-2.0|
|[feasibility-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/feasibility-review/SKILL.md) ↗|Review feasibility review with Patsnap.|Patsnap|Unspecified|
|[find-cross-industry-functional-solutions-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/find-cross-industry-functional-solutions-rd/SKILL.md) ↗|Review find cross industry functional solutions rd with Patsnap.|Patsnap|Unspecified|
|[free-patent-search-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/free-patent-search-zhcn/SKILL.md) ↗|Review free patent search with Patsnap.|Patsnap|Proprietary|
|[fto-report-quality](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/fto-report-quality/SKILL.md) ↗|Review FTO report quality with Patsnap.|Patsnap|Unspecified|
|[fto-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/fto-search/SKILL.md) ↗|Review FTO search with Patsnap.|Patsnap|Unspecified|
|[high-value-patent-package](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/high-value-patent-package/SKILL.md) ↗|Review high value patent package with Patsnap.|Patsnap|Unspecified|
|[identify-patent-commercialization-opportunities-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/identify-patent-commercialization-opportunities-ip/SKILL.md) ↗|Review identify patent commercialization opportunities ip with Patsnap.|Patsnap|Unspecified|
|[identify-patent-white-space-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/identify-patent-white-space-ip/SKILL.md) ↗|Review identify patent white space ip with Patsnap.|Patsnap|Unspecified|
|[identify-rd-directions-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/identify-rd-directions-rd/SKILL.md) ↗|Review identify rd directions rd with Patsnap.|Patsnap|Unspecified|
|[industry-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/industry-analysis/SKILL.md) ↗|Review industry analysis with Patsnap.|Patsnap|Unspecified|
|[industry-chain-intelligence](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/industry-chain-intelligence/SKILL.md) ↗|Review industry chain intelligence with Patsnap.|Patsnap|Unspecified|
|[innovation-radar](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/innovation-radar/SKILL.md) ↗|Review innovation radar with Patsnap.|Patsnap|Unspecified|
|[inventor-resignation-monitor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/inventor-resignation-monitor/SKILL.md) ↗|Review inventor resignation monitor with Patsnap.|Patsnap|Unspecified|
|[ip-eou-investigation](third_party/patsnap/skills/ip/ip-eou-investigation/SKILL.md)|Review ip eou investigation with Patsnap.|Patsnap|Apache-2.0|
|[ip-eou-investigation-zhcn](third_party/patsnap/skills/ip/ip-eou-investigation-zhcn/SKILL.md)|Review ip eou investigation with Patsnap.|Patsnap|Apache-2.0|
|[ip-fto-search](third_party/patsnap/skills/ip/ip-fto-search/SKILL.md)|Review ip FTO search with Patsnap.|Patsnap|Apache-2.0|
|[ip-fto-search-zhcn](third_party/patsnap/skills/ip/ip-fto-search-zhcn/SKILL.md)|Review ip FTO search with Patsnap.|Patsnap|Apache-2.0|
|[ip-innovation-harvesting](third_party/patsnap/skills/ip/ip-innovation-harvesting/SKILL.md)|Review ip innovation harvesting with Patsnap.|Patsnap|Apache-2.0|
|[ip-innovation-harvesting-zhcn](third_party/patsnap/skills/ip/ip-innovation-harvesting-zhcn/SKILL.md)|Review ip innovation harvesting with Patsnap.|Patsnap|Apache-2.0|
|[ip-novelty-search](third_party/patsnap/skills/ip/ip-novelty-search/SKILL.md)|Review ip novelty search with Patsnap.|Patsnap|Apache-2.0|
|[ip-novelty-search-zhcn](third_party/patsnap/skills/ip/ip-novelty-search-zhcn/SKILL.md)|Review ip novelty search with Patsnap.|Patsnap|Apache-2.0|
|[ip-portfolio-analysis](third_party/patsnap/skills/ip/ip-portfolio-analysis/SKILL.md)|Review ip portfolio analysis with Patsnap.|Patsnap|Apache-2.0|
|[ip-portfolio-analysis-zhcn](third_party/patsnap/skills/ip/ip-portfolio-analysis-zhcn/SKILL.md)|Review ip portfolio analysis with Patsnap.|Patsnap|Apache-2.0|
|[ip-stat-workflow](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/ip-stat-workflow/SKILL.md) ↗|Review ip stat workflow with Patsnap.|Patsnap|Unspecified|
|[j-patent-strategy-analyzer](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/j-patent-strategy-analyzer/SKILL.md) ↗|Review j patent strategy analyzer with Patsnap.|Patsnap|Unspecified|
|[jp-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/jp-patent-claims-review/SKILL.md) ↗|Review jp patent claims review with Patsnap.|Patsnap|Unspecified|
|[kr-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/kr-patent-claims-review/SKILL.md) ↗|Review kr patent claims review with Patsnap.|Patsnap|Unspecified|
|[litigation-risk-monitor](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/litigation-risk-monitor/SKILL.md) ↗|Review litigation risk monitor with Patsnap.|Patsnap|Unspecified|
|[manage-patent-portfolio-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/manage-patent-portfolio-ip/SKILL.md) ↗|Review manage patent portfolio ip with Patsnap.|Patsnap|Unspecified|
|[map-competitive-patent-landscape-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/map-competitive-patent-landscape-ip/SKILL.md) ↗|Review map competitive patent landscape ip with Patsnap.|Patsnap|Unspecified|
|[map-product-features-to-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/map-product-features-to-patents-ip/SKILL.md) ↗|Review map product features to patents ip with Patsnap.|Patsnap|Unspecified|
|[market-demand-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/market-demand-assessment/SKILL.md) ↗|Review market demand assessment with Patsnap.|Patsnap|Unspecified|
|[match-technology-transfer-opportunities-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/match-technology-transfer-opportunities-ip/SKILL.md) ↗|Review match technology transfer opportunities ip with Patsnap.|Patsnap|Unspecified|
|[mine-patentable-inventions-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/mine-patentable-inventions-ip/SKILL.md) ↗|Review mine patentable inventions ip with Patsnap.|Patsnap|Unspecified|
|[monitor-competitor-patent-landscape-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-competitor-patent-landscape-ip/SKILL.md) ↗|Review monitor competitor patent landscape ip with Patsnap.|Patsnap|Unspecified|
|[monitor-inventor-mobility-signals-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-inventor-mobility-signals-rd/SKILL.md) ↗|Review monitor inventor mobility signals rd with Patsnap.|Patsnap|Unspecified|
|[monitor-patent-litigation-risk-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/monitor-patent-litigation-risk-ip/SKILL.md) ↗|Review monitor patent litigation risk ip with Patsnap.|Patsnap|Unspecified|
|[multi-patent-avoidance](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/multi-patent-avoidance/SKILL.md) ↗|Review multi patent avoidance with Patsnap.|Patsnap|Unspecified|
|[nsfc-joint-fund-proposal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/nsfc-joint-fund-proposal/SKILL.md) ↗|Review nsfc joint fund proposal with Patsnap.|Patsnap|Unspecified|
|[oled-intelligence-portal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/oled-intelligence-portal/SKILL.md) ↗|Review oled intelligence portal with Patsnap.|Patsnap|Unspecified|
|[opportunities](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/opportunities/SKILL.md) ↗|Assess patent opportunities for a specific technology.|Patsnap|Unspecified|
|[overseas-patent-translation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/overseas-patent-translation/SKILL.md) ↗|Review overseas patent translation with Patsnap.|Patsnap|Unspecified|
|[park-investment-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/park-investment-report/SKILL.md) ↗|Review park investment report with Patsnap.|Patsnap|Unspecified|
|[patent-analysis-insights](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-analysis-insights/SKILL.md) ↗|Review patent analysis insights with Patsnap.|Patsnap|Unspecified|
|[patent-application-evaluation-assistant](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-application-evaluation-assistant/SKILL.md) ↗|Review patent application evaluation assistant with Patsnap.|Patsnap|Unspecified|
|[patent-asset-grading](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-asset-grading/SKILL.md) ↗|Review patent asset grading with Patsnap.|Patsnap|Unspecified|
|[patent-avoidance-design](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-avoidance-design/SKILL.md) ↗|Review patent avoidance design with Patsnap.|Patsnap|Unspecified|
|[patent-family-analyzer](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-family-analyzer/SKILL.md) ↗|Review patent family analyzer with Patsnap.|Patsnap|Unspecified|
|[patent-infringement-watch](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-infringement-watch/SKILL.md) ↗|Review patent infringement watch with Patsnap.|Patsnap|Unspecified|
|[patent-inventor-profile-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-inventor-profile-report/SKILL.md) ↗|Review patent inventor profile report with Patsnap.|Patsnap|Unspecified|
|[patent-layout-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-layout-analysis/SKILL.md) ↗|Review patent layout analysis with Patsnap.|Patsnap|Unspecified|
|[patent-lifecycle-agent](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-lifecycle-agent/SKILL.md) ↗|Review patent lifecycle agent with Patsnap.|Patsnap|Unspecified|
|[patent-management-system](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-management-system/SKILL.md) ↗|Review patent management system with Patsnap.|Patsnap|Unspecified|
|[patent-mining-agent](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-mining-agent/SKILL.md) ↗|Review patent mining agent with Patsnap.|Patsnap|Unspecified|
|[patent-panorama-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-analysis/SKILL.md) ↗|Review patent panorama analysis with Patsnap.|Patsnap|Unspecified|
|[patent-panorama-insights](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights/SKILL.md) ↗|Review patent panorama insights with Patsnap.|Patsnap|Unspecified|
|[patent-panorama-insights-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-report/SKILL.md) ↗|Review patent panorama insights report with Patsnap.|Patsnap|Unspecified|
|[patent-panorama-insights-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-search/SKILL.md) ↗|Review patent panorama insights search with Patsnap.|Patsnap|Unspecified|
|[patent-panorama-insights-stats](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-stats/SKILL.md) ↗|Review patent panorama insights stats with Patsnap.|Patsnap|Unspecified|
|[patent-panorama-insights-tag](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-panorama-insights-tag/SKILL.md) ↗|Review patent panorama insights tag with Patsnap.|Patsnap|Unspecified|
|[patent-portfolio-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-portfolio-report/SKILL.md) ↗|Review patent portfolio report with Patsnap.|Patsnap|Unspecified|
|[patent-pre-evaluation-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-pre-evaluation-report/SKILL.md) ↗|Review patent pre evaluation report with Patsnap.|Patsnap|Unspecified|
|[patent-pre-filing-assessment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-pre-filing-assessment/SKILL.md) ↗|Review patent pre filing assessment with Patsnap.|Patsnap|Unspecified|
|[patent-project-proposal](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-project-proposal/SKILL.md) ↗|Review patent project proposal with Patsnap.|Patsnap|Unspecified|
|[patent-quality-review-pro](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-quality-review-pro/SKILL.md) ↗|Review patent quality review pro with Patsnap.|Patsnap|Unspecified|
|[patent-research-analyst](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-research-analyst/SKILL.md) ↗|Review patent research analyst with Patsnap.|Patsnap|Unspecified|
|[patent-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/free-patent-search/SKILL.md) ↗|Review patent search with Patsnap.|Patsnap|Proprietary|
|[patent-search-report-reviewer](third_party/patsnap/skills/ip/patent-search-report-reviewer/SKILL.md)|Review patent search report reviewer with Patsnap.|Patsnap|Apache-2.0|
|[patent-search-report-reviewer-zhcn](third_party/patsnap/skills/ip/patent-search-report-reviewer-zhcn/SKILL.md)|Review patent search report reviewer with Patsnap.|Patsnap|Apache-2.0|
|[patent-transfer](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/patent-transfer/SKILL.md) ↗|Review patent transfer with Patsnap.|Patsnap|Unspecified|
|[patsnap-triz-case-library](third_party/patsnap/skills/engineering/patsnap-triz-case-library/SKILL.md)|Review patsnap triz case library with Patsnap.|Patsnap|Apache-2.0|
|[patsnap-triz-case-library-zhcn](third_party/patsnap/skills/engineering/patsnap-triz-case-library-zhcn/SKILL.md)|Review patsnap triz case library with Patsnap.|Patsnap|Apache-2.0|
|[pps-tag](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/pps-tag/SKILL.md) ↗|Develop a classification scheme for patent landscape analysis.|Patsnap|Unspecified|
|[prism-auto-config-map](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/prism-auto-config-map/SKILL.md) ↗|Compare vehicle features with technical literature and patents.|Patsnap|Unspecified|
|[product-feature-patent-finder](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/product-feature-patent-finder/SKILL.md) ↗|Review product feature patent finder with Patsnap.|Patsnap|Unspecified|
|[qiye-risk-platform](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/qiye-risk-platform/SKILL.md) ↗|Review qiye risk platform with Patsnap.|Patsnap|Unspecified|
|[rd-direction-finder](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/rd-direction-finder/SKILL.md) ↗|Review rd direction finder with Patsnap.|Patsnap|Unspecified|
|[rd-initiation-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/rd-initiation-review/SKILL.md) ↗|Review rd initiation review with Patsnap.|Patsnap|Unspecified|
|[rd-initiation-review-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/rd-initiation-review-zhcn/SKILL.md) ↗|Review rd initiation review with Patsnap.|Patsnap|Unspecified|
|[rd-ip-accelerator](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/rd-ip-accelerator/SKILL.md) ↗|Review rd ip accelerator with Patsnap.|Patsnap|Unspecified|
|[reactivate-underused-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/reactivate-underused-patents-ip/SKILL.md) ↗|Review reactivate underused patents ip with Patsnap.|Patsnap|Unspecified|
|[review-ep-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-ep-patent-claims-ip/SKILL.md) ↗|Review review ep patent claims ip with Patsnap.|Patsnap|Unspecified|
|[review-fto-report-quality-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-fto-report-quality-ip/SKILL.md) ↗|Review review FTO report quality ip with Patsnap.|Patsnap|Unspecified|
|[review-japanese-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-japanese-patent-claims-ip/SKILL.md) ↗|Review review japanese patent claims ip with Patsnap.|Patsnap|Unspecified|
|[review-korean-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-korean-patent-claims-ip/SKILL.md) ↗|Review review korean patent claims ip with Patsnap.|Patsnap|Unspecified|
|[review-us-patent-claims-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/review-us-patent-claims-ip/SKILL.md) ↗|Review review us patent claims ip with Patsnap.|Patsnap|Unspecified|
|[run-advanced-patent-query-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/run-advanced-patent-query-ip/SKILL.md) ↗|Review run advanced patent query ip with Patsnap.|Patsnap|Unspecified|
|[scan-emerging-ai-technologies-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/scan-emerging-ai-technologies-rd/SKILL.md) ↗|Review scan emerging ai technologies rd with Patsnap.|Patsnap|Unspecified|
|[scan-emerging-innovation-signals-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/scan-emerging-innovation-signals-rd/SKILL.md) ↗|Review scan emerging innovation signals rd with Patsnap.|Patsnap|Unspecified|
|[screen-cross-border-patent-risk-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/screen-cross-border-patent-risk-ip/SKILL.md) ↗|Review screen cross border patent risk ip with Patsnap.|Patsnap|Unspecified|
|[search-applicant-technology-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/search-applicant-technology-patents-ip/SKILL.md) ↗|Review search applicant technology patents ip with Patsnap.|Patsnap|Unspecified|
|[search-patents-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/search-patents-ip/SKILL.md) ↗|Review search patents ip with Patsnap.|Patsnap|Unspecified|
|[semi-intel-platform](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/semi-intel-platform/SKILL.md) ↗|Compare semiconductor equipment, patents and supply chain risks.|Patsnap|Unspecified|
|[sep-drafting](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/ip/sep-drafting-zhcn/SKILL.md) ↗|Review sep drafting with Patsnap.|Patsnap|Unspecified|
|[sleeping-patent-asset-activation](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/sleeping-patent-asset-activation/SKILL.md) ↗|Review sleeping patent asset activation with Patsnap.|Patsnap|Unspecified|
|[smart-construction-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smart-construction-analysis/SKILL.md) ↗|Review smart construction analysis with Patsnap.|Patsnap|Unspecified|
|[smart-document-parser](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smart-document-parser/SKILL.md) ↗|Review smart document parser with Patsnap.|Patsnap|Unspecified|
|[smart-intel](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smart-intel/SKILL.md) ↗|Gather industry intelligence and relevant policy information.|Patsnap|Unspecified|
|[smartlink-ip-workbench](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/smartlink-ip-workbench/SKILL.md) ↗|Review patent search results and related IP analyses.|Patsnap|Unspecified|
|[tag-patent-search-results-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tag-patent-search-results-ip/SKILL.md) ↗|Review tag patent search results ip with Patsnap.|Patsnap|Unspecified|
|[tech-alliance-leader-scout](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-alliance-leader-scout/SKILL.md) ↗|Review tech alliance leader scout with Patsnap.|Patsnap|Unspecified|
|[tech-briefing](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-briefing/SKILL.md) ↗|Review tech briefing with Patsnap.|Patsnap|Unspecified|
|[tech-evolution-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-evolution-analysis/SKILL.md) ↗|Review tech evolution analysis with Patsnap.|Patsnap|Unspecified|
|[tech-insight-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-insight-report/SKILL.md) ↗|Review tech insight report with Patsnap.|Patsnap|Unspecified|
|[tech-report-skill](third_party/patsnap/skills/open-platform/tech-report-skill/SKILL.md)|Review tech report skill with Patsnap.|Patsnap|MIT|
|[tech-route-comparison](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/tech-route-comparison/SKILL.md) ↗|Review tech route comparison with Patsnap.|Patsnap|Unspecified|
|[tech-route-comparison-zhcn](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/tech-route-comparison-zhcn/SKILL.md) ↗|Review tech route comparison with Patsnap.|Patsnap|Unspecified|
|[tech-transfer-match](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-transfer-match/SKILL.md) ↗|Review tech transfer match with Patsnap.|Patsnap|Unspecified|
|[tech-transfer-target-discovery](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/tech-transfer-target-discovery/SKILL.md) ↗|Review tech transfer target discovery with Patsnap.|Patsnap|Unspecified|
|[technology-insight-analysis](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/technology-insight-analysis/SKILL.md) ↗|Review technology insight analysis with Patsnap.|Patsnap|Unspecified|
|[trace-technology-evolution-rd](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/trace-technology-evolution-rd/SKILL.md) ↗|Review trace technology evolution rd with Patsnap.|Patsnap|Unspecified|
|[trademark-similarity-judgment](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/trademark-similarity-judgment/SKILL.md) ↗|Review trademark similarity judgment with Patsnap.|Patsnap|Unspecified|
|[translate-patents-for-foreign-filing-ip](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/translate-patents-for-foreign-filing-ip/SKILL.md) ↗|Review translate patents for foreign filing ip with Patsnap.|Patsnap|Unspecified|
|[triz-functional-search](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/triz-functional-search/SKILL.md) ↗|Review triz functional search with Patsnap.|Patsnap|Unspecified|
|[triz-innovation-pro](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/engineering/triz-innovation-pro/SKILL.md) ↗|Review triz innovation pro with Patsnap.|Patsnap|Unspecified|
|[triz-solution-apps](third_party/patsnap/skills/engineering/triz-solution-apps/SKILL.md)|Review triz solution apps with Patsnap.|Patsnap|Apache-2.0|
|[triz-solution-apps-zhcn](third_party/patsnap/skills/engineering/triz-solution-apps-zhcn/SKILL.md)|Review triz solution apps with Patsnap.|Patsnap|Apache-2.0|
|[triz-solution-engine](third_party/patsnap/skills/engineering/triz-solution-engine/SKILL.md)|Review triz solution engine with Patsnap.|Patsnap|Apache-2.0|
|[triz-solution-engine-zhcn](third_party/patsnap/skills/engineering/triz-solution-engine-zhcn/SKILL.md)|Review triz solution engine with Patsnap.|Patsnap|Apache-2.0|
|[us-patent-claims-review](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/us-patent-claims-review/SKILL.md) ↗|Review us patent claims review with Patsnap.|Patsnap|Unspecified|
|[xiong-an-due-diligence](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/xiong-an-due-diligence/SKILL.md) ↗|Review xiong an due diligence with Patsnap.|Patsnap|Unspecified|
|[zhihuiya-patent-html-report](https://github.com/patsnap/skills/blob/0bef9513977c3c3dd9eac15535c3ac44ea50dece/open-platform/zhihuiya-patent-html-report/SKILL.md) ↗|Review zhihuiya patent html report with Patsnap.|Patsnap|Unspecified|

</details>

<details>
<summary><strong>Software engineering</strong> (72)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[agent-browser](third_party/InternScience/MolClaw/skills/LR_research/tools/agent-browser/SKILL.md)|Browse the web for any task — research topics, read articles, interact with web apps, fill forms, take screenshots, extract data, and test web pages.|MolClaw|MIT|
|[architecture](third_party/anthropics/knowledge-work-plugins/engineering/skills/architecture/SKILL.md)|Create or evaluate an architecture decision record (ADR).|Anthropic|Apache-2.0|
|[build-zoom-bot](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/build-zoom-bot/SKILL.md)|Build a Zoom meeting bot, recorder, or real-time media workflow.|Anthropic|MIT|
|[build-zoom-contact-center-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/SKILL.md)|Reference skill for Zoom Contact Center.|Anthropic|MIT|
|[build-zoom-meeting-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/build-zoom-meeting-app/SKILL.md)|Build or embed a Zoom meeting flow.|Anthropic|MIT|
|[build-zoom-meeting-sdk-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/SKILL.md)|Reference skill for Zoom Meeting SDK.|Anthropic|MIT|
|[build-zoom-phone-integration](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/phone/SKILL.md)|Reference skill for Zoom Phone.|Anthropic|MIT|
|[build-zoom-rest-api-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/rest-api/SKILL.md)|Reference skill for Zoom REST API.|Anthropic|MIT|
|[build-zoom-team-chat-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/team-chat/SKILL.md)|Reference skill for Zoom Team Chat.|Anthropic|MIT|
|[build-zoom-video-sdk-app](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/SKILL.md)|Reference skill for Zoom Video SDK.|Anthropic|MIT|
|[build-zoom-virtual-agent](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/SKILL.md)|Reference skill for Zoom Virtual Agent.|Anthropic|MIT|
|[choose-zoom-approach](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/choose-zoom-approach/SKILL.md)|Choose the right Zoom architecture for a use case.|Anthropic|MIT|
|[code-review](third_party/anthropics/knowledge-work-plugins/engineering/skills/code-review/SKILL.md)|Review code changes for security, performance, and correctness.|Anthropic|Apache-2.0|
|[contact-center/android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/android/SKILL.md)|Zoom Contact Center SDK for Android.|Anthropic|MIT|
|[contact-center/ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/ios/SKILL.md)|Zoom Contact Center SDK for iOS.|Anthropic|MIT|
|[contact-center/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/contact-center/web/SKILL.md)|Zoom Contact Center SDK for Web.|Anthropic|MIT|
|[cowork-plugin-customizer](third_party/anthropics/knowledge-work-plugins/cowork-plugin-management/skills/cowork-plugin-customizer/SKILL.md)|Customize a Claude Code plugin for a specific organization's tools and workflows.|Anthropic|Apache-2.0|
|[create-cowork-plugin](third_party/anthropics/knowledge-work-plugins/cowork-plugin-management/skills/create-cowork-plugin/SKILL.md)|Guide users through creating a new plugin from scratch in a cowork session.|Anthropic|Apache-2.0|
|[debug](third_party/anthropics/knowledge-work-plugins/engineering/skills/debug/SKILL.md)|Structured debugging session — reproduce, isolate, diagnose, and fix.|Anthropic|Apache-2.0|
|[debug-zoom](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/debug-zoom/SKILL.md)|Debug a broken Zoom integration by isolating the failure point and routing into the right Zoom references.|Anthropic|MIT|
|[debug-zoom-integration](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/debug-zoom-integration/SKILL.md)|Debug broken Zoom implementations quickly.|Anthropic|MIT|
|[deploy-checklist](third_party/anthropics/knowledge-work-plugins/engineering/skills/deploy-checklist/SKILL.md)|Pre-deployment verification checklist.|Anthropic|Apache-2.0|
|[design-mcp-workflow](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/design-mcp-workflow/SKILL.md)|Design a Zoom MCP workflow for Claude.|Anthropic|MIT|
|[documentation](third_party/anthropics/knowledge-work-plugins/engineering/skills/documentation/SKILL.md)|Write and maintain technical documentation.|Anthropic|Apache-2.0|
|[incident-response](third_party/anthropics/knowledge-work-plugins/engineering/skills/incident-response/SKILL.md)|Run an incident response workflow — triage, communicate, and write postmortem.|Anthropic|Apache-2.0|
|[meeting-sdk/linux](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/linux/SKILL.md)|Zoom Meeting SDK for Linux - C++ headless meeting bots with raw audio/video access, transcription, recording, and AI integration for server-side automation|Anthropic|MIT|
|[molclaw-file-transfer](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-file-transfer/SKILL.md)|Upload local files and download server artifacts.|MolClaw|MIT|
|[molclaw-scp-server](third_party/InternScience/MolClaw/skills/L1_tools/molclaw-scp-server/SKILL.md)|Use the configured MolClaw MCP tools through any MCP-compatible agent harness; direct Python SDK access is an optional fallback for standalone scripts.|MolClaw|MIT|
|[plan-zoom-integration](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/plan-zoom-integration/SKILL.md)|Turn a Zoom integration idea into an implementation plan with architecture, auth, and delivery milestones.|Anthropic|MIT|
|[plan-zoom-product](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/plan-zoom-product/SKILL.md)|Choose the right Zoom building surface for a use case and explain the tradeoffs clearly.|Anthropic|MIT|
|[probe-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/probe-sdk/SKILL.md)|Reference skill for Zoom Probe SDK.|Anthropic|MIT|
|[rivet-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/rivet-sdk/SKILL.md)|Reference skill for Zoom Rivet SDK.|Anthropic|MIT|
|[scribe](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/scribe/SKILL.md)|Reference skill for Zoom AI Services Scribe.|Anthropic|MIT|
|[setup-zoom-mcp](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/setup-zoom-mcp/SKILL.md)|Decide when Zoom MCP is the right fit and produce a safe setup plan for Claude.|Anthropic|MIT|
|[setup-zoom-oauth](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/setup-zoom-oauth/SKILL.md)|Implement Zoom authentication correctly.|Anthropic|MIT|
|[setup-zoom-webhooks](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/webhooks/SKILL.md)|Reference skill for Zoom webhooks.|Anthropic|MIT|
|[setup-zoom-websockets](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/websockets/SKILL.md)|Reference skill for Zoom WebSockets.|Anthropic|MIT|
|[standup](third_party/anthropics/knowledge-work-plugins/engineering/skills/standup/SKILL.md)|Generate a standup update from recent activity.|Anthropic|Apache-2.0|
|[start](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/start/SKILL.md)|Start here for any Zoom integration or app idea.|Anthropic / zoom-plugin|MIT|
|[system-design](third_party/anthropics/knowledge-work-plugins/engineering/skills/system-design/SKILL.md)|Design systems, services, and architectures.|Anthropic|Apache-2.0|
|[tech-debt](third_party/anthropics/knowledge-work-plugins/engineering/skills/tech-debt/SKILL.md)|Identify, categorize, and prioritize technical debt.|Anthropic|Apache-2.0|
|[testing-strategy](third_party/anthropics/knowledge-work-plugins/engineering/skills/testing-strategy/SKILL.md)|Design test strategies and test plans.|Anthropic|Apache-2.0|
|[ui-toolkit/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/ui-toolkit/SKILL.md)|Reference skill for Zoom Video SDK UI Toolkit.|Anthropic|MIT|
|[video-sdk/linux](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/linux/SKILL.md)|Zoom Video SDK for Linux - C++ headless bots, raw audio/video capture/injection, Qt/GTK integration, Docker support|Anthropic|MIT|
|[video-sdk/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/web/SKILL.md)|Zoom Video SDK for Web - JavaScript/TypeScript integration for browser-based video sessions, real-time communication, screen sharing, recording, and live transcription|Anthropic|MIT|
|[video-sdk/windows](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/windows/SKILL.md)|Zoom Video SDK for Windows - C++ integration for video sessions, raw audio/video capture, screen sharing, recording, and real-time communication|Anthropic|MIT|
|[virtual-agent/android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/android/SKILL.md)|Zoom Virtual Agent Android integration via WebView.|Anthropic|MIT|
|[virtual-agent/ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/ios/SKILL.md)|Zoom Virtual Agent iOS integration via WKWebView.|Anthropic|MIT|
|[virtual-agent/web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/virtual-agent/web/SKILL.md)|Zoom Virtual Agent SDK for web embeds.|Anthropic|MIT|
|[zoom-apps-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/zoom-apps-sdk/SKILL.md)|Reference skill for Zoom Apps SDK.|Anthropic|MIT|
|[zoom-cobrowse-sdk](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/cobrowse-sdk/SKILL.md)|Reference skill for Zoom Cobrowse SDK.|Anthropic|MIT|
|[zoom-general](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/general/SKILL.md)|Cross-product Zoom reference skill.|Anthropic|MIT|
|[zoom-mcp](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/zoom-mcp/SKILL.md)|Guidance for the bundled Zoom MCP connectors.|Anthropic|MIT|
|[zoom-mcp/whiteboard](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/zoom-mcp/whiteboard/SKILL.md)|Guidance for the bundled Zoom Whiteboard MCP connector.|Anthropic|MIT|
|[zoom-meeting-sdk-android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/android/SKILL.md)|Zoom Meeting SDK for Android native apps.|Anthropic|MIT|
|[zoom-meeting-sdk-electron](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/electron/SKILL.md)|Zoom Meeting SDK for Electron desktop applications.|Anthropic|MIT|
|[zoom-meeting-sdk-ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/ios/SKILL.md)|Zoom Meeting SDK for iOS native apps.|Anthropic|MIT|
|[zoom-meeting-sdk-macos](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/macos/SKILL.md)|Zoom Meeting SDK for macOS native apps.|Anthropic|MIT|
|[zoom-meeting-sdk-react-native](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/react-native/SKILL.md)|Zoom Meeting SDK for React Native.|Anthropic|MIT|
|[zoom-meeting-sdk-unreal](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/unreal/SKILL.md)|Zoom Meeting SDK for Unreal Engine wrapper integrations.|Anthropic|MIT|
|[zoom-meeting-sdk-web](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/web/SKILL.md)|Zoom Meeting SDK for Web - Embed Zoom meeting capabilities into web applications.|Anthropic|MIT|
|[zoom-meeting-sdk-web-client-view](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/web/client-view/SKILL.md)|Zoom Meeting SDK Web - Client View.|Anthropic|MIT|
|[zoom-meeting-sdk-web-component-view](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/web/component-view/SKILL.md)|Zoom Meeting SDK Web - Component View.|Anthropic|MIT|
|[zoom-meeting-sdk-windows](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/meeting-sdk/windows/SKILL.md)|Zoom Meeting SDK for Windows - Native C++ SDK for embedding Zoom meetings into Windows desktop applications.|Anthropic|MIT|
|[zoom-oauth](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/oauth/SKILL.md)|Reference skill for Zoom authentication.|Anthropic|MIT|
|[zoom-rtms](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/rtms/SKILL.md)|Reference skill for Zoom RTMS.|Anthropic|MIT|
|[zoom-video-sdk-android](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/android/SKILL.md)|Zoom Video SDK for Android native apps.|Anthropic|MIT|
|[zoom-video-sdk-flutter](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/flutter/SKILL.md)|Zoom Video SDK for Flutter.|Anthropic|MIT|
|[zoom-video-sdk-ios](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/ios/SKILL.md)|Zoom Video SDK for iOS native apps.|Anthropic|MIT|
|[zoom-video-sdk-macos](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/macos/SKILL.md)|Zoom Video SDK for macOS native desktop apps.|Anthropic|MIT|
|[zoom-video-sdk-react-native](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/react-native/SKILL.md)|Zoom Video SDK for React Native.|Anthropic|MIT|
|[zoom-video-sdk-unity](third_party/anthropics/knowledge-work-plugins/partner-built/zoom-plugin/skills/video-sdk/unity/SKILL.md)|Zoom Video SDK for Unity wrapper integrations.|Anthropic|MIT|

</details>

<details>
<summary><strong>Office &amp; media</strong> (26)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[accessibility-review](third_party/anthropics/knowledge-work-plugins/design/skills/accessibility-review/SKILL.md)|Run a WCAG 2.1 AA accessibility audit on a design or page.|Anthropic|Apache-2.0|
|[design-critique](third_party/anthropics/knowledge-work-plugins/design/skills/design-critique/SKILL.md)|Get structured design feedback on usability, hierarchy, and consistency.|Anthropic|Apache-2.0|
|[design-handoff](third_party/anthropics/knowledge-work-plugins/design/skills/design-handoff/SKILL.md)|Generate developer handoff specs from a design.|Anthropic|Apache-2.0|
|[design-system](third_party/anthropics/knowledge-work-plugins/design/skills/design-system/SKILL.md)|Audit, document, or extend your design system.|Anthropic|Apache-2.0|
|[digest](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/digest/SKILL.md)|Generate a daily or weekly digest of activity across all connected sources.|Anthropic|Apache-2.0|
|[docx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/docx/SKILL.md) ↗|Read and edit Word documents.|K-Dense · VenusFactory2|Proprietary|
|[generate-image](third_party/K-Dense-AI/scientific-agent-skills/skills/generate-image/SKILL.md)|Generates or edits images with AI models through the OpenRouter Image API (Gemini, Seedream, Recraft, GPT-Image, Riverflow).|K-Dense AI|MIT|
|[knowledge-synthesis](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/knowledge-synthesis/SKILL.md)|Combines search results from multiple sources into coherent, deduplicated answers with source attribution.|Anthropic|Apache-2.0|
|[liteparse](third_party/K-Dense-AI/scientific-agent-skills/skills/liteparse/SKILL.md)|Local document and PDF parsing that returns spatial text with bounding boxes.|K-Dense AI|Apache-2.0|
|[markdown-mermaid-writing](third_party/K-Dense-AI/scientific-agent-skills/skills/markdown-mermaid-writing/SKILL.md)|Writes scientific Markdown documentation and Mermaid diagrams for workflows, relationships, timelines, and schemas.|K-Dense AI|Apache-2.0|
|[markitdown](third_party/K-Dense-AI/scientific-agent-skills/skills/markitdown/SKILL.md)|Converts heterogeneous documents and selected URIs to Markdown with Microsoft MarkItDown for text analysis, search, and LLM/RAG ingestion.|K-Dense AI|MIT|
|[memory-management](third_party/anthropics/knowledge-work-plugins/productivity/skills/memory-management/SKILL.md)|Two-tier memory system that makes Claude a true workplace collaborator.|Anthropic|Apache-2.0|
|[open-notebook](third_party/K-Dense-AI/scientific-agent-skills/skills/open-notebook/SKILL.md)|Organizes research with the self-hosted Open Notebook alternative to NotebookLM.|K-Dense AI|MIT|
|[pdf](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/pdf/SKILL.md) ↗|Read and process PDF documents.|K-Dense · VenusFactory2|Proprietary|
|[pptx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/pptx/SKILL.md) ↗|Prepare and edit presentations.|K-Dense · VenusFactory2|Proprietary|
|[research-synthesis](third_party/anthropics/knowledge-work-plugins/design/skills/research-synthesis/SKILL.md)|Synthesize user research into themes, insights, and recommendations.|Anthropic|Apache-2.0|
|[search](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/search/SKILL.md)|Search across all connected sources in one query.|Anthropic|Apache-2.0|
|[search-strategy](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/search-strategy/SKILL.md)|Query decomposition and multi-source search orchestration.|Anthropic|Apache-2.0|
|[source-management](third_party/anthropics/knowledge-work-plugins/enterprise-search/skills/source-management/SKILL.md)|Manages connected MCP sources for enterprise search.|Anthropic|Apache-2.0|
|[start](third_party/anthropics/knowledge-work-plugins/productivity/skills/start/SKILL.md)|Initialize the productivity system and open the dashboard.|Anthropic / productivity|Apache-2.0|
|[task-management](third_party/anthropics/knowledge-work-plugins/productivity/skills/task-management/SKILL.md)|Simple task management using a shared TASKS.md file.|Anthropic|Apache-2.0|
|[update](third_party/anthropics/knowledge-work-plugins/productivity/skills/update/SKILL.md)|Sync tasks and refresh memory from your current activity.|Anthropic|Apache-2.0|
|[user-research](third_party/anthropics/knowledge-work-plugins/design/skills/user-research/SKILL.md)|Plan, conduct, and synthesize user research.|Anthropic|Apache-2.0|
|[ux-copy](third_party/anthropics/knowledge-work-plugins/design/skills/ux-copy/SKILL.md)|Write or review UX copy — microcopy, error messages, empty states, CTAs.|Anthropic|Apache-2.0|
|[view-pdf](third_party/anthropics/knowledge-work-plugins/pdf-viewer/skills/view-pdf/SKILL.md)|Interactive PDF viewer.|Anthropic|Apache-2.0|
|[xlsx](https://github.com/K-Dense-AI/scientific-agent-skills/blob/e7ac42510774624f327003c95b6650e2883bc01d/skills/xlsx/SKILL.md) ↗|Read and edit spreadsheets.|K-Dense · VenusFactory2|Proprietary|

</details>

<details>
<summary><strong>Business operations</strong> (156)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[account-context](third_party/anthropics/knowledge-work-plugins/sales/skills/account-context/SKILL.md)|360-degree view of an account - CRM data, recent email threads, docs, transcripts, and internal chat chatter, synthesized into one brief.|Anthropic|Apache-2.0|
|[account-plan](third_party/anthropics/knowledge-work-plugins/sales/skills/account-plan/SKILL.md)|Build or refresh a strategic account plan - current state, goals, stakeholder coverage, opportunity map, risks, and the action plan - written to a doc and key fields synced to the CRM.|Anthropic|Apache-2.0|
|[account-research](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/account-research/SKILL.md)|Research a company using Common Room data, including companies not yet in your workspace.|Anthropic / common-room|Apache-2.0|
|[account-research](third_party/anthropics/knowledge-work-plugins/sales/skills/account-research/SKILL.md)|Research a target company and optionally a specific contact - company overview, recent news, likely priorities, and fit against your ICP.|Anthropic / sales|Apache-2.0|
|[account-tiering](third_party/anthropics/knowledge-work-plugins/sales/skills/account-tiering/SKILL.md)|Score and tier a list of accounts (or your full book) against ICP fit and engagement signals to prioritize where to spend time.|Anthropic|Apache-2.0|
|[ad-manager](third_party/anthropics/knowledge-work-plugins/small-business/skills/ad-manager/SKILL.md)|The ads consultant that becomes an ads agent.|Anthropic|Apache-2.0|
|[ap-processor](third_party/anthropics/knowledge-work-plugins/small-business/skills/ap-processor/SKILL.md)|Works the bill pile end to end: reads bills and vendor statements out of the AP inbox or from uploaded PDFs and phone photos, pulls out vendor, amount, due date, and line detail, codes each one to the right account and job.|Anthropic|Apache-2.0|
|[audit-support](third_party/anthropics/knowledge-work-plugins/finance/skills/audit-support/SKILL.md)|Support SOX 404 compliance with control testing methodology, sample selection, and documentation standards.|Anthropic|Apache-2.0|
|[brand-review](third_party/anthropics/knowledge-work-plugins/marketing/skills/brand-review/SKILL.md)|Review content against your brand voice, style guide, and messaging pillars, flagging deviations by severity with specific before/after fixes.|Anthropic|Apache-2.0|
|[brand-style](third_party/anthropics/knowledge-work-plugins/small-business/skills/brand-style/SKILL.md)|Sets and updates the owner's brand look and output preferences, which every page and document the plugin produces then follows automatically.|Anthropic|Apache-2.0|
|[brand-voice-enforcement](third_party/anthropics/knowledge-work-plugins/partner-built/brand-voice/skills/brand-voice-enforcement/SKILL.md)|This skill applies brand guidelines to content creation.|Anthropic|MIT|
|[brief](third_party/anthropics/knowledge-work-plugins/legal/skills/brief/SKILL.md)|Generate contextual briefings for legal work — daily summary, topic research, or incident response.|Anthropic|Apache-2.0|
|[build-agent](third_party/anthropics/knowledge-work-plugins/small-business/skills/build-agent/SKILL.md)|Turns a task the owner keeps doing by hand into a named, reusable skill they can trigger by name or put on a schedule.|Anthropic|Apache-2.0|
|[build-connector](third_party/anthropics/knowledge-work-plugins/small-business/skills/build-connector/SKILL.md)|Gets Claude talking to a tool nobody built an official connector for.|Anthropic|Apache-2.0|
|[business-pulse](third_party/anthropics/knowledge-work-plugins/small-business/skills/business-pulse/SKILL.md)|Produces a one-page cross-functional business snapshot for SMB owners, cash position (the ledger: MYOB, NetSuite, QuickBooks, Xero, or Zoho Books), sales trend (PayPal/Square/Stripe), pipeline movement (HubSpot).|Anthropic|Apache-2.0|
|[call-list](third_party/anthropics/knowledge-work-plugins/small-business/skills/call-list/SKILL.md)|Builds today's call list.|Anthropic|Apache-2.0|
|[call-prep](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/call-prep/SKILL.md)|Prepare for a customer or prospect call using Common Room signals, and log what came out of it afterwards.|Anthropic / common-room|Apache-2.0|
|[call-prep](third_party/anthropics/knowledge-work-plugins/sales/skills/call-prep/SKILL.md)|Pre-call brief for an upcoming meeting - attendees, account history, prior call context from transcripts, open opportunity status, and suggested discovery questions.|Anthropic / sales|Apache-2.0|
|[call-summary](third_party/anthropics/knowledge-work-plugins/sales/skills/call-summary/SKILL.md)|Turn a call transcript or call notes into a customer follow-up email draft, an internal chat summary, and proposed CRM updates.|Anthropic|Apache-2.0|
|[campaign-plan](third_party/anthropics/knowledge-work-plugins/marketing/skills/campaign-plan/SKILL.md)|Generate a full campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics.|Anthropic|Apache-2.0|
|[canva-creator](third_party/anthropics/knowledge-work-plugins/small-business/skills/canva-creator/SKILL.md)|Takes an approved content brief and executes a campaign end-to-end: builds the posting calendar, generates Canva designs for social posts, drafts caption and email copy, and stages social sends in HubSpot.|Anthropic|Apache-2.0|
|[capacity-plan](third_party/anthropics/knowledge-work-plugins/operations/skills/capacity-plan/SKILL.md)|Plan resource capacity — workload analysis and utilization forecasting.|Anthropic|Apache-2.0|
|[cash-flow-snapshot](third_party/anthropics/knowledge-work-plugins/small-business/skills/cash-flow-snapshot/SKILL.md)|Reads AR/AP, historical cash timing, and known fixed costs from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) or from PayPal, Square, or Stripe, or a CSV upload.|Anthropic|Apache-2.0|
|[change-request](third_party/anthropics/knowledge-work-plugins/operations/skills/change-request/SKILL.md)|Create a change management request with impact analysis and rollback plan.|Anthropic|Apache-2.0|
|[close-management](third_party/anthropics/knowledge-work-plugins/finance/skills/close-management/SKILL.md)|Manage the month-end close process with task sequencing, dependencies, and status tracking.|Anthropic|Apache-2.0|
|[close-month](third_party/anthropics/knowledge-work-plugins/small-business/skills/close-month/SKILL.md)|Closes the books and turns them into a decision as a three-link chain, month-end-prep reconciles the ledger against every connected payment processor and writes the P&amp;L narrative.|Anthropic|Apache-2.0|
|[close-plan](third_party/anthropics/knowledge-work-plugins/sales/skills/close-plan/SKILL.md)|Build the business case and mutual action plan for a deal - the why-buy/why-now story, the ROI framing, and the dated step-by-step path to signature shared with the customer.|Anthropic|Apache-2.0|
|[comp-analysis](third_party/anthropics/knowledge-work-plugins/human-resources/skills/comp-analysis/SKILL.md)|Analyze compensation — benchmarking, band placement, and equity modeling.|Anthropic|Apache-2.0|
|[competitive-brief](third_party/anthropics/knowledge-work-plugins/marketing/skills/competitive-brief/SKILL.md)|Research competitors and generate a positioning and messaging comparison with content gaps, opportunities, and threats.|Anthropic / marketing|Apache-2.0|
|[competitive-brief](third_party/anthropics/knowledge-work-plugins/product-management/skills/competitive-brief/SKILL.md)|Create a competitive analysis brief for one or more competitors or a feature area.|Anthropic / product-management|Apache-2.0|
|[competitive-intelligence](third_party/anthropics/knowledge-work-plugins/sales/skills/competitive-intelligence/SKILL.md)|Competitive analysis two ways - the in-deal play against a named competitor, and win/loss patterns, competitor mentions, and battlecards across the book.|Anthropic|Apache-2.0|
|[compliance-check](third_party/anthropics/knowledge-work-plugins/legal/skills/compliance-check/SKILL.md)|Run a compliance check on a proposed action, product feature, or business initiative, surfacing applicable regulations, required approvals, and risk areas.|Anthropic|Apache-2.0|
|[compliance-tracking](third_party/anthropics/knowledge-work-plugins/operations/skills/compliance-tracking/SKILL.md)|Track compliance requirements and audit readiness.|Anthropic|Apache-2.0|
|[compose-outreach](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/compose-outreach/SKILL.md)|Generate personalized outreach messages using Common Room signals, and enroll the contact in a sequence when the seller wants to send.|Anthropic|Apache-2.0|
|[contact-actions](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/contact-actions/SKILL.md)|Act on a set of contacts, named contacts, a segment, a filter, or everyone showing a signal: build and clean the audience, preview it, then enroll them in a sequence or Salesforce campaign, add them to a call list.|Anthropic|Apache-2.0|
|[contact-research](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/contact-research/SKILL.md)|Research a specific person using Common Room data, including people not yet in your workspace.|Anthropic|Apache-2.0|
|[content-creation](third_party/anthropics/knowledge-work-plugins/marketing/skills/content-creation/SKILL.md)|Draft marketing content across channels — blog posts, social media, email newsletters, landing pages, press releases, and case studies.|Anthropic|Apache-2.0|
|[content-strategy](third_party/anthropics/knowledge-work-plugins/small-business/skills/content-strategy/SKILL.md)|Analyzes sales data from PayPal and QuickBooks to find top performers and slow movers, layers in seasonality, and produces a prioritized 30-day content brief: what to push, what offers to run, what to hold.|Anthropic|Apache-2.0|
|[contract-review](third_party/anthropics/knowledge-work-plugins/small-business/skills/contract-review/SKILL.md)|Lightweight NDA, MSA, and vendor contract review for SMBs without legal on staff.|Anthropic|Apache-2.0|
|[create-an-asset](third_party/anthropics/knowledge-work-plugins/sales/skills/create-an-asset/SKILL.md)|Build a customer deck, one-pager or leave-behind from your account data, call notes and approved materials, with no made-up numbers.|Anthropic|Apache-2.0|
|[crm-autopilot](third_party/anthropics/knowledge-work-plugins/small-business/skills/crm-autopilot/SKILL.md)|Keeps the CRM current without the owner ever opening it.|Anthropic|Apache-2.0|
|[crm-hygiene-check](third_party/anthropics/knowledge-work-plugins/sales/skills/crm-hygiene-check/SKILL.md)|Read-only audit of your CRM opportunities for missing fields, stale dates, and stage mismatches - outputs a fix checklist to apply by hand or through update-opportunity.|Anthropic|Apache-2.0|
|[customer-escalation](third_party/anthropics/knowledge-work-plugins/customer-support/skills/customer-escalation/SKILL.md)|Package an escalation for engineering, product, or leadership with full context.|Anthropic|Apache-2.0|
|[customer-health](third_party/anthropics/knowledge-work-plugins/sales/skills/customer-health/SKILL.md)|Health check on a customer account and QBR-ready prep - relationship strength, engagement trend, risk signals, value delivered, and the agenda that makes the review worth their time.|Anthropic|Apache-2.0|
|[customer-research](third_party/anthropics/knowledge-work-plugins/customer-support/skills/customer-research/SKILL.md)|Multi-source research on a customer question or topic with source attribution.|Anthropic|Apache-2.0|
|[customer-voice](third_party/anthropics/knowledge-work-plugins/sales/skills/customer-voice/SKILL.md)|Surface what customers are actually saying - direct attributed quotes on a topic across call transcripts and email, across your accounts.|Anthropic|Apache-2.0|
|[daily-briefing](third_party/anthropics/knowledge-work-plugins/sales/skills/daily-briefing/SKILL.md)|Morning rundown - today's meetings with account context, opps closing soon with stale flags, waiting customer emails, and the day's top actions.|Anthropic|Apache-2.0|
|[deal-advance-gap](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-advance-gap/SKILL.md)|Forward-looking gap check on one opportunity - exactly what is missing to advance it to the next stage and to close, with who does what by when.|Anthropic|Apache-2.0|
|[deal-review](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-review/SKILL.md)|Deep-dive on a single opportunity - signal-adjusted health score, risks, gaps in qualification, and recommended next actions.|Anthropic|Apache-2.0|
|[deal-signals](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-signals/SKILL.md)|Proactive watch over your book - deals gone quiet, close dates slipping into view, champion changes, renewal windows opening, competitor mentions - surfaced as a short alert digest you can act on.|Anthropic|Apache-2.0|
|[deal-slip-scenario](third_party/anthropics/knowledge-work-plugins/sales/skills/deal-slip-scenario/SKILL.md)|Model what happens to your number if a deal slips, shrinks, or dies - quota impact, coverage ratio change, and the substitute pipeline needed to stay on plan.|Anthropic|Apache-2.0|
|[discover-brand](third_party/anthropics/knowledge-work-plugins/partner-built/brand-voice/skills/discover-brand/SKILL.md)|This skill orchestrates autonomous discovery of brand materials across enterprise platforms (Notion, Confluence, Google Drive, Box, SharePoint, Figma, Gong, Granola, Slack).|Anthropic|MIT|
|[draft-content](third_party/anthropics/knowledge-work-plugins/marketing/skills/draft-content/SKILL.md)|Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies with channel-specific formatting and SEO recommendations.|Anthropic|Apache-2.0|
|[draft-offer](third_party/anthropics/knowledge-work-plugins/human-resources/skills/draft-offer/SKILL.md)|Draft an offer letter with comp details and terms.|Anthropic|Apache-2.0|
|[draft-outreach](third_party/anthropics/knowledge-work-plugins/sales/skills/draft-outreach/SKILL.md)|Draft a personalized outreach email or multi-touch sequence to a prospect, create it as an email draft for review, and add the contact to a sequence in your sales engagement tool when asked.|Anthropic|Apache-2.0|
|[draft-response](third_party/anthropics/knowledge-work-plugins/customer-support/skills/draft-response/SKILL.md)|Draft a professional customer-facing response tailored to the situation and relationship.|Anthropic|Apache-2.0|
|[email-sequence](third_party/anthropics/knowledge-work-plugins/marketing/skills/email-sequence/SKILL.md)|Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions, and performance benchmarks.|Anthropic|Apache-2.0|
|[end-of-day](third_party/anthropics/knowledge-work-plugins/sales/skills/end-of-day/SKILL.md)|The closing beat of the day - every call processed or explicitly skipped, the CRM brought current, commitments captured, and tomorrow's top three teed up.|Anthropic|Apache-2.0|
|[enrich-lead](third_party/anthropics/knowledge-work-plugins/partner-built/apollo/skills/enrich-lead/SKILL.md)|Instant lead enrichment.|Anthropic|MIT|
|[expansion-whitespace](third_party/anthropics/knowledge-work-plugins/sales/skills/expansion-whitespace/SKILL.md)|Find the expansion whitespace in an account or a book - what they own vs. what they could own, the evidence for each play, and the open opps to create.|Anthropic|Apache-2.0|
|[financial-statements](third_party/anthropics/knowledge-work-plugins/finance/skills/financial-statements/SKILL.md)|Generate financial statements (income statement, balance sheet, cash flow) with period-over-period comparison and variance analysis.|Anthropic|Apache-2.0|
|[forecast](third_party/anthropics/knowledge-work-plugins/sales/skills/forecast/SKILL.md)|Generate the commit / best-case / pipeline narrative for a forecast call or a 1:1 with your manager - what's closing, what's at risk, what changed since last time.|Anthropic|Apache-2.0|
|[grant-rfp-writer](third_party/anthropics/knowledge-work-plugins/small-business/skills/grant-rfp-writer/SKILL.md)|Finds grant and solicitation opportunities the organization actually qualifies for, runs a hard go/no-go before anyone starts writing, drafts the application or response from past submissions and real program data.|Anthropic|Apache-2.0|
|[grow-pipeline](third_party/anthropics/knowledge-work-plugins/small-business/skills/grow-pipeline/SKILL.md)|Fills the funnel end to end without the owner babysitting it, reads the market and the competition for context, builds a ranked list of named prospects with a reason attached to each.|Anthropic|Apache-2.0|
|[growth-pulse](third_party/anthropics/knowledge-work-plugins/small-business/skills/growth-pulse/SKILL.md)|Answers one question for an SMB owner — is the growth engine actually working?|Anthropic|Apache-2.0|
|[guideline-generation](third_party/anthropics/knowledge-work-plugins/partner-built/brand-voice/skills/guideline-generation/SKILL.md)|This skill generates, creates, or builds brand voice guidelines from source materials.|Anthropic|MIT|
|[handle-objection](third_party/anthropics/knowledge-work-plugins/sales/skills/handle-objection/SKILL.md)|Work through a live objection or competitive threat - what's really being said, the response that has worked before, and the proof points to use, grounded in your own win/loss history and customer quotes.|Anthropic|Apache-2.0|
|[hiring-screener](third_party/anthropics/knowledge-work-plugins/small-business/skills/hiring-screener/SKILL.md)|Takes a pile of applications and turns it into a ranked shortlist, scored only against the job's stated rubric, with drafted replies to every candidate, scheduled interviews, and an onboarding checklist for whoever gets hired.|Anthropic|Apache-2.0|
|[inbox-manager](third_party/anthropics/knowledge-work-plugins/small-business/skills/inbox-manager/SKILL.md)|Turns a full inbox into a short, ranked list of what actually needs the owner.|Anthropic|Apache-2.0|
|[inbox-sweep](third_party/anthropics/knowledge-work-plugins/sales/skills/inbox-sweep/SKILL.md)|Batch-process unread customer emails - classify, prioritize, and draft replies.|Anthropic|Apache-2.0|
|[interview-prep](third_party/anthropics/knowledge-work-plugins/human-resources/skills/interview-prep/SKILL.md)|Create structured interview plans with competency-based questions and scorecards.|Anthropic|Apache-2.0|
|[inventory-planner](third_party/anthropics/knowledge-work-plugins/small-business/skills/inventory-planner/SKILL.md)|Works out what to reorder and when, from what is actually selling: pulls sales history and stock on hand from Shopify, Square, NetSuite, or an uploaded CSV, computes 7-day and 28-day sales velocity per item.|Anthropic|Apache-2.0|
|[invoice-chase](third_party/anthropics/knowledge-work-plugins/small-business/skills/invoice-chase/SKILL.md)|Drafts overdue-invoice reminder emails from the ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) plus PayPal, Stripe, and Airwallex data, matched to each customer's payment history and tone (gentle for good customers, firm for repeat late payers).|Anthropic|Apache-2.0|
|[job-post-builder](third_party/anthropics/knowledge-work-plugins/small-business/skills/job-post-builder/SKILL.md)|Builds end-to-end hiring packets — job post, structured interview guide with scoring rubric, and offer letter template — from a hiring brief.|Anthropic|Apache-2.0|
|[journal-entry](third_party/anthropics/knowledge-work-plugins/finance/skills/journal-entry/SKILL.md)|Prepare journal entries with proper debits, credits, and supporting detail.|Anthropic|Apache-2.0|
|[journal-entry-prep](third_party/anthropics/knowledge-work-plugins/finance/skills/journal-entry-prep/SKILL.md)|Prepare journal entries with proper debits, credits, and supporting documentation for month-end close.|Anthropic|Apache-2.0|
|[kb-article](third_party/anthropics/knowledge-work-plugins/customer-support/skills/kb-article/SKILL.md)|Draft a knowledge base article from a resolved issue or common question.|Anthropic|Apache-2.0|
|[lead-finder](third_party/anthropics/knowledge-work-plugins/small-business/skills/lead-finder/SKILL.md)|Builds a ranked list of prospects worth contacting.|Anthropic|Apache-2.0|
|[lead-triage](third_party/anthropics/knowledge-work-plugins/sales/skills/lead-triage/SKILL.md)|Score and route an inbound lead, or rank a backlog of leads, against your ICP and qualification framework, then recommend a priority and next action.|Anthropic / sales|Apache-2.0|
|[lead-triage](third_party/anthropics/knowledge-work-plugins/small-business/skills/lead-triage/SKILL.md)|Scores inbound HubSpot leads by engagement signals, company fit, and urgency markers, ranks the ones worth a call today with talking points, drafts the follow-ups, and proposes calendar times for the owner to book.|Anthropic / small-business|Apache-2.0|
|[legal-response](third_party/anthropics/knowledge-work-plugins/legal/skills/legal-response/SKILL.md)|Generate a response to a common legal inquiry using configured templates, with built-in escalation checks for situations that shouldn't use a templated reply.|Anthropic|Apache-2.0|
|[legal-risk-assessment](third_party/anthropics/knowledge-work-plugins/legal/skills/legal-risk-assessment/SKILL.md)|Assess and classify legal risks using a severity-by-likelihood framework with escalation criteria.|Anthropic|Apache-2.0|
|[log-activity](third_party/anthropics/knowledge-work-plugins/sales/skills/log-activity/SKILL.md)|Log a call, meeting, or email exchange to the CRM after the fact as a completed activity on the right account, opportunity, and contact - drafted from your description or a transcript, shown with its sources and saved when you ask.|Anthropic|Apache-2.0|
|[manager-report](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/manager-report/SKILL.md)|Help a sales manager see how their team uses Common Room, a weekly or monthly team snapshot, 1:1 prep for one rep, coaching flags (inactive, researching but not sending, task backlog), which plays the team worked, and trends.|Anthropic|Apache-2.0|
|[market-research-reports](third_party/K-Dense-AI/scientific-agent-skills/skills/market-research-reports/SKILL.md)|Builds evidence-traceable market research reports and assumption-driven market sizing or forecast scenarios.|K-Dense AI|MIT|
|[marketing-monday](third_party/anthropics/knowledge-work-plugins/small-business/skills/marketing-monday/SKILL.md)|Delivers the weekly growth briefing as one merged read — whether the growth engine is working, what customers are saying in public and private, what competitors actually changed, and the three growth actions worth taking this week.|Anthropic|Apache-2.0|
|[meeting-briefing](third_party/anthropics/knowledge-work-plugins/legal/skills/meeting-briefing/SKILL.md)|Prepare structured briefings for meetings with legal relevance and track resulting action items.|Anthropic|Apache-2.0|
|[metrics-review](third_party/anthropics/knowledge-work-plugins/product-management/skills/metrics-review/SKILL.md)|Review and analyze product metrics with trend analysis and actionable insights.|Anthropic|Apache-2.0|
|[monday-brief](third_party/anthropics/knowledge-work-plugins/small-business/skills/monday-brief/SKILL.md)|Runs the owner's Monday morning briefing as a two-link chain, business-pulse for the cross-connector snapshot of cash, sales, and pipeline, and report-builder for any saved KPI reports the owner has already defined.|Anthropic|Apache-2.0|
|[month-end-prep](third_party/anthropics/knowledge-work-plugins/small-business/skills/month-end-prep/SKILL.md)|Reconciles the accounting ledger (MYOB, NetSuite, QuickBooks, Xero, or Zoho Books) against PayPal, Shopify, Square, and Stripe settlements, flags transactions that need attention, suspicious duplicates, and missing receipts.|Anthropic|Apache-2.0|
|[onboarding](third_party/anthropics/knowledge-work-plugins/human-resources/skills/onboarding/SKILL.md)|Generate an onboarding checklist and first-week plan for a new hire.|Anthropic|Apache-2.0|
|[org-planning](third_party/anthropics/knowledge-work-plugins/human-resources/skills/org-planning/SKILL.md)|Headcount planning, org design, and team structure optimization.|Anthropic|Apache-2.0|
|[outreach-composer](third_party/anthropics/knowledge-work-plugins/small-business/skills/outreach-composer/SKILL.md)|Writes prospect outreach and follow-up sequences that sound like the owner wrote them, not like an AI did.|Anthropic|Apache-2.0|
|[pay-the-bills](third_party/anthropics/knowledge-work-plugins/small-business/skills/pay-the-bills/SKILL.md)|Works the bill pile from the AP inbox all the way to a staged payment run — reads and codes every bill, then checks the cash position before a dollar is committed, then stages the run for one-click approval and keeps the books tidy for close.|Anthropic|Apache-2.0|
|[payroll-prep](third_party/anthropics/knowledge-work-plugins/small-business/skills/payroll-prep/SKILL.md)|Gets payroll ready to run without anyone getting shorted: pulls timesheets from Gusto, QuickBooks Payroll, or an uploaded spreadsheet, totals regular, overtime, and PTO hours by person, flags every anomaly it finds, missed punches.|Anthropic|Apache-2.0|
|[people-report](third_party/anthropics/knowledge-work-plugins/human-resources/skills/people-report/SKILL.md)|Generate headcount, attrition, diversity, or org health reports.|Anthropic|Apache-2.0|
|[performance-report](third_party/anthropics/knowledge-work-plugins/marketing/skills/performance-report/SKILL.md)|Build a marketing performance report with key metrics, trend analysis, wins and misses, and prioritized optimization recommendations.|Anthropic|Apache-2.0|
|[performance-review](third_party/anthropics/knowledge-work-plugins/human-resources/skills/performance-review/SKILL.md)|Structure a performance review with self-assessment, manager template, and calibration prep.|Anthropic|Apache-2.0|
|[pipeline-review](third_party/anthropics/knowledge-work-plugins/sales/skills/pipeline-review/SKILL.md)|Stage-by-stage pipeline health check - coverage, aging, conversion, and at-risk deals - from CRM opportunity data.|Anthropic|Apache-2.0|
|[plan-payroll](third_party/anthropics/knowledge-work-plugins/small-business/skills/plan-payroll/SKILL.md)|Runs the payroll-confidence chain end to end, forecasts cash across the payroll window with cash-flow-snapshot, ranks and drafts overdue-invoice reminders with invoice-chase to close any gap, then assembles timesheets.|Anthropic|Apache-2.0|
|[policy-lookup](third_party/anthropics/knowledge-work-plugins/human-resources/skills/policy-lookup/SKILL.md)|Find and explain company policies in plain language.|Anthropic|Apache-2.0|
|[process-doc](third_party/anthropics/knowledge-work-plugins/operations/skills/process-doc/SKILL.md)|Document a business process — flowcharts, RACI, and SOPs.|Anthropic|Apache-2.0|
|[process-optimization](third_party/anthropics/knowledge-work-plugins/operations/skills/process-optimization/SKILL.md)|Analyze and improve business processes.|Anthropic|Apache-2.0|
|[product-brainstorming](third_party/anthropics/knowledge-work-plugins/product-management/skills/product-brainstorming/SKILL.md)|Brainstorm product ideas, explore problem spaces, and challenge assumptions as a thinking partner.|Anthropic|Apache-2.0|
|[proposal-builder](third_party/anthropics/knowledge-work-plugins/small-business/skills/proposal-builder/SKILL.md)|Turns whatever came out of a discovery conversation, a call transcript, a voice memo, jobsite photos, an RFP document, a set of drawings, or scrappy notes, into a branded, costed proposal, estimate.|Anthropic|Apache-2.0|
|[prospect](third_party/anthropics/knowledge-work-plugins/partner-built/apollo/skills/prospect/SKILL.md)|Full ICP-to-leads pipeline.|Anthropic / apollo|MIT|
|[prospect](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/prospect/SKILL.md)|Build targeted account or contact lists using Common Room's Prospector, and save the ones that fit to Common Room and a segment.|Anthropic / common-room|Apache-2.0|
|[reactivate](third_party/anthropics/knowledge-work-plugins/small-business/skills/reactivate/SKILL.md)|Wins back customers who have quietly stopped buying, finds the ones whose gap has stretched past their own normal rhythm or who are showing churn signals, ranks them by what the relationship was worth.|Anthropic|Apache-2.0|
|[reconciliation](third_party/anthropics/knowledge-work-plugins/finance/skills/reconciliation/SKILL.md)|Reconcile accounts by comparing GL balances to subledgers, bank statements, or third-party data.|Anthropic|Apache-2.0|
|[recruiting-pipeline](third_party/anthropics/knowledge-work-plugins/human-resources/skills/recruiting-pipeline/SKILL.md)|Track and manage recruiting pipeline stages.|Anthropic|Apache-2.0|
|[renewal-radar](third_party/anthropics/knowledge-work-plugins/sales/skills/renewal-radar/SKILL.md)|Upcoming renewals with timing, risk, and uplift potential - and the renewal opportunity records to keep them honest.|Anthropic|Apache-2.0|
|[rep-context](third_party/anthropics/knowledge-work-plugins/sales/skills/rep-context/SKILL.md)|Leader's prep on a single rep before a 1:1 - their pipeline, recent activity, what they've been working on per chat and calendar, and where they might need help.|Anthropic|Apache-2.0|
|[report-builder](third_party/anthropics/knowledge-work-plugins/small-business/skills/report-builder/SKILL.md)|Turns a plain-English description of a recurring report into a real, repeatable report, defines the metrics, pulls them from whatever data sources are connected, delivers a chat summary plus an XLSX workbook.|Anthropic|Apache-2.0|
|[report-pack](third_party/anthropics/knowledge-work-plugins/small-business/skills/report-pack/SKILL.md)|Delivers the owner's custom recurring report pack on a set cadence — runs the saved report definition from report-builder, wraps it in a business-pulse snapshot so the numbers have context, and hands over one chat summary plus the workbook.|Anthropic|Apache-2.0|
|[restock](third_party/anthropics/knowledge-work-plugins/small-business/skills/restock/SKILL.md)|Turns what is actually selling into a reorder decision and gets it all the way into the books, computes sales velocity and conservative stockout dates per item, sizes the reorder, drafts the purchase order and the vendor email.|Anthropic|Apache-2.0|
|[review-contract](third_party/anthropics/knowledge-work-plugins/legal/skills/review-contract/SKILL.md)|Review a contract against your organization's negotiation playbook — flag deviations, generate redlines, provide business impact analysis.|Anthropic|Apache-2.0|
|[review-reputation](third_party/anthropics/knowledge-work-plugins/small-business/skills/review-reputation/SKILL.md)|Watches what customers are saying in public and in private, then does something about it.|Anthropic|Apache-2.0|
|[risk-assessment](third_party/anthropics/knowledge-work-plugins/operations/skills/risk-assessment/SKILL.md)|Identify, assess, and mitigate operational risks.|Anthropic|Apache-2.0|
|[roadmap-update](third_party/anthropics/knowledge-work-plugins/product-management/skills/roadmap-update/SKILL.md)|Update, create, or reprioritize your product roadmap.|Anthropic|Apache-2.0|
|[roi-attribution](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/roi-attribution/SKILL.md)|Tie Common Room rep activity to Salesforce outcomes (opportunities, pipeline, closed won).|Anthropic|Apache-2.0|
|[route-lead](third_party/anthropics/knowledge-work-plugins/sales/skills/route-lead/SKILL.md)|Decide who owns an unrouted lead or opportunity and manage the handoff - deterministic routing by the org's own rules, a routing card the human router accepts or overrides, and drafted handoff notes.|Anthropic|Apache-2.0|
|[runbook](third_party/anthropics/knowledge-work-plugins/operations/skills/runbook/SKILL.md)|Create or update an operational runbook for a recurring task or procedure.|Anthropic|Apache-2.0|
|[schedule-meeting](third_party/anthropics/knowledge-work-plugins/sales/skills/schedule-meeting/SKILL.md)|Find a time, draft the invite, and book the meeting on Google Calendar or Outlook - then log it to the CRM as an event on the right account and opportunity.|Anthropic|Apache-2.0|
|[seo-ai-visibility](third_party/anthropics/knowledge-work-plugins/small-business/skills/seo-ai-visibility/SKILL.md)|Audits and fixes both halves of being found — classic search and AI answers.|Anthropic|Apache-2.0|
|[seo-audit](third_party/anthropics/knowledge-work-plugins/marketing/skills/seo-audit/SKILL.md)|Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison.|Anthropic|Apache-2.0|
|[sequence-load](third_party/anthropics/knowledge-work-plugins/partner-built/apollo/skills/sequence-load/SKILL.md)|Find leads matching criteria and bulk-add them to an Apollo outreach sequence.|Anthropic|MIT|
|[setup](third_party/anthropics/knowledge-work-plugins/sales/skills/setup/SKILL.md)|First-run setup - checks which tools are connected, shows what's connected and what each one unlocks, learns how you write from your sent email, and renders a starter dashboard right away with no upfront interview.|Anthropic|Apache-2.0|
|[signature-request](third_party/anthropics/knowledge-work-plugins/legal/skills/signature-request/SKILL.md)|Prepare and route a document for e-signature — run a pre-signature checklist, configure signing order, and send for execution.|Anthropic|Apache-2.0|
|[slack-messaging](third_party/anthropics/knowledge-work-plugins/partner-built/slack/skills/slack-messaging/SKILL.md)|Guidance for composing well-formatted, effective Slack messages using mrkdwn syntax|Anthropic|MIT|
|[slack-search](third_party/anthropics/knowledge-work-plugins/partner-built/slack/skills/slack-search/SKILL.md)|Guidance for effectively searching Slack to find messages, files, channels, and people|Anthropic|MIT|
|[smb-onboard](third_party/anthropics/knowledge-work-plugins/small-business/skills/smb-onboard/SKILL.md)|Prepare onboarding and training materials for a small business.|Anthropic|Apache-2.0|
|[smb-router](third_party/anthropics/knowledge-work-plugins/small-business/skills/smb-router/SKILL.md)|The front door to the Small Business plugin.|Anthropic|Apache-2.0|
|[social-content-engine](third_party/anthropics/knowledge-work-plugins/small-business/skills/social-content-engine/SKILL.md)|Runs the owner's content operation as a standing thing rather than a one-off: keeps a rolling posting calendar, learns the owner's voice, generates on-brand Canva graphics, writes captions that sound like them.|Anthropic|Apache-2.0|
|[sox-testing](third_party/anthropics/knowledge-work-plugins/finance/skills/sox-testing/SKILL.md)|Generate SOX sample selections, testing workpapers, and control assessments.|Anthropic|Apache-2.0|
|[speed-to-lead](third_party/anthropics/knowledge-work-plugins/small-business/skills/speed-to-lead/SKILL.md)|Makes sure no inbound lead goes unanswered.|Anthropic|Apache-2.0|
|[sprint-planning](third_party/anthropics/knowledge-work-plugins/product-management/skills/sprint-planning/SKILL.md)|Plan a sprint — scope work, estimate capacity, set goals, and draft a sprint plan.|Anthropic|Apache-2.0|
|[stakeholder-map](third_party/anthropics/knowledge-work-plugins/sales/skills/stakeholder-map/SKILL.md)|Map the people in a deal or account - roles, influence, sentiment, who's missing, and your best access path to the people you haven't reached.|Anthropic|Apache-2.0|
|[stakeholder-update](third_party/anthropics/knowledge-work-plugins/product-management/skills/stakeholder-update/SKILL.md)|Generate a stakeholder update tailored to audience and cadence.|Anthropic|Apache-2.0|
|[status-report](third_party/anthropics/knowledge-work-plugins/operations/skills/status-report/SKILL.md)|Generate a status report with KPIs, risks, and action items.|Anthropic|Apache-2.0|
|[synthesize-research](third_party/anthropics/knowledge-work-plugins/product-management/skills/synthesize-research/SKILL.md)|Synthesize user research from interviews, surveys, and feedback into structured insights.|Anthropic|Apache-2.0|
|[tax-prep](third_party/anthropics/knowledge-work-plugins/small-business/skills/tax-prep/SKILL.md)|Prepares tax materials as a two-link chain — month-end-prep confirms the books are closed and reconciled first, then tax-season-organizer calculates the quarterly estimated payment or builds the year-end 1099-NEC list and accountant packet from those closed numbers.|Anthropic|Apache-2.0|
|[tax-season-organizer](third_party/anthropics/knowledge-work-plugins/small-business/skills/tax-season-organizer/SKILL.md)|Prepares tax-season materials for the owner's accountant, not tax advice.|Anthropic|Apache-2.0|
|[team-pipeline](third_party/anthropics/knowledge-work-plugins/sales/skills/team-pipeline/SKILL.md)|Leader view - roll up a team's pipeline by rep and stage, flag at-risk deals, and surface coaching moments.|Anthropic|Apache-2.0|
|[ticket-deflector](third_party/anthropics/knowledge-work-plugins/small-business/skills/ticket-deflector/SKILL.md)|Reads a forwarded customer email or ticket, pulls order and refund status from a payments connector (PayPal, Square, or Stripe) or Shopify, account history from the CRM, and open tickets from a support desk (Zoho Desk).|Anthropic|Apache-2.0|
|[ticket-triage](third_party/anthropics/knowledge-work-plugins/customer-support/skills/ticket-triage/SKILL.md)|Triage and prioritize a support ticket or customer issue.|Anthropic|Apache-2.0|
|[triage-nda](third_party/anthropics/knowledge-work-plugins/legal/skills/triage-nda/SKILL.md)|Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel review), or RED (full legal review).|Anthropic|Apache-2.0|
|[update-opportunity](third_party/anthropics/knowledge-work-plugins/sales/skills/update-opportunity/SKILL.md)|Guided updates to an opportunity - push the stage, move the close date, set next steps, fix amount or forecast category.|Anthropic|Apache-2.0|
|[usfiscaldata](third_party/K-Dense-AI/scientific-agent-skills/skills/usfiscaldata/SKILL.md)|Query public fiscal data from the US Treasury.|K-Dense AI|MIT|
|[variance-analysis](third_party/anthropics/knowledge-work-plugins/finance/skills/variance-analysis/SKILL.md)|Decompose financial variances into drivers with narrative explanations and waterfall analysis.|Anthropic|Apache-2.0|
|[vendor-check](third_party/anthropics/knowledge-work-plugins/legal/skills/vendor-check/SKILL.md)|Check the status of existing agreements with a vendor across all connected systems — CLM, CRM, email, and document storage — with gap analysis and upcoming deadlines.|Anthropic|Apache-2.0|
|[vendor-review](third_party/anthropics/knowledge-work-plugins/operations/skills/vendor-review/SKILL.md)|Evaluate a vendor — cost analysis, risk assessment, and recommendation.|Anthropic|Apache-2.0|
|[watchlist](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/watchlist/SKILL.md)|Monitor the seller's accounts and champions for what changed since the last check, intent and web visits, score jumps, new people engaging, hiring and news, opportunity changes, buyers who left, champions who joined a new company.|Anthropic|Apache-2.0|
|[weekly-prep-brief](third_party/anthropics/knowledge-work-plugins/partner-built/common-room/skills/weekly-prep-brief/SKILL.md)|Generate a comprehensive weekly briefing for all external calls in the next 7 days.|Anthropic|Apache-2.0|
|[weekly-wrap](third_party/anthropics/knowledge-work-plugins/sales/skills/weekly-wrap/SKILL.md)|End-of-week summary for a rep or leader - what closed, what moved, what slipped, and what's on deck Monday.|Anthropic|Apache-2.0|
|[win-loss-review](third_party/anthropics/knowledge-work-plugins/sales/skills/win-loss-review/SKILL.md)|Analyze recently closed opportunities to find patterns in what wins and what loses - stage of loss, common objections from transcripts, deal characteristics.|Anthropic|Apache-2.0|
|[write-spec](third_party/anthropics/knowledge-work-plugins/product-management/skills/write-spec/SKILL.md)|Write a feature spec or PRD from a problem statement or feature idea.|Anthropic|Apache-2.0|

</details>

<details>
<summary><strong>Other fields</strong> (16)</summary>

|Name|Function|Source|License|
|---|---|---|---|
|[astropy](third_party/K-Dense-AI/scientific-agent-skills/skills/astropy/SKILL.md)|Work with astronomical data, coordinates, units and time.|K-Dense AI|BSD-3-Clause|
|[cantera](third_party/K-Dense-AI/scientific-agent-skills/skills/cantera/SKILL.md)|Runs Cantera homogeneous chemical reactors and evaluates ignition delay with mechanism provenance, conservation checks, and numerical refinement.|K-Dense AI|MIT|
|[cirq](third_party/K-Dense-AI/scientific-agent-skills/skills/cirq/SKILL.md)|Google quantum computing framework.|K-Dense AI|Apache-2.0|
|[consciousness-council](third_party/K-Dense-AI/scientific-agent-skills/skills/consciousness-council/SKILL.md)|Structures a multi-perspective council exercise for decisions, research trade-offs, and creative challenges.|K-Dense AI|MIT|
|[dhdna-profiler](third_party/K-Dense-AI/scientific-agent-skills/skills/dhdna-profiler/SKILL.md)|Applies the DHDNA framework as an exploratory rubric for reasoning and writing patterns in supplied text.|K-Dense AI|MIT|
|[fictiv](third_party/K-Dense-AI/scientific-agent-skills/skills/fictiv/SKILL.md)|Operates Fictiv (app.fictiv.com), the on-demand manufacturing platform, end to end in the user's browser.|K-Dense AI|MIT|
|[fluidsim](third_party/K-Dense-AI/scientific-agent-skills/skills/fluidsim/SKILL.md)|Plans, configures, inspects, restarts, and analyzes bounded FluidSim computational-fluid-dynamics simulations with explicit numerical-validity and HPC safety checks.|K-Dense AI|MIT|
|[geopandas](third_party/K-Dense-AI/scientific-agent-skills/skills/geopandas/SKILL.md)|Guidance and local audit tools for Python workflows that directly use GeoPandas GeoSeries, GeoDataFrame, spatial operations, or vector-data I/O.|K-Dense AI|MIT|
|[iso-standards-readiness](third_party/K-Dense-AI/scientific-agent-skills/skills/iso-standards-readiness/SKILL.md)|Prepares and structurally reviews readiness evidence for ISO management-system and laboratory-competence standards - ISO 13485 medical device QMS, ISO 14971 device risk management, ISO/IEC 17025 testing and calibration laboratories, and ISO 15189 medical laboratories.|K-Dense AI|MIT|
|[marine-carbonate-chemistry](third_party/K-Dense-AI/scientific-agent-skills/skills/marine-carbonate-chemistry/SKILL.md)|Solves seawater carbonate chemistry with PyCO2SYS for chemical oceanography, ocean acidification, and marine carbon-cycle research.|K-Dense AI|MIT|
|[openpiv](third_party/K-Dense-AI/scientific-agent-skills/skills/openpiv/SKILL.md)|Measure flow fields by particle image velocimetry.|K-Dense AI|BSD-3-Clause|
|[pennylane](third_party/K-Dense-AI/scientific-agent-skills/skills/pennylane/SKILL.md)|Builds and differentiates PennyLane quantum circuits, hybrid PyTorch or JAX models, molecular VQE and QAOA workflows.|K-Dense AI|Apache-2.0|
|[pybamm](third_party/K-Dense-AI/scientific-agent-skills/skills/pybamm/SKILL.md)|Simulates lithium-ion battery charge, discharge and rest experiments with PyBaMM, records parameter-set provenance, checks mesh and solver sensitivity, and compares predicted voltage curves with measured cycling data.|K-Dense AI|MIT|
|[qiskit](third_party/K-Dense-AI/scientific-agent-skills/skills/qiskit/SKILL.md)|Builds, simulates, transpiles, and executes quantum circuits with Qiskit and IBM Quantum Runtime.|K-Dense AI|Apache-2.0|
|[qutip](third_party/K-Dense-AI/scientific-agent-skills/skills/qutip/SKILL.md)|Simulate and audit closed and open quantum-system models with QuTiP 5, including deterministic, trajectory, steady-state, spectral, and phase-space workflows.|K-Dense AI|MIT|
|[simpy](third_party/K-Dense-AI/scientific-agent-skills/skills/simpy/SKILL.md)|Builds, inspects, tests, and analyzes bounded process-based discrete-event simulations with SimPy.|K-Dense AI|MIT|

</details>

[Back to areas](#browse-by-area) · [Filter this area](https://llm4bio.github.io/skills/?group=tools) · [GitHub star rankings](https://llm4bio.github.io/skills/?group=tools&rank=stars)

## Using a skill

1. Select a name and review its inputs, dependencies and license. For a self-contained skill, copy its folder along with the scripts, references and applicable license notices. Check the destination for an existing skill with the same name.
2. Follow upstream setup instructions for shared libraries, models, datasets and hosted services. Some guides depend on files or services outside this archive.
3. For an example, follow the [peptide installation and first calculation](PEPTIDES.md#install-one-skill). The [test report](TEST_RESULTS.md) covers the original 86 peptide guides, including 16 bundled script runs, three upstream runs, one library case and 66 partial checks.

### Directory format

Of the 1,899 records in [directory.json](directory.json), 1,875 are skills, 7 are support guides, 15 are workflows and 2 are methods. The 1,421 `SKILL.md` files include 1,415 skills and six support guides. [skills/](skills/) holds 87 original guides and [third_party/](third_party/) holds 1,334 upstream `SKILL.md` files. [catalog.json](catalog.json) describes the original peptide collection.

Use `id` to identify a record and `source` to look up the publisher and pinned revision. The optional `file` points to the copy here, `path` locates the upstream file, and `relatedURL` points to a related resource. The `related` array marks secondary uses among the task tags. The website reads the same data.

## License

The [MIT license](LICENSE) covers original LLM4Bio guides, scripts, taxonomy and original catalog contributions. Keep its copyright and permission notice when redistributing copies or substantial portions.

Third-party authors retain their rights. Their files, descriptions and adaptations follow the relevant upstream terms. Preserve the applicable license texts, notices and attribution. NVIDIA documentation, software and imported helpers have distinct terms. Some entries have non-commercial or proprietary terms, and others have no explicit grant. A listing gives the source and conveys no additional rights. Software packages, datasets, model weights, trademarks and hosted APIs can have separate licenses, fees or account requirements.

See the [source register and redistribution notes](THIRD_PARTY_NOTICES.md) for pinned revisions, exceptions and the material included from each project.
