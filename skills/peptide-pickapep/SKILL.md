---
name: peptide-pickapep
description: "PICKAPEP — Review modified or cyclic peptide structures in PICKAPEP. A covalent closure changes connectivity and can change mass. Verify the exported graph after each edit."
---

# PICKAPEP

Review modified or cyclic peptide structures in PICKAPEP. A covalent closure changes connectivity and can change mass. Verify the exported graph after each edit.

## Before you start

Open a compatible installation or authorized instance. Record the version, chosen options and exported fields.

Obtain the release from the [ETH archive](https://www.research-collection.ethz.ch/handle/20.500.11850/681174). Define backbone and termini first.

## Procedure

Apply modifications and closures one at a time. Inspect attachment atoms and remaining functional groups before library mode.

## Worked example

Compare linear Gly-Gly with cyclic Gly-Gly. **Expected result:** Loss of one water, 18.01056 Da.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

This control assumes a head-to-tail amide closure. A disulfide has a different mass change.

Export SMILES and descriptors with custom building blocks and rejected records.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 22](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/PharmalyticsLab/PICKAPEP)
