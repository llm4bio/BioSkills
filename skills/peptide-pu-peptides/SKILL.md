---
name: peptide-pu-peptides
description: "Pu-Peptides — Evaluate positive-unlabeled peptide classification. Unlabeled means that the outcome is unknown. It can include real positives."
---

# Pu-Peptides

Evaluate positive-unlabeled peptide classification. Unlabeled means that the outcome is unknown. It can include real positives.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Separate known positives, unlabeled records and a labeled evaluation set. Check duplicate samples.

## Procedure

Compare base classifier adjustment and reliable-negative identification under stated class priors.

## Worked example

Count P,U,U,P records. **Expected result:** Two positives and two unknowns.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Only P records carry verified labels. Treating every U as a negative would introduce two unsupported labels.

Report sensitivity to priors and retain unknown labels in the source table.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 133](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/ur-whitelab/pu-peptides)
