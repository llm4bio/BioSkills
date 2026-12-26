---
name: peptide-helm
description: "HELM — Validate HELM polymers and convert a standard single peptide to SMILES. HELM stores named polymer chains plus extra links. The simplest chain uses dots between residues."
---

# HELM

Validate HELM polymers and convert a standard single peptide to SMILES. HELM stores named polymer chains plus extra links. The simplest chain uses dots between residues.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Record HELM version, polymer IDs, one-based monomer positions, R groups and library version. Quote dollar signs in the shell.

## Run locally

```bash
python -m pip install rdkit
python scripts/run.py 'PEPTIDE1{A.G.S}$$$$'
python scripts/run.py 'PEPTIDE1{A.G.S}$$$$V2.0'
```

## Procedure

The script accepts PEPTIDE1 with standard residues, four empty section delimiters and an optional V2.0 suffix. For custom monomers or explicit edges use the Pistoia HELM Toolkit with the original library.

## Worked example

Compare standard AGS with versioned HELM from BILN. **Expected result:** Same isomeric SMILES.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

The chain A.G.S contains alanine, glycine and serine. The V2.0 suffix describes the format version and leaves those three monomers unchanged.

Check attachment availability, leaving groups and cross-chain links before declaring structural equivalence. Retain unsupported input verbatim.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 39, 40](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/PistoiaHELM)
