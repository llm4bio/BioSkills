---
name: peptide-pandoragan
description: "PandoraGAN — Measure diversity in existing PandoraGAN outputs. A generator can produce many copies of one sequence. Its dominant share measures repetition."
---

# PandoraGAN

Measure diversity in existing PandoraGAN outputs. A generator can produce many copies of one sequence. Its dominant share measures repetition.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Obtain the training snapshot, raw generated set and filtered set as separate tables.

## Procedure

Count unique sequences and the most frequent repeat within each length group.

## Worked example

Count the leading record in AG,AG,AG,GS. **Expected result:** 75 percent.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Three of four rows are AG. Reporting only two unique sequences would hide how often AG was generated.

Report training overlap and repeated fractions. A few dominant sequences can indicate limited diversity.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 109](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/thoughtworks/antiviral-peptide-predictions-using-gan)
