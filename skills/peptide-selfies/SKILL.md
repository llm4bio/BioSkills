---
name: peptide-selfies
description: "SELFIES — Convert peptide SMILES and SELFIES with a graph round trip. SELFIES encodes a molecule as bracketed tokens. A round trip checks whether conversion changes the graph."
---

# SELFIES

Convert peptide SMILES and SELFIES with a graph round trip. SELFIES encodes a molecule as bracketed tokens. A round trip checks whether conversion changes the graph.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Select smiles or selfies as the first argument and keep the same semantic constraints for both directions.

## Run locally

```bash
python -m pip install rdkit selfies
python scripts/run.py smiles 'NCC(=O)N[C@@H](C)C(=O)O'
```

## Procedure

Use selfies.encoder and selfies.decoder. Validate the reconstructed molecule with canonical isomeric SMILES. In the reverse direction, supply complete bracketed tokens. Each dot must separate two components that both decode to molecules.

Run `python scripts/run.py selfies '[C].[O]'` to check component handling. Expect `C.O`. Leading text, consecutive dots and empty components are rejected before reporting graph equality.

## Worked example

Encode and decode Gly-Ala. **Expected result:** Graph retained.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

A true result means that both routes yield the same encoded graph. It cannot restore stereochemistry missing in the original string.

Require same_graph=true. Inspect missing components and stereochemistry on failure. Validate peptide linkage positions separately.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 31](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/the-matter-lab/selfies)
