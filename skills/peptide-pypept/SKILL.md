---
name: peptide-pypept
description: "pyPept — Build isomeric SMILES from BILN with pyPept. This turns a list of monomers into an atom-level molecule for drawing or descriptor calculation."
---

# pyPept

Build isomeric SMILES from BILN with pyPept. This turns a list of monomers into an atom-level molecule for drawing or descriptor calculation.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Match abbreviations and attachment groups to the installed monomer library. Start with A-G-S.

## Run locally

```bash
python -m pip install pyPept==1.0.0 pandas rdkit
python scripts/run.py A-G-S
```

## Procedure

Construct Sequence then Molecule. The script disables pandas string inference within the process for pyPept 1.0.0.

For a crosslink, the first number in each pair identifies the bond and the second selects a one-based attachment group. Try `python scripts/run.py 'C(1,3)-G-C(1,3)'`. The result should contain one ring and a sulfur–sulfur bond. A mismatched link number or attachment group zero indicates an input error.

## Worked example

Convert A-G-S and cross-check with RDKit FASTA parsing. **Expected result:** Same isomeric graph.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

Read A-G-S as alanine followed by glycine and serine. An independent check can use Chem.MolFromSequence on AGS.

Verify chirality, termini and bond counts against an independent structure. Label any generated conformer with its source.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 44](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/Boehringer-Ingelheim/pyPept)
