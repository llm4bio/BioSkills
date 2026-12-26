---
name: peptide-esm
description: "ESM / ESM-2 — Extract residue-level ESM or ESM-2 features. An embedding is a vector of numbers for each residue. Boundary tokens do not represent residues."
---

# ESM / ESM-2

Extract residue-level ESM or ESM-2 features. An embedding is a vector of numbers for each residue. Boundary tokens do not represent residues.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Select checkpoint and layer. Use its alphabet batch converter and check token count per sequence.

## Procedure

Run in evaluation mode. Remove beginning, end and padding tokens according to that alphabet.

## Worked example

Remove two boundary rows from a toy 5 by 4 tensor. **Expected result:** Three rows of width four.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The two boundary rows are excluded before pooling. The embedding width remains unchanged.

Return a length-by-width matrix and optional masked mean. Verify one output row per residue.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 73](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/Biohub/esm-archive)
