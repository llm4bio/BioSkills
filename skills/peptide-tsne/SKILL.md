---
name: peptide-tsne
description: "t-SNE dimensionality reduction — Visualize peptide descriptor neighborhoods with t-SNE. Each point is a peptide. Nearby points indicate similar local neighborhoods under the chosen settings."
---

# t-SNE dimensionality reduction

Visualize peptide descriptor neighborhoods with t-SNE. Each point is a peptide. Nearby points indicate similar local neighborhoods under the chosen settings.

## Before you start

Use an isolated Python environment. Run the example inside this skill directory. Replace the sample values only after checking the control.

Use identical samples across runs. Supply a positive perplexity below the sample count and an optional seed.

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

Compare local neighbors after changing seeds. The script is a standalone sklearn example inspired by reference 102.

## Worked example

Embed the four examples with perplexity two. **Expected result:** Four finite pairs.

This example was checked locally. Record the software version if your result differs.

## How to interpret the result

One x,y pair should correspond to each input ID. Run again with a third argument of 43 and compare neighbors instead of exact coordinates.

Return coordinates with IDs and scaling settings. Treat intercluster distances as exploratory.

The source link identifies the repository in the review. The example here uses scikit-learn independently.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 102](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://github.com/Keda0411/acps)
