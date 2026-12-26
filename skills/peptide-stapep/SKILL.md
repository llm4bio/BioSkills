---
name: peptide-stapep
description: "StaPep — Check stapled peptide topology for StaPep permeability analysis. A staple bridges two side chains. Its position spacing is the difference between the residue indices."
---

# StaPep

Check stapled peptide topology for StaPep permeability analysis. A staple bridges two side chains. Its position spacing is the difference between the residue indices.

## Before you start

Check the upstream release, dependency file and example inputs before processing your own records. Preserve version and sample IDs.

Use the upstream Structure example to identify staple residue codes, spacing, termini and stereochemistry.

## Procedure

Match trajectory atom order to topology and aggregate features over the documented time window.

## Worked example

Check staple endpoints at positions 2 and 6. **Expected result:** Spacing of four.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Subtract the positions, 6 minus 2. There are three residues strictly between the endpoints.

Report coverage of staple parameters, extrapolation flags and any available permeability score.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 70](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/dahuilangda/stapep_package)
