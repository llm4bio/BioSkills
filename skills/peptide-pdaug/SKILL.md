---
name: peptide-pdaug
description: "PDAUG — Review peptide descriptor workflows in Galaxy PDAUG. Galaxy connects tools through datasets. A shuffled table can attach descriptors to the wrong sample."
---

# PDAUG

Review peptide descriptor workflows in Galaxy PDAUG. Galaxy connects tools through datasets. A shuffled table can attach descriptors to the wrong sample.

## Before you start

Open a compatible installation or authorized instance. Record the version, chosen options and exported fields.

Check installed tools and input FASTA type. Record Galaxy history and tool revisions.

## Procedure

Run composition and physicochemical modules, then verify sample keys before connecting visualization nodes.

## Worked example

Join ordered IDs A,B to values B:2,A:1. **Expected result:** Values 1,2.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The input table order is reversed. Joining by ID recovers the expected order and prevents a silent label swap.

Export workflow, feature table and failed job details.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 69](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/jaidevjoshi83/pdaug)
