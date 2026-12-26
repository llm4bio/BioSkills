---
name: peptide-bbppred
description: "BBPpred — Interpret blood-brain barrier peptide classifications. A classifier estimates a class for crossing the blood-brain barrier. Its cutoff depends on the model."
---

# BBPpred

Interpret blood-brain barrier peptide classifications. A classifier estimates a class for crossing the blood-brain barrier. Its cutoff depends on the model.

## Before you start

Use a public example or data cleared for external submission. If the service is unavailable, work from an existing export and record its date.

Check the server alphabet, length limits and positive class using its example. Use an existing export if access fails.

## Procedure

Join logistic scores to IDs, preserve missing predictions and apply only the documented threshold.

## Worked example

Apply a toy threshold of 0.6 to 0.8, missing and 0.4. **Expected result:** Positive, unknown, negative.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Only the first score clears the toy cutoff. Preserve the unscored row to keep the original sample order.

Report predicted labels separately from measured brain exposure.

The site did not complete a secure connection during review. A saved export can still be interpreted.

## Sources

[Erckes et al., 2026 — Table 1, p.4, ref. 98](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://BBPpred.xialab.info)
