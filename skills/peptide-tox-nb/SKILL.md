---
name: peptide-tox-nb
description: "Naïve Bayes — Review naive Bayes peptide toxicity evaluations. A false negative is a known positive that the model missed. Unknown labels have no place in that denominator."
---

# Naïve Bayes

Review naive Bayes peptide toxicity evaluations. A false negative is a known positive that the model missed. Unknown labels have no place in that denominator.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Identify endpoint, class prior, missing-feature handling and unmeasured labels.

## Procedure

Recompute false negatives within each independent assay batch. Bin predicted probabilities only when calibrated values exist.

## Worked example

One miss among four known positives and one unknown. **Expected result:** False-negative rate 0.25.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Divide the one missed positive by the four measured positives. Counting the unknown would underestimate the miss rate.

Return false-negative fractions and sample counts per calibration bin.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 100](https://doi.org/10.1016/j.drudis.2026.104612)
