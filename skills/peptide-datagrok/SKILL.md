---
name: peptide-datagrok
description: "Datagrok — Link alignment positions to activity in Datagrok. A censored measurement such as greater than 10 is a bound. A numeric average needs an explicit treatment of bounds."
---

# Datagrok

Link alignment positions to activity in Datagrok. A censored measurement such as greater than 10 is a bound. A numeric average needs an explicit treatment of bounds.

## Before you start

Use an authorized workspace or a project export. With an export alone, limit conclusions to the fields it contains.

Verify the Bio package, sequence semantic type, HELM dictionary and PepSeA connection.

## Procedure

Select an alignment column and link the table and scatter plot. Apply identical filters to each view.

## Worked example

Separate 5, >10 and missing. **Expected result:** One exact value.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Keep the greater-than observation in a bound column. The exact-value count is one, while the number of observed measurements is two.

Report monomer counts, observed numeric activities and separate censored or missing values.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 122](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://datagrok.ai/)
