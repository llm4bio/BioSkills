---
name: peptide-ecfp
description: "ECFP / Morgan — Compare chiral Morgan fingerprints of two peptides. Morgan features describe the neighborhood around each atom. Here stereochemistry is included."
---

# ECFP / Morgan

Compare chiral Morgan fingerprints of two peptides. Morgan features describe the neighborhood around each atom. Here stereochemistry is included.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use radius two and 2048 bits. The four in ECFP4 denotes diameter.

## Run locally

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## Procedure

Generate both fingerprints with chirality enabled. Compare a matched pair differing at one assigned center.

## Worked example

Compare the example Gly-Ala stereoisomers. **Expected result:** Similarity below 1.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Only the alanine center changes. A score below one confirms that this configuration distinguishes the pair.

Return Tanimoto, Dice, cosine and Soergel distance. Recheck the original graphs when fingerprints coincide.

## Sources

[Erckes et al., 2026 — Text, pp.9–10, ref. 54, 55](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/rdkit/rdkit)
