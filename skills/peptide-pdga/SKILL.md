---
name: peptide-pdga
description: "PDGA — Review topology and distance in peptide genetic algorithm results. A generation is one iteration of a genetic algorithm. Duplicate structures can exaggerate population diversity."
---

# PDGA

Review topology and distance in peptide genetic algorithm results. A generation is one iteration of a genetic algorithm. Duplicate structures can exaggerate population diversity.

## Before you start

Check the upstream release, dependency file and example inputs before processing your own records. Preserve version and sample IDs.

Inspect run_PDGA.py for reference structure, population, topology and generation settings.

## Procedure

Track the MXFP distance direction and remove duplicate molecular graphs within each generation.

## Worked example

Deduplicate glycine written in two ways within one generation. **Expected result:** One unique graph.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Canonicalizing the two spellings prevents double counting. Keep original row IDs for later tracing.

Return unique structures, topology frequencies and distance distributions by generation.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 84](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/reymond-group/PeptideDesignGA)
