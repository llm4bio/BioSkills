---
name: peptide-molformer
description: "MoLFormer — Inspect MoLFormer representations of peptide SMILES. Removing stereochemistry before encoding can collapse two different molecules to one input."
---

# MoLFormer

Inspect MoLFormer representations of peptide SMILES. Removing stereochemistry before encoding can collapse two different molecules to one input.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Check the checkpoint normalization and stereo policy before tokenization.

## Procedure

Compare a D/L pair after preprocessing. Fix pooling method and inspect token count.

## Worked example

Compare the Gly-Ala pair after dropping stereo. **Expected result:** Same nonisomeric string.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

If both inputs become identical before tokenization, that representation cannot distinguish their configurations.

Report embedding shape and any stereochemical distinctions lost before inference.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 80](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/IBM-Labs/molformer)
