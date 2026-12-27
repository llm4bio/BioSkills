---
name: peptide-kmeans
description: "K-means clustering — Cluster peptide descriptors and identify observed representatives. K-means groups similar rows around average points. A representative is an observed row close to its assigned center."
---

# K-means clustering

Cluster peptide descriptors and identify observed representatives. K-means groups similar rows around average points. A representative is an observed row close to its assigned center.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Remove identifiers and labels from numeric features. Check units and constant columns.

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
python scripts/run.py features.csv 2
```

## Procedure

Supply cluster count followed by an optional seed. Standardize columns, run ten initializations and compare memberships across seeds.

## Worked example

Cluster the four sample rows into two groups. **Expected result:** Two groups of two.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

The light pair and heavy pair should group together. Cluster numbers can swap while membership stays the same.

Return sizes, labels and the nearest member of each cluster to its own centroid.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 101](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html)
