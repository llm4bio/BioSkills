---
name: peptide-map4
description: "MAP4 — Compare MAP4 MinHash signatures for peptide structures. MinHash compares ordered slots in compact signatures. Repeated values in different slots do not count."
---

# MAP4

Compare MAP4 MinHash signatures for peptide structures. MinHash compares ordered slots in compact signatures. Repeated values in different slots do not count.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Use the upstream v1.0 environment and test.py. Record radius, dimensions, seed, hash implementation and any filtered IDs.

## Procedure

Run `python map4.py -i peptides.smi -o fingerprints` from the source directory. Check two equivalent SMILES first.

## Worked example

Compare signatures [3,1,9,7] and [3,1,7,9]. **Expected result:** Half the slots agree.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The first and second slots agree. Dividing two matches by four gives 0.5 even though the overall sets of values are identical.

Compare aligned signature positions by equality. Use bit Tanimoto only for folded bit vectors. Check stereoisomers separately with MAP4C.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 58](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/reymond-group/map4)
