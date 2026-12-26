---
name: peptide-gandalf
description: "GANDALF — Review GANDALF cancer-targeting peptide generation records. Generated sequences can repeat training examples. Check novelty before interpreting a batch."
---

# GANDALF

Review GANDALF cancer-targeting peptide generation records. Generated sequences can repeat training examples. Check novelty before interpreting a batch.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Recover condition labels, reference data and control groups from reference 108.

## Procedure

Match length distributions and check training-set overlap in each batch.

## Worked example

Compare AG,AG,GS with training AG. **Expected result:** One unique unseen sequence.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

After removing the duplicate AG and matching against training, only GS remains. Novelty alone conveys no targeting evidence.

Separate repeated sequences from unique records and identify which have experimental targeting data.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 108](https://doi.org/10.1016/j.drudis.2026.104612)
