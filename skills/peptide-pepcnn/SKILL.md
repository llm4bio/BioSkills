---
name: peptide-pepcnn
description: "PepCNN / Pep-CNN — Resolve the PepCNN repository and Pep-CNN paper mismatch. A residue task gives one score per protein position. A peptide classifier gives one per peptide."
---

# PepCNN / Pep-CNN

Resolve the PepCNN repository and Pep-CNN paper mismatch. A residue task gives one score per protein position. A peptide classifier gives one per peptide.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Reference 103 by Zhang and Li classifies therapeutic peptides. The linked abelavit repository predicts peptide-binding residues in proteins using exposure, PSSM and sequence features.

## Procedure

For the repository align chain IDs and residue numbers. For the paper verify an independent matching implementation before using whole-peptide labels.

## Worked example

Check whether three residue scores fit a one-peptide target. **Expected result:** Granularity mismatch.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

A single peptide label cannot be joined directly to a vector of protein residue scores. Resolve the paper and prediction unit first.

Report source, unit of prediction and any unavailable weights. Keep residue and peptide metrics separate.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 103](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/abelavit/PepCNN)
