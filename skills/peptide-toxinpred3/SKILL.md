---
name: peptide-toxinpred3
description: "ToxinPred 3.0 — Review ToxinPred 3.0 toxicity labels and coverage. Scores depend on model settings. Missing scores should remain visible in a toxicity report."
---

# ToxinPred 3.0

Review ToxinPred 3.0 toxicity labels and coverage. Scores depend on model settings. Missing scores should remain visible in a toxicity report.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Install with `python -m pip install toxinpred3` in an isolated environment and check `toxinpred3 -h` and peptide.fa.

## Procedure

Identify which model and threshold produced each result. Flag unsupported input and missing predictions.

## Worked example

Check the alphabet for AGS and A?S against standard residues. **Expected result:** Second entry requires review.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The question mark is an unresolved residue. Keep that record flagged until the source sequence is established.

Return raw predictions and model configuration with experimental toxicity measures kept separate.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 21](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/raghavagps/toxinpred3)
