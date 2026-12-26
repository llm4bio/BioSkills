---
name: peptide-pepmnet
description: "PepMNet — Review PepMNet chromatographic retention predictions. Retention time measures when a molecule leaves a chromatography column. A signed error indicates direction."
---

# PepMNet

Review PepMNet chromatographic retention predictions. Retention time measures when a molecule leaves a chromatography column. A signed error indicates direction.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Create the environment from environment.yml and inspect rt_tester.py data and checkpoint paths. The amp_tester.py entry uses a separate endpoint.

## Procedure

Verify the atom-to-residue graph mapping and separate chromatography methods and gradients.

## Worked example

Predict 5.5 min for a 5.0 min measurement. **Expected result:** 0.5 min late.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Use prediction minus observation. A positive residual means the predicted peak occurs later.

Return predicted and measured retention times, units and signed residuals by method.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 117](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/danielgarzonotero/PepMNet)
