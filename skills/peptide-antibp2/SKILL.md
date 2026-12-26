---
name: peptide-antibp2
description: "AntiBP2 — Audit published AntiBP2 SVM classification results. A support vector machine returns a margin relative to a decision boundary. Training overlap can inflate results."
---

# AntiBP2

Audit published AntiBP2 SVM classification results. A support vector machine returns a margin relative to a decision boundary. Training overlap can inflate results.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Identify terminal versus full-length features, class definitions and negative-set provenance in reference 95.

## Procedure

Check train-test overlap by sequence family. Stratify the supplied labels and predictions by length.

## Worked example

Check train AGS,GAS and test AGS,TTT. **Expected result:** One overlapping sequence.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

An identical sequence appearing in both splits is a direct leak. Removing exact duplicates still leaves related sequences to inspect.

Report confusion counts with the original threshold. Preserve margins separately from probabilities.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 95](https://doi.org/10.1016/j.drudis.2026.104612)
