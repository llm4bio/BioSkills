---
name: peptide-atom-pair
description: "Atom Pair — Compute atom-pair fingerprints for two peptide structures. An atom pair records two atom environments and their separation. Folding can merge different features."
---

# Atom Pair

Compute atom-pair fingerprints for two peptide structures. An atom pair records two atom environments and their separation. Folding can merge different features.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use identical component handling and topological distance settings for both molecules.

## Run locally

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## Procedure

Encode with the same RDKit generator, chirality enabled and 2048 bits. Inspect long-distance limits and folding collisions.

## Worked example

Fingerprint the first example against itself. **Expected result:** 2048 bits and self-similarity 1.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Repeat the same SMILES twice for the self-control. The provided stereoisomer pair can also collide in this representation.

Report active bits and similarities. Chirality settings alone cannot guarantee distinct bit vectors.

## Sources

[Erckes et al., 2026 — Text, p.9, ref. 53](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/rdkit/rdkit)
