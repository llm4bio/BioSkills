---
name: peptide-chemberta
description: "ChemBERTa — Check ChemBERTa tokenization and peptide coverage. Tokens are chunks of a chemical string. The model may truncate the end when the token budget is exceeded."
---

# ChemBERTa

Check ChemBERTa tokenization and peptide coverage. Tokens are chunks of a chemical string. The model may truncate the end when the token budget is exceeded.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Pair model and tokenizer revisions. Check the maximum token length including special tokens.

## Procedure

Compare alternate SMILES for one graph under identical layer and pooling settings.

## Worked example

Fit nine content tokens and two special tokens into eight positions. **Expected result:** Three dropped tokens.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Only six positions remain after reserving two special tokens. The last three content tokens are lost.

Return token counts, truncated fragments and any measured embedding drift.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 81](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/seyonechithrananda/bert-loves-chemistry)
