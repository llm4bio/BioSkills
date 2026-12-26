---
name: peptide-hmm
description: "Profile HMM — Build a profile hidden Markov model from a peptide alignment. A profile summarizes position-specific conservation in aligned sequences. Its match states describe consensus columns."
---

# Profile HMM

Build a profile hidden Markov model from a peptide alignment. A profile summarizes position-specific conservation in aligned sequences. Its match states describe consensus columns.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Check gaps and sequence weighting in Stockholm input. Build with `hmmbuild family.hmm aligned.sto`.

## Procedure

Search using `hmmsearch --tblout hits.tsv --domtblout domains.tsv family.hmm query.fa`. Inspect independent domain coordinates.

## Worked example

Build a local PyHMMER profile from AGST and AGTT. **Expected result:** Four match states.

This example uses the PyHMMER library for the profile construction step.

## How to interpret the result

Both inputs fill four columns. One substitution changes the residue distribution in column three.

Report coverage, score, E-value and bias. Distinguish domain and full-sequence statistics.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 87](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://hmmer.org/)
