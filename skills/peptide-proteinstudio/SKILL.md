---
name: peptide-proteinstudio
description: "ProteinStudio (ProteinQure) — Review simulations of noncanonical peptides in ProteinStudio. A simulation needs parameters for each atom type in its topology. A missing type blocks interpretation."
---

# ProteinStudio (ProteinQure)

Review simulations of noncanonical peptides in ProteinStudio. A simulation needs parameters for each atom type in its topology. A missing type blocks interpretation.

## Before you start

Use an authorized workspace or a project export. With an export alone, limit conclusions to the fields it contains.

Collect original structures, parameter mappings, simulation settings and independent run IDs.

## Procedure

Match atom names and parameter coverage for every nonstandard residue. Check consistency across runs.

## Worked example

Compare required N,CA,C,O to supplied N,CA,C. **Expected result:** O is missing.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

O appears only in the required list. Resolve aliases and terminal naming before declaring a missing force-field parameter.

Report missing parameters and conformational statistics per replicate, including uncertainty.

## Sources

[Erckes et al., 2026 — Table 1, p.7, ref. 129](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.proteinqure.com/)
