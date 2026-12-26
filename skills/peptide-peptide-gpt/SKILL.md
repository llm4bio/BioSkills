---
name: peptide-peptide-gpt
description: "Peptide-GPT — Audit conditional labels on Peptide-GPT outputs. Control tokens describe a requested condition. They should not contribute to the residue count."
---

# Peptide-GPT

Audit conditional labels on Peptide-GPT outputs. Control tokens describe a requested condition. They should not contribute to the residue count.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Read checkpoint, control tokens and length settings from inference.py records. Remove only documented control tokens.

## Procedure

Group sequences by requested condition and trace HAPPENN or PeptideBERT labels to their source.

## Worked example

Remove only the toy prefix [SOL] from [SOL]AGS. **Expected result:** AGS.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The prefix marks a condition in this toy input. Use the real tokenizer dictionary before removing anything from production data.

Report invalid sequences, counts and any evaluator reused for both conditioning and assessment.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 126](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/aayush-shah14/PeptideGPT)
