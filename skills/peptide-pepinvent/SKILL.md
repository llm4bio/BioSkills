---
name: peptide-pepinvent
description: "PepINVENT — Check fixed fragments and closures in PepINVENT completions. Masked positions may change during completion. Fixed positions should stay identical."
---

# PepINVENT

Check fixed fragments and closures in PepINVENT completions. Masked positions may change during completion. Fixed positions should stay identical.

## Before you start

Check the upstream release, dependency file and example inputs before processing your own records. Preserve version and sample IDs.

Inspect data/query_peptide_preparation and data/experiment_configurations/config_sampling.json. Record masked sites and fixed fragment mappings.

## Procedure

Rebuild complete output graphs before comparing unmasked fragments, stereochemistry and ring endpoints.

## Worked example

Test A?S against AGS and AGT. **Expected result:** First preserves the fixed residues.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The middle residue is free in this example. Changing the last S to T violates the fixed region.

Return unique graph counts and per-record violations. Preserve unresolved masks.

## Sources

[Erckes et al., 2026 — Table 1, p.7, ref. 18](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/MolecularAI/PepINVENT)
