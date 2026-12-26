---
name: peptide-rdkit
description: "RDKit — Compute formula, exact mass, average mass, TPSA and hydrogen bond counts. Formula gives atom counts. Exact mass uses specific isotopes while average mass reflects isotope abundances."
---

# RDKit

Compute formula, exact mass, average mass, TPSA and hydrogen bond counts. Formula gives atom counts. Exact mass uses specific isotopes while average mass reflects isotope abundances.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Inspect supplied SMILES for explicit charge, counterions, capping and ring closures.

## Run locally

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)O'
```

## Procedure

Compute descriptors on the whole supplied graph. Check condensation losses against the formula.

## Worked example

Compute free glycine formula and exact mass. **Expected result:** C2H5NO2 and 75.03203 Da.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

For this neutral molecule the average mass is about 75.067 Da. The exact-mass field is the one to compare with an isotope-specific calculation.

Label monoisotopic and average masses in Da and TPSA in square angstroms. Keep ion m/z separate.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 30](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/rdkit/rdkit)
