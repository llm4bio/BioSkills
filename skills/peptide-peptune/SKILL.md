---
name: peptide-peptune
description: "PepTune — Check multi-objective results from PepTune. A Pareto front contains options that involve a trade-off. No single alternative improves every objective simultaneously."
---

# PepTune

Check multi-objective results from PepTune. A Pareto front contains options that involve a trade-off. No single alternative improves every objective simultaneously.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Read model card, tokenizer and direction of every objective. Retain stereochemistry in decoded structures.

## Procedure

Compare complete rows only. One row dominates another when it is at least as good in all objectives and better in one.

## Worked example

Maximize both columns of (2,1),(1,2),(1,1). **Expected result:** First two rows survive.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

The first two rows each win on one axis. Either improves on the third without sacrificing the other axis.

Return the nondominated set with sampling provenance and list incomparable rows separately.

## Sources

[Erckes et al., 2026 — Table 1, p.7, ref. 29](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://huggingface.co/ChatterjeeLab/PepTune)
