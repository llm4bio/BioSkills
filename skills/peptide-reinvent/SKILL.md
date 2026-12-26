---
name: peptide-reinvent
description: "REINVENT — Trace differences between REINVENT and PepINVENT runs. A tokenizer defines the units a model reads. Different input conventions can invalidate cross-run comparisons."
---

# REINVENT

Trace differences between REINVENT and PepINVENT runs. A tokenizer defines the units a model reads. Different input conventions can invalidate cross-run comparisons.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Record exact release, input vocabulary and scoring modules from the run logs. The linked REINVENT4 repository is a versioned implementation.

## Procedure

Check whether the tokenizer supports peptide fragments and how closure and invalid outputs are handled.

## Worked example

Compare toy token vocabularies C,N,O and C,N,mask. **Expected result:** Two distinct tokens across sets.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The first set alone contains O, and the second alone contains mask. Check both differences before interpreting a model input.

Compare formats, supported structures, scoring components and failed records by release.

## Sources

[Erckes et al., 2026 — Text, p.14, ref. 127](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/MolecularAI/REINVENT4)
