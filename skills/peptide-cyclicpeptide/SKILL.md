---
name: peptide-cyclicpeptide
description: "Cyclicpeptide — Read cyclic peptide monomers and extra connections. A cyclic peptide has at least one extra connection beyond the open backbone. Node zero is the first monomer here."
---

# Cyclicpeptide

Read cyclic peptide monomers and extra connections. A cyclic peptide has at least one extra connection beyond the open backbone. Node zero is the first monomer here.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use IUPAC condensed notation or comma-separated graph nodes followed by space-separated @i,j edges. Graph indices start at zero.

## Run locally

The parser alone uses the package data and the Python standard library. The minimal install below skips dependencies for unrelated modules. Use the full upstream environment for other modules.

```bash
python -m pip install --no-deps cyclicpeptide==1.4.2
python scripts/run.py Ala-Gly-Ser
python scripts/run.py 'Ala,Gly,Ser @0,2'
```

## Procedure

Use one chain per condensed input. A dot between chains can cause the underlying parser to discard everything after the first component, so the script rejects that input. Preserve the complete source in a format such as HELM for multichain work.

For a head-to-tail cycle write `cyclo[Ala-Gly-Ser]`. For a labeled connection write `Cys(23)-Gly-Cys(23)`. Each numeric label must occur twice. Labels are normalized internally and the result reports zero-based endpoints. In graph notation leave a space before the first `@`.

Check implicit backbone order separately from extra edges. Both examples return `[[0, 2]]`. Confirm the atoms involved from the source structure before distinguishing a disulfide from a backbone closure.

## Worked example

Read Ala,Gly,Ser @0,2. **Expected result:** One edge from 0 to 2.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

The implicit edges connect 0 to 1 and 1 to 2. The extra edge connects the first and last monomers.

Return syntax, ordered nodes and extra edges. A graph edge alone leaves attachment atoms and stereochemistry unresolved.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 123](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/dfwlab/cyclicpeptide)
