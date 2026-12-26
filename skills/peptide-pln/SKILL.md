---
name: peptide-pln
description: "PLN — Parse Protein Line Notation monomers, termini and ring annotations. PLN names building blocks in order. Attachment labels add connections outside the backbone."
---

# PLN

Parse Protein Line Notation monomers, termini and ring annotations. PLN names building blocks in order. Attachment labels add connections outside the backbone.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Identify the BioChemfusion PLN version, symbol dictionary and one- or three-letter dialect. Use Ala-Gly-Ser as a linear control.

## Procedure

Map each connection label to chain, residue and functional group. Resolve the two endpoints of each binary link before assigning lactam or disulfide chemistry.

## Worked example

Index Ala-Gly-Ser from one. **Expected result:** Gly is at position 2.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Read the three groups between dashes as one token each. Number from the first residue after resolving end caps.

Return the monomer and edge tables. Preserve ambiguous attachment atoms until the dictionary resolves them.

The specification host had a certificate error during review. A local copy of the specification can also be used.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 34–36](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.biochemfusion.com/doc/Biochemfusion_PLN_1.4_spec.pdf)
