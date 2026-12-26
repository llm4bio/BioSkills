---
name: peptide-pepland
description: "PepLand — Extract heterogeneous graph embeddings for noncanonical peptides. An atom-to-fragment map connects fine chemical details to larger building blocks."
---

# PepLand

Extract heterogeneous graph embeddings for noncanonical peptides. An atom-to-fragment map connects fine chemical details to larger building blocks.

## Before you start

Match code, pretrained weights, preprocessing and task head to the same release. Without weights, check the inputs and report inference as pending.

Run the upstream inference.py example and check PepLandFeatureExtractor weights.

## Procedure

Inspect pep2fragments.py output for unusual monomers, fragment membership and closures.

## Worked example

Check four atoms assigned to fragments 0,0,1,1. **Expected result:** Two atoms per fragment.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Every atom should appear once in this toy partition. Check that the group sizes sum to four.

Deliver ID-indexed vectors with pooling method and rejected graphs.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 82](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/zhangruochi/pepland)
