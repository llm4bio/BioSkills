---
name: peptide-pepfunn
description: "PepFuNN — Compute natural peptide charge and empirical PepFuNN rule counts. Rule counts identify possible handling problems. Net charge depends on pH."
---

# PepFuNN

Compute natural peptide charge and empirical PepFuNN rule counts. Rule counts identify possible handling problems. Net charge depends on pH.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use the pepfunn namespace for this script. Check [PepFun2](https://github.com/rochoa85/PepFun2) separately for legacy inputs.

## Run locally

```bash
python -m pip install pepfunn==1.0.0
python scripts/run.py AGS
```

## Procedure

Pass an uppercase standard linear sequence to Sequence. Record actual pH and net charge. For complex molecules inspect the upstream BILN monomer graph separately.

## Worked example

Check AGS at the default pH. **Expected result:** pH 7 and absolute charge below 0.1.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

An absolute net charge near zero can hide opposing charges. A rule count of one identifies one heuristic flag.

Return solubility and synthesis rule violations as heuristic counts, with measured outcomes in separate fields.

## Sources

[Erckes et al., 2026 — Table 1, p.5, ref. 19, 131, 132](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/novonordisk-research/pepfunn)
