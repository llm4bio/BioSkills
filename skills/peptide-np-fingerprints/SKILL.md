---
name: peptide-np-fingerprints
description: "NP Fingerprint calculation — Benchmark natural product fingerprints on the same peptide cohort. A neighbor benchmark asks whether different encodings retrieve the same molecules."
---

# NP Fingerprint calculation

Benchmark natural product fingerprints on the same peptide cohort. A neighbor benchmark asks whether different encodings retrieve the same molecules.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Check environment.yml and the preprocessing in Scripts/cleanup_script.py. Record salt handling, stereo changes and large-molecule exclusions.

## Procedure

From Scripts run `python3 fp_script.py --FP_type rdkit` after checking paths. Use matched queries and compatible sample sizes in sim_search_script.py.

## Worked example

Compare top hits A,B and B,C after self removal. **Expected result:** One common neighbor.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

B occurs in both lists. Divide the one shared hit by two for top-two overlap, or by three for set Jaccard similarity.

Exclude self hits. Report retained counts, neighbor overlap and ties for each encoding and metric.

## Sources

[Erckes et al., 2026 — Table 1, pp.4–5, ref. 49](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/dahvida/NP_Fingerprints)
