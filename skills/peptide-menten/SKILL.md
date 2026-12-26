---
name: peptide-menten
description: "Menten Platform — Inspect macrocycle design exports from Menten Platform. Conformers are different three-dimensional arrangements of the same molecule. Count molecules and conformers separately."
---

# Menten Platform

Inspect macrocycle design exports from Menten Platform. Conformers are different three-dimensional arrangements of the same molecule. Count molecules and conformers separately.

## Before you start

Use an authorized workspace or a project export. With an export alone, limit conclusions to the fields it contains.

Collect structure files, conformer IDs, scoring definitions and closure constraints from the project.

## Procedure

Group by molecular identity and distinguish stereoisomers. Check closure geometry and duplicate conformers.

## Worked example

Group scores 1.2 and 1.5 for molecule A. **Expected result:** One molecule, score range 0.3.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The range is maximum minus minimum. Report both conformations under the same molecule identifier.

Report conformer counts and score ranges per molecule with original platform fields.

## Sources

[Erckes et al., 2026 — Table 1, p.7, ref. 128](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.menten.ai/)
