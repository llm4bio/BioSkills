---
name: peptide-pepsea
description: "PepSeA — Align modified HELM peptides with PepSeA. A gap reserves a column for an insertion. It is not an extra residue."
---

# PepSeA

Align modified HELM peptides with PepSeA. A gap reserves a column for an insertion. It is not an extra residue.

## Before you start

Check the upstream release, dependency file and example inputs before processing your own records. Preserve version and sample IDs.

Install MAFFT and set its path in local.env. Install upstream requirements in a compatible environment and run `uvicorn alignment.api:api --env-file local.env`.

## Procedure

Read the local API schema. Supply unique IDs and matching HELM libraries. Fix gap penalties and substitution matrix across runs.

## Worked example

Map residues in AG-S to one-based columns. **Expected result:** 1,2,4.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The gap at column three shifts residue three to column four. Keep a mapping for every sequence.

Remove gaps to recover original monomers. Report the one-based residue-to-column mapping and keep crosslink edges separately.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 42](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/Merck/PepSeA)
