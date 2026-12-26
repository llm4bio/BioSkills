---
name: peptide-momdtdsrl
description: "Goal directed sequence optimization / MomdTDSRL — Audit reward histories in goal-directed peptide sequence optimization. A combined reward is a weighted summary. Logging the terms lets you reproduce the total."
---

# Goal directed sequence optimization / MomdTDSRL

Audit reward histories in goal-directed peptide sequence optimization. A combined reward is a weighted summary. Logging the terms lets you reproduce the total.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Use paper bbae444 to define each objective, sign and scaling. Recover independent run IDs and epochs.

## Procedure

Compare logged totals to the documented combination of objective terms. Mark missing components.

## Worked example

Weight 0.8 and 0.4 equally. **Expected result:** Total 0.6.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Multiply each term by 0.5 before adding. For real logs, use the recorded weights and score transforms.

Plot individual and overall rewards by epoch with validity and diversity counts.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 111](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/p1acemker/MomdTDSRL)
