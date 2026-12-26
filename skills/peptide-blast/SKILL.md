---
name: peptide-blast
description: "BLAST — Find local alignments for short peptide queries. Local alignment can cover only part of the query. Identity alone can make a short hit look stronger than it is."
---

# BLAST

Find local alignments for short peptide queries. Local alignment can cover only part of the query. Identity alone can make a short hit look stronger than it is.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Use a standard FASTA file and a versioned local protein database. Record filtering settings.

## Procedure

Run `blastp -task blastp-short -query query.fa -db proteins -outfmt "6 qseqid sseqid pident qstart qend qlen evalue bitscore"`.

## Worked example

Calculate coverage for query positions 2 through 5 of 8. **Expected result:** Half the query.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Inclusive coordinates span four residues. Even perfect identity in that segment covers only half the query.

Calculate query coverage as (qend - qstart + 1) / qlen per hit segment. Report identity and E-value alongside coverage.

## Sources

[Erckes et al., 2026 — Text, p.11, ref. 86](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://blast.ncbi.nlm.nih.gov/)
