---
name: peptide-pca
description: "PCA — Reduce peptide descriptors to two principal components. A principal component is a weighted combination of descriptors. The first captures the most variance."
---

# PCA

Reduce peptide descriptors to two principal components. A principal component is a weighted combination of descriptors. The first captures the most variance.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Select finite numeric descriptors. Check constant columns and outliers before fitting.

## Run locally

Save the following synthetic descriptor table as `features.csv`. Use unique IDs, at least three rows and two or more finite numeric columns. Column names must be unique after trimming surrounding spaces.

```csv
id,mass,tpsa
a,100,20
b,110,22
c,300,56
d,310,52
```

```bash
python -m pip install numpy scikit-learn
python scripts/run.py features.csv
```

## Procedure

Center and standardize each column. Keep row order and retain both component directions.

## Worked example

Project the two example features onto two axes. **Expected result:** Explained fractions sum to one.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

The example has two varying features, so two axes retain the full variance. With more features the retained fraction can be smaller.

Return coordinates, axes and explained variance fractions. Signs can flip between equivalent fits.

## Sources

[Erckes et al., 2026 — Text p.12](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html)
