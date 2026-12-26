---
name: peptide-prot-diff
description: "ProT-Diff — Audit ProT-Diff stage counts and provenance. A stage audit follows how many distinct records survive successive processing steps."
---

# ProT-Diff

Audit ProT-Diff stage counts and provenance. A stage audit follows how many distinct records survive successive processing steps.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Extract reported totals for diffusion sampling, property filtering and experimental follow-up.

## Procedure

Reconcile repeated IDs, missing observations and invalid rows between stages.

## Worked example

Check raw IDs A,B,C against filtered A,C. **Expected result:** B was removed.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The retained fraction is two thirds. Only the stage log can explain the reason B disappeared.

Return stage counts with source locations and explain any attrition that cannot be assigned.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 110](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://doi.org/10.1002/advs.202406305)
