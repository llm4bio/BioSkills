---
name: peptide-profet
description: "ProFET — Check sequence-derived ProFET features for short peptides. Many protein features count local windows. Short peptides may have no valid windows."
---

# ProFET

Check sequence-derived ProFET features for short peptides. Many protein features count local windows. Short peptides may have no valid windows.

## Before you start

Check the upstream release, dependency file and example inputs before processing your own records. Preserve version and sample IDs.

Run the upstream FASTA example and preserve record IDs and lengths.

## Procedure

Group composition, local-window and physicochemical columns. Identify windows longer than each record.

## Worked example

Count windows of length four in AGS. **Expected result:** Zero windows.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

A window can start only if all of its residues fit. Use a missing-value flag for features that require a longer sequence.

Return feature definitions and missing fractions. Mark unavailable windows explicitly.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 66](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/ddofer/ProFET)
