---
name: peptide-smiles
description: "SMILES — Normalize peptide SMILES and check encoded stereochemistry. A SMILES string describes atoms and bonds. The @ markers can distinguish mirror images."
---

# SMILES

Normalize peptide SMILES and check encoded stereochemistry. A SMILES string describes atoms and bonds. The @ markers can distinguish mirror images.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Retain the input, disconnected components, charges, isotope labels and atom maps. Supply plain SMILES only. Keep CXSMILES metadata separately.

## Run locally

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## Procedure

Canonicalize with one RDKit release. Compare mapped structures only after archiving and clearing map numbers if they are irrelevant.

## Worked example

Compare the two Gly-Ala stereoisomers in the example. **Expected result:** Two distinct canonical strings.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

The example keeps the same bonds but inverts the alanine center. Compare the S and R assignments before judging identity.

Report fragment counts and stereocenters marked ?. Matching unspecified centers leave stereochemical identity unresolved.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 26](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://www.rdkit.org/docs/GettingStartedInPython.html)
