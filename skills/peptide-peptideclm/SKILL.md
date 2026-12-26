---
name: peptide-peptideclm
description: "PeptideCLM — Check cyclic peptide permeability predictions with PeptideCLM. PAMPA measures passive membrane permeability. The input is a chemical string and its spelling can vary."
---

# PeptideCLM

Check cyclic peptide permeability predictions with PeptideCLM. PAMPA measures passive membrane permeability. The input is a chemical string and its spelling can vary.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Pair the original SmilesPE tokenizer with a checkpoint fine-tuned on the appropriate PAMPA endpoint. Verify head type and target transformation.

## Procedure

Check token lengths, truncation and variation between equivalent SMILES. A base checkpoint alone lacks a trained permeability readout.

## Worked example

Compare NCC(=O)O with O=C(O)CN. **Expected result:** Equivalent atom graph.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Both strings describe glycine from different ends. Confirm graph equality before investigating differences in predicted values.

Report score units or label mapping, checkpoint revision and any out-of-domain chemistry.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 28](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/AaronFeller/PeptideCLM)
