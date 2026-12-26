---
name: peptide-pichemist
description: "pIChemiSt — Estimate the isoelectric point of a peptide from ionizable groups. Ionizable groups gain or lose charge as pH changes. Their balance sets the isoelectric point."
---

# pIChemiSt

Estimate the isoelectric point of a peptide from ionizable groups. Ionizable groups gain or lose charge as pH changes. Their balance sets the isoelectric point.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Install the upstream pIChemiSt package and check pichemist -h. The isoelectric point is the pH where net charge crosses zero.

## Procedure

Run `pichemist -if fasta_stdin -i AGS --method pkamatcher`. For modified peptides use smiles_stdin and verify terminal ionization.

## Worked example

Run AGS with pKaMatcher in pIChemiSt 2.1.1. **Expected result:** Mean pI about 5.94.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Read the pI mean field. Different pKa models or terminal caps can shift the zero crossing.

Inspect --plot_ph_q_curve and fragment pKa assignments. Report pI with method and fragment coverage.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 27](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/AstraZeneca/peptide-tools)
