---
name: peptide-vae
description: "Variational Autoencoder — Audit peptide variational autoencoder output tables. A reconstruction attempts to reproduce its input. New samples require a separate evaluation."
---

# Variational Autoencoder

Audit peptide variational autoencoder output tables. A reconstruction attempts to reproduce its input. New samples require a separate evaluation.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Separate reconstruction from prior samples and identify the training snapshot.

## Procedure

Match reconstructions to source records. Count valid, unique and previously observed sequences.

## Worked example

Reconstruct AG,GS as AG,GG. **Expected result:** One exact match in two.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

AG is recovered exactly. One incorrect residue is enough for the second sequence to fail an exact-match test.

Give exact reconstruction accuracy and the denominator for every rate.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 107](https://doi.org/10.1016/j.drudis.2026.104612)
