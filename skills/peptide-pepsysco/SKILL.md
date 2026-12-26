---
name: peptide-pepsysco
description: "PepSySco — Interpret peptide synthesis success predictions. A success prediction can be checked against completed synthesis records. Pending samples have no known outcome."
---

# PepSySco

Interpret peptide synthesis success predictions. A success prediction can be checked against completed synthesis records. Pending samples have no known outcome.

## Before you start

Use a public example or data cleared for external submission. If the service is unavailable, work from an existing export and record its date.

Check the accepted length, alphabet and sequence format with a reference record.

## Procedure

Match predictions to historical synthesis batches using stable IDs. Exclude samples without known outcomes from accuracy estimates.

## Worked example

Count success,failure,pending. **Expected result:** One success among two completed.

This is a small local check of one step. Full results require the original data or tool.

## How to interpret the result

Exclude pending records from the measured denominator and show the pending count separately.

Return score scale and batch-level outcomes. Keep measured purity and yield in their own fields.

## Sources

[Erckes et al., 2026 — Table 1, p.6, ref. 136](https://doi.org/10.1016/j.drudis.2026.104612) · [Tool or method](https://tools.iedb.org/pepsysco/)
