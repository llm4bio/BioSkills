---
name: peptide-fegs
description: "FEGS — Check FEGS numerical features from protein or peptide sequences. FEGS combines numerical summaries of sequence-derived curves with residue and adjacent-pair counts."
---

# FEGS

Check FEGS numerical features from protein or peptide sequences. FEGS combines numerical summaries of sequence-derived curves with residue and adjacent-pair counts.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Use the 158 property indices in the paper supplement. Verify all input residues are supported and retain sequence IDs.

## Procedure

Combine 158 graph-derived values, 20 single-residue frequencies and 400 ordered dipeptide frequencies. A sequence of length L has L minus one adjacent pairs.

## Worked example

Check the width and pair count for AGS. **Expected result:** 578 columns and two pairs.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

There are 20 × 20 ordered pairs. AG and GS are the two adjacent observations that populate this block.

Require 578 columns in the documented order. Flag sequences shorter than two residues and keep undefined pair frequencies explicit.

## Sources

[Erckes et al., 2026 — Text, p.10, ref. 68](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://doi.org/10.1186/s12859-021-04223-3)
