# Local case results

Each row describes one local check. Small examples use synthetic data unless a tool generates the result. Decimal cutoffs are illustrative. A passing case covers only the operation named in its row.

- **Script** runs the bundled Python entry point and checks its output.
- **Upstream** runs BILN-converter, pIChemiSt or MHFP locally.
- **Library** builds an HMM with PyHMMER. The external HMMER shell commands were not exercised.
- **Partial** runs a calculation, input check or result interpretation on a local fixture. It does not test remote services, licensed user interfaces, trained weights or complete upstream implementations.

Python 3.12, RDKit 2025.09.6. MHFP 1.9.6 was isolated with NumPy 1.26.4. BILN emits escape-sequence warnings and PepFuNN calls a deprecated Biopython API. Both examples completed.

|Skill|Scope|Local input or operation|Expected|Observed|Result|
|---|---|---|---|---|---|
|[SMILES](skills/peptide-smiles/SKILL.md)|Script|Compare the two Gly-Ala stereoisomers in the example|Two distinct canonical strings|`2`|Pass|
|[SELFIES](skills/peptide-selfies/SKILL.md)|Script|Encode and decode Gly-Ala|Graph retained|`true`|Pass|
|[FASTA](skills/peptide-fasta/SKILL.md)|Script|Read a:AGS, b:AGS and b:aG|Only the first ID passes|`[true,false,false]`|Pass|
|[PLN](skills/peptide-pln/SKILL.md)|Partial|Index Ala-Gly-Ser from one|Gly is at position 2|`2`|Pass|
|[CHUCKLES](skills/peptide-chuckles/SKILL.md)|Partial|Join O=C1NCC(=O) and NC1 and count rings|One ring|`1`|Pass|
|[HELM](skills/peptide-helm/SKILL.md)|Script|Compare standard AGS with versioned HELM from BILN|Same isomeric SMILES|`true`|Pass|
|[BILN](skills/peptide-biln/SKILL.md)|Upstream|Convert A-G-S to HELM and back|A-G-S|`"A-G-S"`|Pass|
|[MAP4](skills/peptide-map4/SKILL.md)|Partial|Compare signatures [3,1,9,7] and [3,1,7,9]|Half the slots agree|`0.5`|Pass|
|[MAP4C](skills/peptide-map4c/SKILL.md)|Script|Compare the Gly-Ala pair and a self-match|Pair below 1 and self equal to 1|`true`|Pass|
|[MCFP](skills/peptide-mcfp/SKILL.md)|Partial|Compare AAG with AGA using counts|Same counts|`true`|Pass|
|[MSFP](skills/peptide-msfp/SKILL.md)|Partial|Compare a three-node path and cycle|One extra edge|`1`|Pass|
|[NP Fingerprint calculation](skills/peptide-np-fingerprints/SKILL.md)|Partial|Compare top hits A,B and B,C after self removal|One common neighbor|`["B"]`|Pass|
|[AntiBP2](skills/peptide-antibp2/SKILL.md)|Partial|Check train AGS,GAS and test AGS,TTT|One overlapping sequence|`["AGS"]`|Pass|
|[Random Forest](skills/peptide-avp-rf/SKILL.md)|Partial|For calls 1,0,0,0 against labels 1,1,0,0 compute both rates|0.5 and 1.0|`[0.5,1]`|Pass|
|[XGBoost](skills/peptide-ahp-xgb/SKILL.md)|Partial|Split parent IDs P,P,Q,Q by group|No shared parent|`0`|Pass|
|[BBPpred](skills/peptide-bbppred/SKILL.md)|Partial|Apply a toy threshold of 0.6 to 0.8, missing and 0.4|Positive, unknown, negative|`[1,null,0]`|Pass|
|[k-NN](skills/peptide-dengue-knn/SKILL.md)|Partial|Match IDs 1,2,3 to 2,3,4|Only 2 and 3 are paired|`[2,3]`|Pass|
|[Naïve Bayes](skills/peptide-tox-nb/SKILL.md)|Partial|One miss among four known positives and one unknown|False-negative rate 0.25|`0.25`|Pass|
|[Long Short-Term Memory](skills/peptide-lstm/SKILL.md)|Partial|With a toy limit of three, check AG and AGST|Only AGST is truncated|`["AGST"]`|Pass|
|[K-means clustering](skills/peptide-kmeans/SKILL.md)|Script|Cluster the four sample rows into two groups|Two groups of two|`[2,2]`|Pass|
|[t-SNE dimensionality reduction](skills/peptide-tsne/SKILL.md)|Script|Embed the four examples with perplexity two|Four finite pairs|`[4,2]`|Pass|
|[Variational Autoencoder](skills/peptide-vae/SKILL.md)|Partial|Reconstruct AG,GS as AG,GG|One exact match in two|`0.5`|Pass|
|[ProT-Diff](skills/peptide-prot-diff/SKILL.md)|Partial|Check raw IDs A,B,C against filtered A,C|B was removed|`["B"]`|Pass|
|[RDKit](skills/peptide-rdkit/SKILL.md)|Script|Compute free glycine formula and exact mass|C2H5NO2 and 75.03203 Da|`["C2H5NO2",75.03203]`|Pass|
|[PICKAPEP](skills/peptide-pickapep/SKILL.md)|Partial|Compare linear Gly-Gly with cyclic Gly-Gly|Loss of one water, 18.01056 Da|`18.01056`|Pass|
|[pyPept](skills/peptide-pypept/SKILL.md)|Script|Convert A-G-S and cross-check with RDKit FASTA parsing|Same isomeric graph|`true`|Pass|
|[NextMove Sugar & Splice](skills/peptide-sugar-splice/SKILL.md)|Partial|Compare free glycine and N-acetylglycine as an export control|42.01056 Da difference|`42.01056`|Pass|
|[PepFuNN](skills/peptide-pepfunn/SKILL.md)|Script|Check AGS at the default pH|pH 7 and absolute charge below 0.1|`true`|Pass|
|[ProFET](skills/peptide-profet/SKILL.md)|Partial|Count windows of length four in AGS|Zero windows|`0`|Pass|
|[PyFeat](skills/peptide-pyfeat/SKILL.md)|Partial|Enumerate overlapping pairs in AGS|AG and GS|`["AG","GS"]`|Pass|
|[PDAUG](skills/peptide-pdaug/SKILL.md)|Partial|Join ordered IDs A,B to values B:2,A:1|Values 1,2|`[1,2]`|Pass|
|[StaPep](skills/peptide-stapep/SKILL.md)|Partial|Check staple endpoints at positions 2 and 6|Spacing of four|`4`|Pass|
|[UniDL4BioPep](skills/peptide-unidl4biopep/SKILL.md)|Partial|Pool values 2,4 and a padded 0|Masked mean 3|`3`|Pass|
|[PeptideCLM](skills/peptide-peptideclm/SKILL.md)|Partial|Compare NCC(=O)O with O=C(O)CN|Equivalent atom graph|`true`|Pass|
|[PepLand](skills/peptide-pepland/SKILL.md)|Partial|Check four atoms assigned to fragments 0,0,1,1|Two atoms per fragment|`[2,2]`|Pass|
|[AutoPeptideML](skills/peptide-autopeptideml/SKILL.md)|Partial|Compute average precision for labels 1,0,1 and scores 0.9,0.5,0.2|0.8333|`0.8333`|Pass|
|[Pu-Peptides](skills/peptide-pu-peptides/SKILL.md)|Partial|Count P,U,U,P records|Two positives and two unknowns|`[2,2]`|Pass|
|[PepCNN / Pep-CNN](skills/peptide-pepcnn/SKILL.md)|Partial|Check whether three residue scores fit a one-peptide target|Granularity mismatch|`true`|Pass|
|[PepMNet](skills/peptide-pepmnet/SKILL.md)|Partial|Predict 5.5 min for a 5.0 min measurement|0.5 min late|`0.5`|Pass|
|[MahLooL](skills/peptide-mahlool/SKILL.md)|Partial|Apply an illustrative 0.5 cutoff to 0.6 and a missing score|Positive and unknown|`[1,null]`|Pass|
|[HAPPENN](skills/peptide-happenn/SKILL.md)|Partial|Convert 0.02 mM HC50 to micromolar|20 micromolar|`20`|Pass|
|[PeptideBERT](skills/peptide-peptidebert/SKILL.md)|Partial|Select solubility from hemolysis 0.1 and solubility 0.8|0.8|`0.8`|Pass|
|[GANDALF](skills/peptide-gandalf/SKILL.md)|Partial|Compare AG,AG,GS with training AG|One unique unseen sequence|`["GS"]`|Pass|
|[PandoraGAN](skills/peptide-pandoragan/SKILL.md)|Partial|Count the leading record in AG,AG,AG,GS|75 percent|`0.75`|Pass|
|[PepDiffusion](skills/peptide-pepdiffusion/SKILL.md)|Partial|Check AG,missing,AG,GS|Three valid decodes and two unique|`[3,2]`|Pass|
|[Goal directed sequence optimization / MomdTDSRL](skills/peptide-momdtdsrl/SKILL.md)|Partial|Weight 0.8 and 0.4 equally|Total 0.6|`0.6`|Pass|
|[CamSol / CamSol-PTM](skills/peptide-camsol/SKILL.md)|Partial|At pH 7 subtract a parent score of 0.2 from 0.5|Increase of 0.3|`0.3`|Pass|
|[Pep-Calc.com](skills/peptide-pep-calc/SKILL.md)|Partial|Compare observed 500.001 to theoretical 500.000|Positive 2 ppm|`2`|Pass|
|[pIChemiSt](skills/peptide-pichemist/SKILL.md)|Upstream|Run AGS with pKaMatcher in pIChemiSt 2.1.1|Mean pI about 5.94|`5.94`|Pass|
|[PepSySco](skills/peptide-pepsysco/SKILL.md)|Partial|Count success,failure,pending|One success among two completed|`0.5`|Pass|
|[ToxinPred 3.0](skills/peptide-toxinpred3/SKILL.md)|Partial|Check the alphabet for AGS and A?S against standard residues|Second entry requires review|`[false,true]`|Pass|
|[PepSeA](skills/peptide-pepsea/SKILL.md)|Partial|Map residues in AG-S to one-based columns|1,2,4|`[1,2,4]`|Pass|
|[Lead Discovery Premium](skills/peptide-lead-discovery/SKILL.md)|Partial|Inspect assay IDs A,A,B|Two samples and three measurements|`[2,3]`|Pass|
|[LiveDesign](skills/peptide-livedesign/SKILL.md)|Partial|Compare AGS and GSA as simple directed cycles|Same rotation class|`true`|Pass|
|[Datagrok](skills/peptide-datagrok/SKILL.md)|Partial|Separate 5, >10 and missing|One exact value|`[5]`|Pass|
|[PDGA](skills/peptide-pdga/SKILL.md)|Partial|Deduplicate glycine written in two ways within one generation|One unique graph|`1`|Pass|
|[Cyclicpeptide](skills/peptide-cyclicpeptide/SKILL.md)|Script|Read Ala,Gly,Ser @0,2|One edge from 0 to 2|`[[0,2]]`|Pass|
|[LSTM_Pep](skills/peptide-lstm-pep/SKILL.md)|Partial|Compare AG,GS then GS,ST|GS repeats|`["GS"]`|Pass|
|[Peptide-GPT](skills/peptide-peptide-gpt/SKILL.md)|Partial|Remove only the toy prefix [SOL] from [SOL]AGS|AGS|`"AGS"`|Pass|
|[HELM-GPT](skills/peptide-helm-gpt/SKILL.md)|Partial|Compare a complete AG chain with an incomplete string|One parses|`1`|Pass|
|[PepINVENT](skills/peptide-pepinvent/SKILL.md)|Partial|Test A?S against AGS and AGT|First preserves the fixed residues|`[true,false]`|Pass|
|[PepTune](skills/peptide-peptune/SKILL.md)|Partial|Maximize both columns of (2,1),(1,2),(1,1)|First two rows survive|`[0,1]`|Pass|
|[Menten Platform](skills/peptide-menten/SKILL.md)|Partial|Group scores 1.2 and 1.5 for molecule A|One molecule, score range 0.3|`0.3`|Pass|
|[ProteinStudio (ProteinQure)](skills/peptide-proteinstudio/SKILL.md)|Partial|Compare required N,CA,C,O to supplied N,CA,C|O is missing|`["O"]`|Pass|
|[Iktos PepTools](skills/peptide-iktos/SKILL.md)|Partial|Compare three single nodes with two nodes per residue|3 versus 6 nodes|`[3,6]`|Pass|
|[MACCS](skills/peptide-maccs/SKILL.md)|Script|Compare the example Gly-Ala stereoisomers|Tanimoto equals 1|`1`|Pass|
|[PubChem Fingerprint](skills/peptide-pubchem-fp/SKILL.md)|Partial|Decode a synthetic 881-bit header and 111-byte payload|881 useful bits and seven padding bits|`[881,7]`|Pass|
|[2DP](skills/peptide-2dp/SKILL.md)|Partial|Count bonds from the amino N to carbonyl O of glycine|Three bonds|`3`|Pass|
|[Atom Pair](skills/peptide-atom-pair/SKILL.md)|Script|Fingerprint the first example against itself|2048 bits and self-similarity 1|`[2048,1]`|Pass|
|[ECFP / Morgan](skills/peptide-ecfp/SKILL.md)|Script|Compare the example Gly-Ala stereoisomers|Similarity below 1|`true`|Pass|
|[MHFP (review spelling MHPF)](skills/peptide-mhfp/SKILL.md)|Upstream|Encode glycine twice using the same encoder|2048 equal positions|`2048`|Pass|
|[MXFP](skills/peptide-mxfp/SKILL.md)|Partial|Compute absolute changes for [1,4] versus [2,1]|Differences 1 and 3|`[1,3]`|Pass|
|[ESM / ESM-2](skills/peptide-esm/SKILL.md)|Partial|Remove two boundary rows from a toy 5 by 4 tensor|Three rows of width four|`[3,4]`|Pass|
|[ProtBERT](skills/peptide-protbert/SKILL.md)|Partial|Apply the standard U,Z,O,B replacement to AUZ|A X X|`"A X X"`|Pass|
|[ProtT5 / Prot-T5-XL](skills/peptide-prott5/SKILL.md)|Partial|Take two residues from AG,EOS,PAD|Two retained positions|`2`|Pass|
|[MoLFormer](skills/peptide-molformer/SKILL.md)|Partial|Compare the Gly-Ala pair after dropping stereo|Same nonisomeric string|`1`|Pass|
|[ChemBERTa](skills/peptide-chemberta/SKILL.md)|Partial|Fit nine content tokens and two special tokens into eight positions|Three dropped tokens|`3`|Pass|
|[NORINE](skills/peptide-norine/SKILL.md)|Partial|Check mock entries with the same monomers and different ring flags|Two distinct topology records|`2`|Pass|
|[UniRef](skills/peptide-uniref/SKILL.md)|Partial|Locate AG in parents MAG and AGS|Two potential parents|`2`|Pass|
|[BFD](skills/peptide-bfd/SKILL.md)|Partial|Compare local fixture bytes AGS and AGT|Different checksums|`true`|Pass|
|[BLAST](skills/peptide-blast/SKILL.md)|Partial|Calculate coverage for query positions 2 through 5 of 8|Half the query|`0.5`|Pass|
|[Needleman–Wunsch / Levenshtein](skills/peptide-alignment/SKILL.md)|Script|Compare AGS with AGTS|One insertion|`1`|Pass|
|[Profile HMM](skills/peptide-hmm/SKILL.md)|Library|Build a local PyHMMER profile from AGST and AGTT|Four match states|`4`|Pass|
|[PCA](skills/peptide-pca/SKILL.md)|Script|Project the two example features onto two axes|Explained fractions sum to one|`1`|Pass|
|[REINVENT](skills/peptide-reinvent/SKILL.md)|Partial|Compare toy token vocabularies C,N,O and C,N,mask|Two distinct tokens across sets|`["O","mask"]`|Pass|
|[FEGS](skills/peptide-fegs/SKILL.md)|Partial|Check the width and pair count for AGS|578 columns and two pairs|`[578,2]`|Pass|

## Additional regression checks

All 19 checks below ran through the local script entry points. The 18 example commands in the 16 script guides also ran successfully with the test environment already installed.

|Skill|Checks|Observed behavior|
|---|---:|---|
|Cyclicpeptide|8|Rejected a second condensed chain, a triply used label, a missing graph separator, a dangling stereo prefix, an unclosed cycle and a trailing dash. Both `cyclo[Ala-Gly-Ser]` and `Cys(23)-Gly-Cys(23)` returned edge 0–2.|
|pyPept|3|Rejected mismatched link IDs and attachment group zero. RDKit confirmed one ring and an S–S bond in the linked Cys-Gly-Cys structure.|
|SELFIES|4|Rejected a text prefix, consecutive dots and an empty decoded component. Preserved both components of `[C].[O]`.|
|MAP4C|1|Rejected the bondless inputs `C` and `O` before similarity scoring.|
|K-means, t-SNE and PCA|3|Each rejected duplicate feature names differing only by surrounding spaces.|

## Invalid input controls

All 16 scripts returned nonzero status on their corresponding invalid input. These checks exercise error handling in addition to the examples above.

|Script|Rejected input|
|---|---|
|fasta|Sequence before first header|
|helm|`PEPTIDE1{A.[X].G}$$$$`|
|smiles|Missing SMILES|
|rdkit|Missing SMILES|
|map4c|`bad CC`|
|ecfp|`bad CC`|
|atom-pair|`bad CC`|
|maccs|`bad CC`|
|selfies|`bad CC`|
|pypept|`A-Unknown-G`|
|pepfunn|`AXG`|
|alignment|`A?G AGS`|
|cyclicpeptide|`Ala,Gly,Ser @0,4`|
|kmeans|`work/features.csv 9`|
|tsne|`work/features.csv 4`|
|pca|Repeated sample ID|
