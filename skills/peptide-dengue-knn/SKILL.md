---
name: peptide-dengue-knn
description: "k-NN — Audit the published dengue peptide k-NN and random forest comparison. A paired benchmark requires the same observations for both classifiers."
---

# k-NN

Audit the published dengue peptide k-NN and random forest comparison. A paired benchmark requires the same observations for both classifiers.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Identify the preprint revision, three descriptor sets and positive class.

## Procedure

Check that scaling used training data only. Match test IDs across classifiers and flag repeated neighbors.

## Worked example

Match IDs 1,2,3 to 2,3,4. **Expected result:** Only 2 and 3 are paired.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Dropping unpaired records changes the denominator. Report that each method lost one observation.

Report paired confusion counts and excluded IDs on a common denominator.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 99](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://doi.org/10.21203/rs.3.rs-1652354/v1)
