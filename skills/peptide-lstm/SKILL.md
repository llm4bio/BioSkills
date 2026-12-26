---
name: peptide-lstm
description: "Long Short-Term Memory — Distinguish the antibacterial and antihypertensive LSTM benchmarks. A recurrent model reads residues in order. Truncation discards part of a long input."
---

# Long Short-Term Memory

Distinguish the antibacterial and antihypertensive LSTM benchmarks. A recurrent model reads residues in order. Truncation discards part of a long input.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Select reference 104 or 105 and recover alphabet, padding direction and maximum length.

## Procedure

Align predictions to original IDs and mark truncated records using effective lengths.

## Worked example

With a toy limit of three, check AG and AGST. **Expected result:** Only AGST is truncated.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The final T falls outside the toy input window. Mark this row before comparing length groups.

Return classification errors or continuous residuals by length for each endpoint separately.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 104, 105](https://doi.org/10.1016/j.drudis.2026.104612)
