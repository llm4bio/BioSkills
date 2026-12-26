---
name: peptide-mxfp
description: "MXFP — Interpret macromolecule extended atom-pair fingerprint distances. Channels group related chemical features. A large channel difference can explain a large total distance."
---

# MXFP

Interpret macromolecule extended atom-pair fingerprint distances. Channels group related chemical features. A large channel difference can explain a large total distance.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Recover channel definitions and distance bins from the PDGA implementation used to create the export.

## Procedure

Apply the original normalization and separate per-channel absolute differences before aggregation.

## Worked example

Compute absolute changes for [1,4] versus [2,1]. **Expected result:** Differences 1 and 3.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The second channel contributes three units versus one from the first before any weighting.

Return original distance, largest contributing channels and any incompatible settings.

## Sources

[Erckes et al., 2026 — Text, p.14, ref. 84](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/reymond-group/PeptideDesignGA)
