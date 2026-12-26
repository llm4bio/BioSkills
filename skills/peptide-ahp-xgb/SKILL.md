---
name: peptide-ahp-xgb
description: "XGBoost — Review food-derived antihypertensive peptide XGBoost evaluation. Fragments from one protein may be nearly identical. Grouping them prevents an overly easy test."
---

# XGBoost

Review food-derived antihypertensive peptide XGBoost evaluation. Fragments from one protein may be nearly identical. Grouping them prevents an overly easy test.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Record source proteins, fragment coordinates, assay units and label definitions.

## Procedure

Group fragments by parent protein. Fit feature selection and early stopping within training folds only.

## Worked example

Split parent IDs P,P,Q,Q by group. **Expected result:** No shared parent.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Both P records must travel together. Randomly splitting individual fragments can leak information across folds.

Return the held-out precision-recall curve and errors by source. Document any departure from reference 97.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 97](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://doi.org/10.3390/foods10030550)
