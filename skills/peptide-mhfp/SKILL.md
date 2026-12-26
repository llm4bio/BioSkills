---
name: peptide-mhfp
description: "MHFP (review spelling MHPF) — Compare MinHash molecular fingerprints. Equal MinHash slots estimate the overlap between sets of molecular fragments."
---

# MHFP (review spelling MHPF)

Compare MinHash molecular fingerprints. Equal MinHash slots estimate the overlap between sets of molecular fragments.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

The review spells this MHPF. Use the upstream MHFPEncoder and record radius, ring options, seed and signature length.

## Procedure

For mhfp 1.9.6 use an isolated NumPy 1.26 environment if NumPy 2 raises a uint32 overflow. Encode the same structure twice as a control.

## Worked example

Encode glycine twice using the same encoder. **Expected result:** 2048 equal positions.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

For a reproducible control in Python, import MHFPEncoder from mhfp.encoder, instantiate it once and compare two calls to encode on NCC(=O)O.

Compare matching positions divided by signature length. Preserve permutation order.

The NumPy 2 failure reproduced locally. The same example completed with NumPy 1.26.4.

## Sources

[Erckes et al., 2026 — Text p.9](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/reymond-group/mhfp)
