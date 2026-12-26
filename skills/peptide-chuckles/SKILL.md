---
name: peptide-chuckles
description: "CHUCKLES — Check CHUCKLES fragment boundaries and reconstruct complete molecules. A fragment can contain only half of a ring marker. The completed molecule is the unit of validation."
---

# CHUCKLES

Check CHUCKLES fragment boundaries and reconstruct complete molecules. A fragment can contain only half of a ring marker. The completed molecule is the unit of validation.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Identify the Siani notation or its implementation-specific dialect. Retain fragment order, separators, masks and chain direction.

## Procedure

For PepINVENT compare data/query_peptide_preparation with data/test_data. Resolve ring digits across fragments on the assembled graph.

## Worked example

Join O=C1NCC(=O) and NC1 and count rings. **Expected result:** One ring.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The two digits 1 mark opposite ends of the same bond. Inspect them after joining the fragments.

Return fragment-to-atom mappings and canonical stereochemical comparisons. For incomplete records report only fixed regions and open masks.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 37, 38](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/MolecularAI/PepINVENT)
