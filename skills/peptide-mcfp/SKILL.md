---
name: peptide-mcfp
description: "MCFP — Audit monomer composition fingerprints against NORINE. Composition summarizes which building blocks occur. It can lose their order."
---

# MCFP

Audit monomer composition fingerprints against NORINE. Composition summarizes which building blocks occur. It can lose their order.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Obtain the ordered 526 keys and value conventions from Abdo et al. Map aliases, chirality and modifications to those keys.

## Procedure

Use a repeated residue to distinguish presence from counts. Track unknown symbols by input ID and mark custom vocabularies explicitly.

## Worked example

Compare AAG with AGA using counts. **Expected result:** Same counts.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Both strings contain two alanines and one glycine. The count vector cannot recover where the glycine sits.

Compare order permutations. Report key coverage and identical compositions that hide different topologies.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 61, 62](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://norine.univ-lille.fr/norine/)
