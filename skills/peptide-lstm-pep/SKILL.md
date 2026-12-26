---
name: peptide-lstm-pep
description: "LSTM_Pep — Trace LSTM_Pep iterations and sample identities. Iteration records distinguish a new sequence from one seen in a previous round."
---

# LSTM_Pep

Trace LSTM_Pep iterations and sample identities. Iteration records distinguish a new sequence from one seen in a previous round.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Check the LSTM_Pep directory and archived paper data. Record target, iteration, checkpoint and sequence ID.

## Procedure

Compare valid alphabet counts and repeats within and across iterations.

## Worked example

Compare AG,GS then GS,ST. **Expected result:** GS repeats.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Keep both occurrences of GS with their round IDs. Count it once when reporting unique sequences.

Return lineage and overlap by round. Keep model scores separate from experimental binding.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 124](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/haiping1010/New_peptide_iteration)
