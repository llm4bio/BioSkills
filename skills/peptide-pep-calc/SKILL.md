---
name: peptide-pep-calc
description: "Pep-Calc.com — Assign mass spectrum peaks for peptides and peptoids. Mass spectrometers report mass divided by charge. An error in parts per million scales with the reference mass."
---

# Pep-Calc.com

Assign mass spectrum peaks for peptides and peptoids. Mass spectrometers report mass divided by charge. An error in parts per million scales with the reference mass.

## Before you start

Use a public example or data cleared for external submission. If the service is unavailable, work from an existing export and record its date.

Check terminal groups, modifications, ring status and isotope convention in the calculator.

## Procedure

For each peak identify the adduct and charge state. Compute ppm error as one million times observed minus theoretical m/z, divided by theoretical m/z.

## Worked example

Compare observed 500.001 to theoretical 500.000. **Expected result:** Positive 2 ppm.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Use 1,000,000 × (500.001 − 500.000) / 500.000. A positive sign places the observed peak above the prediction.

Return alternative assignments and unmatched peaks. Use signed errors and state the tolerance.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 119](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.pep-calc.com/)
