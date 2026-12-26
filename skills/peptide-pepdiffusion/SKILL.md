---
name: peptide-pepdiffusion
description: "PepDiffusion — Trace PepDiffusion latent records through decoding. A decoder maps internal numeric representations back to sequences. A missing sequence is a failed decode."
---

# PepDiffusion

Trace PepDiffusion latent records through decoding. A decoder maps internal numeric representations back to sequences. A missing sequence is a failed decode.

## Before you start

Start with exported results or paper tables. Retain the original row IDs. If only summaries exist, state which metrics can be recomputed.

Identify the paired VAE and diffusion checkpoints in main.py logs. Keep latent IDs and decoded sequences linked.

## Procedure

Reconcile counts before and after combine_mem.py. Count failed decodes before removing duplicates.

## Worked example

Check AG,missing,AG,GS. **Expected result:** Three valid decodes and two unique.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Keep the missing row in the decoding denominator. Deduplicate only after computing the success fraction.

Return per-batch totals, duplicate counts and training overlap.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 134](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/Wangyj2023/PepDiffusion)
