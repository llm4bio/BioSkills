---
name: peptide-iktos
description: "Iktos PepTools — Compare levels of peptide graph fingerprints from Iktos PepTools. Splitting each residue into backbone and side chain changes the graph and fingerprint interpretation."
---

# Iktos PepTools

Compare levels of peptide graph fingerprints from Iktos PepTools. Splitting each residue into backbone and side chain changes the graph and fingerprint interpretation.

## Before you start

Use an authorized workspace or a project export. With an export alone, limit conclusions to the fields it contains.

Identify the PLN parser, monomer dictionary and representation level used for each export.

## Procedure

Compare monomer, backbone-sidechain and pharmacophore nodes. Verify radius and bit length before comparing fingerprints.

## Worked example

Compare three single nodes with two nodes per residue. **Expected result:** 3 versus 6 nodes.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

With two nodes per residue the count doubles. Equal fingerprint length alone cannot make the representations equivalent.

Group similarities by compatible graph settings. Label inaccessible proprietary parameters.

## Sources

[Erckes et al., 2026 — Table 1, p.7, ref. 64](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://iktos.ai/)
