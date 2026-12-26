---
name: peptide-pyfeat
description: "PyFeat — Extract protein features from FASTA with PyFeat. A k-tuple is a run of k successive residues. Feature tables count these patterns in a fixed order."
---

# PyFeat

Extract protein features from FASTA with PyFeat. A k-tuple is a run of k successive residues. Feature tables count these patterns in a fixed order.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

From Codes run `python main.py --help`. Select --sequenceType=Protein and match --fasta records to --label rows.

## Procedure

Use the upstream protein example to set --kTuple and --kGap. Verify selected features and zero vectors on short inputs.

## Worked example

Enumerate overlapping pairs in AGS. **Expected result:** AG and GS.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The central G belongs to both pairs. Counting nonoverlapping pairs would discard GS.

Export the feature matrix with identical column order for training and evaluation.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 67](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/RafsanjaniHub/PyFeat)
