---
name: peptide-autopeptideml
description: "AutoPeptideML — Audit custom peptide classification with AutoPeptideML. A held-out test estimates how a model generalizes to unseen peptide families."
---

# AutoPeptideML

Audit custom peptide classification with AutoPeptideML. A held-out test estimates how a model generalizes to unseen peptide families.

## Before you start

Check the upstream release, dependency file and example inputs before processing your own records. Preserve version and sample IDs.

Load labeled records following the upstream examples and reserve a family-separated test set.

## Procedure

Select representations and models using training data only. Check sequence and cluster overlap.

## Worked example

Compute average precision for labels 1,0,1 and scores 0.9,0.5,0.2. **Expected result:** 0.8333.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The two positives occur at ranks one and three. Average their precisions of 1 and 2/3.

Report split IDs, class balance, settings and independent precision-recall performance.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 23](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/IBM/AutoPeptideML)
