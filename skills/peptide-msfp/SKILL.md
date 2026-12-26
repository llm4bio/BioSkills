---
name: peptide-msfp
description: "MSFP — Check structural extensions to monomer fingerprints. Topology records how the building blocks connect. Closing a chain adds an edge without changing its composition."
---

# MSFP

Check structural extensions to monomer fingerprints. Topology records how the building blocks connect. Closing a chain adds an edge without changing its composition.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Use the 2020 Abdo definitions and a monomer graph including branches, edge types and ring closures.

## Procedure

Map each key to supporting graph features. Compare a rotated cycle with the original and a ring-opened control.

## Worked example

Compare a three-node path and cycle. **Expected result:** One extra edge.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Three nodes form a path with two edges. Adding the third edge closes the cycle.

List topology-sensitive changes and unknowns. With missing keys, limit output to graph differences.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 63](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://norine.univ-lille.fr/norine/)
