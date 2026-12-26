---
name: peptide-peptidebert
description: "PeptideBERT — Review hemolysis, solubility or nonfouling scores from PeptideBERT. One sequence can have different labels for different properties. Each task needs its own readout."
---

# PeptideBERT

Review hemolysis, solubility or nonfouling scores from PeptideBERT. One sequence can have different labels for different properties. Each task needs its own readout.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Pick one endpoint and corresponding weights. Inspect data/split_augment.py for duplicate handling.

## Procedure

Check attention masks, class encoding and truncation. Keep augmented versions within their original split.

## Worked example

Select solubility from hemolysis 0.1 and solubility 0.8. **Expected result:** 0.8.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Select by field name. Averaging scores for different tasks would hide which property was predicted.

Return one labeled score column per endpoint with thresholds and missing flags.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 106](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/ChakradharG/PeptideBERT)
