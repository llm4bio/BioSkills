---
name: peptide-avp-rf
description: "Random Forest — Review antiviral peptide random forest benchmarks. Sensitivity measures recovered positives. Specificity measures correctly rejected negatives."
---

# Random Forest

Review antiviral peptide random forest benchmarks. Sensitivity measures recovered positives. Specificity measures correctly rejected negatives.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Extract the Chang and Yang endpoint definition, descriptor version and independent test IDs.

## Procedure

Separate assay endpoints and check duplicate sequences across splits.

## Worked example

For calls 1,0,0,0 against labels 1,1,0,0 compute both rates. **Expected result:** 0.5 and 1.0.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

One of two positives was recovered. Both negatives were correctly rejected.

Recompute sensitivity and specificity with denominators. Mark a missing class as undefined.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 96](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://doi.org/10.1371/journal.pone.0070166)
