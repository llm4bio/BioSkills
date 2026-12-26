---
name: peptide-maccs
description: "MACCS — Compare peptide substructure keys with MACCS. A key tests for a predefined structural pattern. Mirror images can activate exactly the same keys."
---

# MACCS

Compare peptide substructure keys with MACCS. A key tests for a predefined structural pattern. Mirror images can activate exactly the same keys.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use the RDKit 167-position representation with reserved position zero. Record aromaticity handling.

## Run locally

```bash
python -m pip install rdkit
python scripts/run.py 'NCC(=O)N[C@@H](C)C(=O)O' 'NCC(=O)N[C@H](C)C(=O)O'
```

## Procedure

Compare occupied positions and their overlap on two complete graphs. Test a stereoisomer pair.

## Worked example

Compare the example Gly-Ala stereoisomers. **Expected result:** Tanimoto equals 1.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Both structures activate the same keys. A separate isomeric SMILES comparison still distinguishes them.

Return occupied counts and similarities. Large molecules may saturate the available keys.

## Sources

[Erckes et al., 2026 — Text, p.9, ref. 47](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/rdkit/rdkit)
