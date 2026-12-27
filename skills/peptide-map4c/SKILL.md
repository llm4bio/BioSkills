---
name: peptide-map4c
description: "MAP4C — Compare stereoisomeric peptides with the chiral MAP fingerprint. A chiral fingerprint can change when just one stereocenter is inverted."
---

# MAP4C

Compare stereoisomeric peptides with the chiral MAP fingerprint. A chiral fingerprint can change when just one stereocenter is inverted.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Supply two isomeric SMILES and identify unspecified stereocenters and double bonds. The implementation is called mapchiral or MAPC. Each input needs at least one bond. With disconnected single atoms, the underlying encoder can return identical signatures for different elements.

## Run locally

```bash
python -m pip install rdkit mapchiral
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## Procedure

Use mapchiral.encode with max_radius=2 and n_permutations=2048. Check self-similarity before calling jaccard_similarity.

## Worked example

Compare the Gly-Ala pair and a self-match. **Expected result:** Pair below 1 and self equal to 1.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Compare the reported number with the self-match of 1. A lower value reflects a fingerprint difference. Use a separate assay to assess activity.

Return signature similarity and structural differences. Use the original graph to resolve collisions.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 56](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/reymond-group/mapchiral)
