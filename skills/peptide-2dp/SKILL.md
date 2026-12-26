---
name: peptide-2dp
description: "2DP — Compare topological distances between pharmacophore features. A pharmacophore is a chemically meaningful site. Topological distance counts bonds between chosen sites."
---

# 2DP

Compare topological distances between pharmacophore features. A pharmacophore is a chemically meaningful site. Topological distance counts bonds between chosen sites.

## Before you start

Retrieve the cited definitions before reproducing the full method. Record deviations, especially missing dictionaries or model parameters.

Obtain feature definitions, distance bins and normalization from the chosen 2DP implementation.

## Procedure

Map donor, acceptor and other sites to atom indices. Check a short graph by counting bonds along its shortest paths.

## Worked example

Count bonds from the amino N to carbonyl O of glycine. **Expected result:** Three bonds.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Follow N to the alpha carbon, then the carbonyl carbon and oxygen. The double bond counts as one graph edge.

Report feature-pair histograms with bins and normalization. Label any simplified control as a partial calculation.

## Sources

[Erckes et al., 2026 — Text, p.9, ref. 50–52](https://doi.org/10.1016/j.drudis.2026.104612)
