---
name: peptide-mahlool
description: "MahLooL — Read short-peptide solubility scores from MahLooL. A solubility class indicates which side of a model cutoff a sample falls on."
---

# MahLooL

Read short-peptide solubility scores from MahLooL. A solubility class indicates which side of a model cutoff a sample falls on.

## Before you start

Use a public example or data cleared for external submission. If the service is unavailable, work from an existing export and record its date.

Choose solubility in Peptide Dashboard or its examples. Check the length limit and meaning of a positive label.

## Procedure

Preserve score and decision threshold. Flag samples outside the supported length range.

## Worked example

Apply an illustrative 0.5 cutoff to 0.6 and a missing score. **Expected result:** Positive and unknown.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

A class decision is meaningful only at the stated threshold. Keep missing values out of the fraction predicted soluble.

Report predicted classes separately from concentrations measured in a solvent.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 118](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/ur-whitelab/peptide-dashboard)
