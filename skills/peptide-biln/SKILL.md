---
name: peptide-biln
description: "BILN — Convert BILN to HELM and back with BILN-converter. BILN uses dashes for a peptide backbone and explicit annotations for additional links."
---

# BILN

Convert BILN to HELM and back with BILN-converter. BILN uses dashes for a peptide backbone and explicit annotations for additional links.

## Before you start

Use the upstream release linked below. Verify filenames and flags in the installed version and save its output in a fresh directory.

Preserve case, chain boundaries, bracketed monomers, link IDs and attachment numbers.

## Procedure

In the upstream checkout run `python BILN.py --biln A-G-S`, then `python BILN.py --helm 'PEPTIDE1{A.G.S}$$$$V2.0'`. Use --table_biln or --table_helm for upstream sample files in separate working directories.

## Worked example

Convert A-G-S to HELM and back. **Expected result:** A-G-S.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Expect PEPTIDE1{A.G.S}$$V2.0 in the forward direction. The three one-letter codes should survive the reverse conversion.

Compare actual endpoints after renumbering. Return both strings, termini and any unmapped symbols.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 43](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/rochoa85/BILN-converter)
